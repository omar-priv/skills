from __future__ import annotations

import json
import re
import sys
from pathlib import Path


def norm(value: str) -> str:
    value = re.sub(r"[\u064B-\u065F\u0670\u0640]", "", value)
    return re.sub(r"\s+", " ", value).strip()


def main() -> int:
    root = Path(sys.argv[1])
    expected = {
        "first": {
            "semester": "الأول",
            "units": [
                "من القيم الإنسانية في القرآن",
                "في حب الوطن",
                "أمراض العصر",
                "الإعلام الرقمي",
                "التعليم التقني بوابة المستقبل",
            ],
            "required_lessons": 15,
        },
        "second": {
            "semester": "الثاني",
            "units": [
                "في رحاب القدس",
                "من الأدب الإفريقي",
                "من القيم الإنسانية في الأدب الحديث",
                "فن المقامات",
                "الذكاء الاصطناعي حينما تفكر الآلة",
            ],
            "required_lessons": 15,
        },
    }
    reports = {}
    for key, spec in expected.items():
        book_dir = root / key
        source = json.loads((book_dir / "source.json").read_text(encoding="utf-8"))
        analysis = json.loads((book_dir / "analysis.json").read_text(encoding="utf-8"))
        all_text = norm("\n".join(page.get("text", "") for page in source["pages"]))
        missing = [unit for unit in spec["units"] if norm(unit) not in all_text]
        page_count = int(source.get("page_count", 0))
        pages_with_text = int(source.get("pages_with_text", 0))
        unit_count = len(analysis.get("units", []))
        lesson_count = sum(len(unit.get("lessons", [])) for unit in analysis.get("units", []))
        errors = []
        if page_count < 40:
            errors.append(f"Unexpectedly small PDF: {page_count} pages")
        if pages_with_text < page_count * 0.90:
            errors.append(f"Text extraction coverage too low: {pages_with_text}/{page_count}")
        if "الصف الحادي عشر" not in all_text:
            errors.append("Grade 11 identity not found in extracted PDF text")
        if f"الفصل الدراسي {spec['semester']}" not in all_text:
            errors.append("Semester identity not found in extracted PDF text")
        if missing:
            errors.append("Missing expected unit headings: " + " | ".join(missing))
        if unit_count < 4:
            errors.append(f"Analysis found too few units: {unit_count}")
        if lesson_count < spec["required_lessons"]:
            errors.append(f"Analysis found too few lessons: {lesson_count}")
        reports[key] = {
            "status": "pass" if not errors else "fail",
            "page_count": page_count,
            "pages_with_text": pages_with_text,
            "unit_count_detected": unit_count,
            "lesson_count_detected": lesson_count,
            "expected_unit_headings_found": len(spec["units"]) - len(missing),
            "missing_unit_headings": missing,
            "rendered_page_images": len(source.get("rendered_images", [])),
            "warnings": source.get("warnings", []),
            "errors": errors,
        }
    out = root / "integration-report.json"
    out.write_text(json.dumps(reports, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(reports, ensure_ascii=False, indent=2))
    return 1 if any(item["status"] != "pass" for item in reports.values()) else 0


if __name__ == "__main__":
    raise SystemExit(main())
