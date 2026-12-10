from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from .core import save_json


def _extract_with_fitz(path: Path) -> list[dict[str, Any]]:
    import fitz  # type: ignore
    doc = fitz.open(path)
    pages = []
    for index, page in enumerate(doc):
        text = page.get_text("text") or ""
        pages.append({"page": index + 1, "text": text, "characters": len(text.strip()), "extraction": "text" if text.strip() else "empty_or_scanned"})
    doc.close()
    return pages


def _extract_with_pypdf(path: Path) -> list[dict[str, Any]]:
    from pypdf import PdfReader  # type: ignore
    reader = PdfReader(str(path))
    pages = []
    for index, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        pages.append({"page": index + 1, "text": text, "characters": len(text.strip()), "extraction": "text" if text.strip() else "empty_or_scanned"})
    return pages


def extract_pdf(path: str | Path, out_dir: str | Path, run_ocr: bool = False, render_pages: bool = False, render_dpi: int = 130) -> dict[str, Any]:
    source_path = Path(path)
    if not source_path.is_file():
        raise FileNotFoundError(source_path)
    if source_path.suffix.lower() != ".pdf":
        raise ValueError("Input must be a PDF file.")
    if render_dpi < 72 or render_dpi > 300:
        raise ValueError("render_dpi must be between 72 and 300.")

    pages: list[dict[str, Any]]
    errors: list[str] = []
    try:
        pages = _extract_with_fitz(source_path)
    except ImportError:
        try:
            pages = _extract_with_pypdf(source_path)
        except ImportError as exc:
            raise RuntimeError("Install PDF support: pip install -e '.[pdf]'") from exc
    except Exception as exc:
        errors.append(f"PyMuPDF extraction failed: {type(exc).__name__}: {exc}")
        try:
            pages = _extract_with_pypdf(source_path)
        except Exception as fallback_exc:
            raise RuntimeError(f"PDF extraction failed: {fallback_exc}") from fallback_exc

    if run_ocr and any(not page["text"].strip() for page in pages):
        try:
            import fitz  # type: ignore
            import pytesseract  # type: ignore
            from PIL import Image  # type: ignore
            import io
            doc = fitz.open(source_path)
            for index, page_data in enumerate(pages):
                if page_data["text"].strip():
                    continue
                pix = doc[index].get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
                image = Image.open(io.BytesIO(pix.tobytes("png")))
                text = pytesseract.image_to_string(image, lang="ara+eng")
                page_data["text"] = text
                page_data["characters"] = len(text.strip())
                page_data["extraction"] = "ocr" if text.strip() else "ocr_empty"
            doc.close()
        except Exception as exc:
            errors.append(f"OCR unavailable or failed: {type(exc).__name__}: {exc}")

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    rendered_images: list[str] = []
    if render_pages:
        try:
            import fitz  # type: ignore
            image_dir = out / "page-images"
            image_dir.mkdir(parents=True, exist_ok=True)
            doc = fitz.open(source_path)
            scale = render_dpi / 72
            for index, page in enumerate(doc):
                pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
                image_path = image_dir / f"page-{index + 1:04d}.png"
                pix.save(image_path)
                rendered_images.append(str(image_path.relative_to(out)))
            doc.close()
        except Exception as exc:
            errors.append(f"Page rendering unavailable or failed: {type(exc).__name__}: {exc}")

    extracted_text = "\n\n".join(f"--- PAGE {item['page']} [{item['extraction']}] ---\n{item['text']}" for item in pages)
    (out / "extracted.txt").write_text(extracted_text, encoding="utf-8")
    result = {
        "schema_version": "1.0",
        "source_file": source_path.name,
        "source_path": str(source_path.resolve()),
        "page_count": len(pages),
        "pages_with_text": sum(bool(p["text"].strip()) for p in pages),
        "pages": pages,
        "rendered_images": rendered_images,
        "warnings": errors,
        "review_required": any(p["extraction"] in {"empty_or_scanned", "ocr_empty"} for p in pages) or bool(errors),
    }
    save_json(result, out / "source.json")
    return result


_HEADING_PATTERNS = [
    re.compile(r"^\s*(الوحدة|الوحده)\s*[:：\-]?\s*(.{1,100})$", re.I),
    re.compile(r"^\s*(الدرس)\s*[:：\-]?\s*(.{1,100})$", re.I),
    re.compile(r"^\s*(unit|chapter)\s+([\w .:-]{1,100})$", re.I),
    re.compile(r"^\s*(lesson)\s+([\w .:-]{1,100})$", re.I),
]


def analyze_source(source: dict[str, Any]) -> dict[str, Any]:
    units: list[dict[str, Any]] = []
    current_unit: dict[str, Any] | None = None
    current_lesson: dict[str, Any] | None = None
    loose_sections: list[dict[str, Any]] = []
    for page in source.get("pages", []):
        page_no = int(page.get("page", 0))
        for raw_line in str(page.get("text", "")).splitlines():
            line = re.sub(r"\s+", " ", raw_line).strip()
            if len(line) < 3:
                continue
            match = next((pattern.match(line) for pattern in _HEADING_PATTERNS if pattern.match(line)), None)
            if match:
                kind = match.group(1).casefold()
                if kind.startswith(("الوحدة", "unit", "chapter")):
                    current_unit = {"title": line, "start_page": page_no, "lessons": [], "topics": []}
                    units.append(current_unit)
                    current_lesson = None
                else:
                    if current_unit is None:
                        current_unit = {"title": "Unclassified unit", "start_page": page_no, "lessons": [], "topics": []}
                        units.append(current_unit)
                    current_lesson = {"title": line, "start_page": page_no, "topics": []}
                    current_unit["lessons"].append(current_lesson)
                continue
            item = {"text": line, "page": page_no}
            if current_lesson is not None:
                current_lesson["topics"].append(item)
            elif current_unit is not None:
                current_unit["topics"].append(item)
            else:
                loose_sections.append(item)

    for unit in units:
        unit["lesson_count"] = len(unit["lessons"])
        unit["topic_line_count"] = len(unit["topics"]) + sum(len(x["topics"]) for x in unit["lessons"])
    return {
        "schema_version": "1.0",
        "title": source.get("metadata", {}).get("title") or source.get("source_file", "Untitled textbook"),
        "source_file": source.get("source_file"),
        "page_count": source.get("page_count", len(source.get("pages", []))),
        "units": units,
        "unclassified_content": loose_sections,
        "rendered_images": source.get("rendered_images", []),
        "extraction_warnings": source.get("warnings", []),
        "requires_agent_enrichment": True,
        "analysis_notice": "Heuristic outline only. Review original pages and images, correct unit/lesson boundaries, classify priorities, concepts, relationships, and scope before teaching or generating assessments."
    }
