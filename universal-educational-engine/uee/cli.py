from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from . import __version__
from .core import load_json, save_json
from .dossier import render_dossier
from .exam import validate_exam
from .pdf import analyze_source, extract_pdf


def rank_books(candidates: list[dict[str, Any]], query: dict[str, Any]) -> list[dict[str, Any]]:
    fields = ("country", "grade", "track", "semester", "subject")
    ranked = []
    for candidate in candidates:
        score = 0
        reasons = []
        mismatches = []
        for field in fields:
            wanted = str(query.get(field, "")).strip().casefold()
            found = str(candidate.get(field, "")).strip().casefold()
            if wanted and found == wanted:
                score += 20
                reasons.append(f"{field}: exact match")
            elif wanted and found:
                score -= 25
                mismatches.append(f"{field}: requested {query[field]!r}, candidate has {candidate[field]!r}")
            elif wanted:
                reasons.append(f"{field}: not verified")
        if candidate.get("official") is True:
            score += 20
            reasons.append("official source explicitly marked true; agent must verify evidence")
        else:
            score -= 10
            reasons.append("official status not verified")
        year = candidate.get("edition_year")
        if isinstance(year, int):
            score += min(10, max(0, year - 2015))
            reasons.append(f"edition year: {year}")
        candidate_copy = dict(candidate)
        candidate_copy.update({"uee_score": score, "uee_reasons": reasons, "uee_mismatches": mismatches, "verification_status": "candidate_only"})
        ranked.append(candidate_copy)
    return sorted(ranked, key=lambda x: x["uee_score"], reverse=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="uee", description="Universal Educational Engine")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    inspect = sub.add_parser("inspect-pdf", help="Extract page text and preserve page references.")
    inspect.add_argument("pdf")
    inspect.add_argument("--out", required=True)
    inspect.add_argument("--ocr", action="store_true", help="Attempt Arabic+English OCR on pages without text.")
    inspect.add_argument("--render-pages", action="store_true", help="Render page images for visual inspection (requires PyMuPDF).")
    inspect.add_argument("--render-dpi", type=int, default=130)

    analyze = sub.add_parser("analyze", help="Create a heuristic outline from source.json.")
    analyze.add_argument("source")
    analyze.add_argument("--out", required=True)

    rank = sub.add_parser("rank-books", help="Rank candidate metadata; does not verify official status.")
    rank.add_argument("candidates")
    rank.add_argument("--query-json", required=True)
    rank.add_argument("--out", required=True)

    exam = sub.add_parser("validate-exam", help="Run deterministic structural checks on an exam JSON.")
    exam.add_argument("exam")
    exam.add_argument("--source")
    exam.add_argument("--out", required=True)

    dossier = sub.add_parser("build-dossier", help="Render reviewed analysis JSON to HTML or PDF.")
    dossier.add_argument("analysis")
    dossier.add_argument("--out", required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "inspect-pdf":
            result = extract_pdf(args.pdf, args.out, run_ocr=args.ocr, render_pages=args.render_pages, render_dpi=args.render_dpi)
            print(json.dumps({k: result[k] for k in ("source_file", "page_count", "pages_with_text", "rendered_images", "review_required", "warnings")}, ensure_ascii=False, indent=2))
        elif args.command == "analyze":
            result = analyze_source(load_json(args.source))
            save_json(result, args.out)
            print(f"Outline saved: {args.out} | units: {len(result['units'])} | requires agent review: yes")
        elif args.command == "rank-books":
            query = json.loads(args.query_json)
            candidates = load_json(args.candidates)
            if not isinstance(candidates, list):
                raise ValueError("Candidate input must be a JSON array.")
            result = rank_books(candidates, query)
            save_json({"query": query, "results": result, "notice": "Ranking is not official-source verification."}, args.out)
            print(f"Ranked {len(result)} candidate(s): {args.out}")
        elif args.command == "validate-exam":
            source = load_json(args.source) if args.source else None
            report = validate_exam(load_json(args.exam), source)
            save_json(report, args.out)
            print(json.dumps({"status": report["status"], "structural_score": report["structural_score"], "issues": len(report["issues"]), "warnings": len(report["warnings"])}, ensure_ascii=False))
            return 0 if report["status"] == "pass" else 2
        elif args.command == "build-dossier":
            path = render_dossier(load_json(args.analysis), args.out)
            print(f"Dossier rendered: {path}")
        return 0
    except Exception as exc:
        print(f"uee error: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
