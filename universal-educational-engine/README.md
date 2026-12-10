# Universal Educational Engine (UEE)

A reusable educational research, textbook-analysis, exam-validation, and dossier-production skill plus a local Python CLI.

UEE deliberately separates **agent reasoning** from **deterministic tooling**:

- The Skill defines the six-stage educational methodology and tells an agent how to research official textbooks, inspect content, teach, create assessments, and review deliverables.
- The CLI performs repeatable file operations: PDF extraction, page tracking, candidate ranking, structural analysis, exam validation, and HTML/PDF dossier rendering.
- An LLM is optional and provider-agnostic. No API key is bundled or required by the CLI.

## Install

Python 3.10+.

```bash
cd universal-educational-engine
python -m pip install -e .
```

Optional dependencies:

```bash
python -m pip install -e ".[pdf,ocr,pdf-export]"
```

- `pymupdf`: preferred PDF extraction.
- `pypdf`: fallback PDF extraction and page-count checks.
- `pytesseract` + `Pillow`: OCR for scanned pages (Tesseract must also be installed on the OS).
- `weasyprint`: HTML-to-PDF export.

## Commands

```bash
uee inspect-pdf textbook.pdf --out work/book
uee analyze work/book/source.json --out work/book/analysis.json
uee rank-books candidates.json --query-json '{"country":"Jordan","grade":"11","track":"Academic","semester":"First Semester","subject":"Digital Skills"}' --out work/ranked-books.json
uee validate-exam exam.json --source work/book/source.json --out work/exam-report.json
uee build-dossier work/book/analysis.json --out work/dossier.html
uee build-dossier work/book/analysis.json --out work/dossier.pdf
```

The CLI never claims a textbook is official merely because its filename or title looks plausible. Candidate ranking is evidence-based and exposes its scoring reasons. The agent must independently verify the issuing institution, edition, grade, track, semester, and actual document contents.

## Data contracts

See `schemas/` for the starter JSON contracts. Examples are in `examples/`.

## Limitations

- PDF text extraction is not equivalent to full textbook understanding. OCR and diagrams/tables require human/agent review.
- The heuristic analyzer creates a navigable first-pass outline; it does not invent explanations or claim full curriculum coverage.
- Structural exam validation cannot prove factual correctness. Every question still requires source-grounded semantic review.
- Book discovery requires a browser/search-capable agent or a configured external search integration. The CLI ranks supplied candidate metadata; it does not scrape websites or bypass access controls.

## Original exam skill

UEE preserves and extends the existing `mcq-exam-generator` skill in the parent repository. Its four-option structure, source fidelity, medium minimum, distractor engineering, coverage matrix, leakage checks, answer balancing, and answer explanations remain core rules. See `../صناعه الامتحانات.md`.
