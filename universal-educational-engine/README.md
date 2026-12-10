# Universal Educational Engine (UEE)

A reusable educational agent skill plus a local Python CLI for textbook research workflows, summaries, teaching, exams, and study dossiers. It is designed for direct natural-language requests to an AI agent, not for users to manually assemble prompts or JSON.

UEE separates **agent reasoning** from **deterministic tooling**:

- The Skill defines the six-stage educational methodology and tells an agent how to research official textbooks, inspect content, build a knowledge map, summarize, teach, create assessments, produce dossiers, and review deliverables.
- The CLI performs repeatable operations: PDF extraction, page tracking, candidate metadata ranking, first-pass outlining, structural exam validation, and structured RTL HTML/PDF dossier rendering.
- The agent uses its available search/browser and AI tools for current book research and semantic educational work. The CLI itself does not browse the web or call an LLM.
- No API key is bundled or required by the CLI.

## Use it with an AI agent

Install the Skill from the parent repository:

```bash
npx skills add https://github.com/omar-priv/skills --skill universal-educational-engine
```

Then give the agent a book/PDF or ask it to research a curriculum source, followed by a normal request such as:

- "اعمل امتحان متوسط إلى صعب من الوحدة الثانية."
- "لخّص الكتاب مع التركيز على التعاريف والقواعد."
- "اعمل دوسية شرح كاملة للفصل الأول."
- "اشرح الدرس الثالث مع أمثلة وأسئلة تطبيقية."

The Skill routes the request to the appropriate workflow. For exams it also requires the complete original `mcq-exam-generator` specification at `../صناعه الامتحانات.md` when the parent repository is available.

## Install the CLI

Python 3.10+.

```bash
cd universal-educational-engine
python -m pip install -e .
```

Optional dependencies:

```bash
python -m pip install -e ".[pdf,ocr,pdf-export,dev]"
```

- `pymupdf`: preferred PDF extraction and page rendering.
- `pypdf`: fallback PDF extraction.
- `pytesseract` + `Pillow`: OCR for scanned pages (Tesseract and Arabic/English language packs must also be installed on the OS).
- `weasyprint`: HTML-to-PDF export.
- `pytest`: tests.

## Commands

```bash
uee inspect-pdf textbook.pdf --out work/book --ocr --render-pages
uee analyze work/book/source.json --out work/book/analysis.json
uee rank-books candidates.json --query-json '{"country":"Jordan","grade":"11","track":"Academic","semester":"First Semester","subject":"Digital Skills"}' --out work/ranked-books.json
uee validate-exam exam.json --source work/book/source.json --out work/exam-report.json
uee build-dossier work/book/enriched-analysis.json --out work/dossier.html
uee build-dossier work/book/enriched-analysis.json --out work/dossier.pdf
```

The analysis produced by `uee analyze` is heuristic. Enrich and review it against the original textbook before dossier production; do not feed the unreviewed outline into a final deliverable.

## Verification and integrity

- Candidate ranking is a shortlist only. It does not prove official status or latest edition.
- The agent must verify the issuing authority, edition, grade, track, semester, and actual document contents using source evidence.
- PDF extraction is not equivalent to full textbook understanding. OCR, diagrams, tables, and page images require review. If the curriculum authority uses an official view-only reader, the agent must work within its permitted browser access or ask the user for a copy; it must not bypass download restrictions.
- Structural exam validation cannot prove factual correctness, uniqueness of the correct answer, or pedagogical quality. Every question requires source-grounded semantic review.
- PDF export success is not visual QA. Inspect rendered pages for RTL, clipping, missing glyphs, overflow, and blank pages.
- Never claim an edition, coverage, answer, or PDF layout is verified without evidence.

## Data contracts and tests

See `schemas/` for JSON contracts, `examples/` for starter examples, and `tests/` for regression tests.

## Original exam engine

The original `mcq-exam-generator` skill remains the detailed authority for exam architecture, coverage matrices, distractor engineering, nine question patterns, matrix leakage checks, answer-position balancing, answer keys, and its quality rubric. UEE extends it with source verification, cross-subject knowledge mapping, explanations, dossiers, and quality gates; it does not replace the original.
