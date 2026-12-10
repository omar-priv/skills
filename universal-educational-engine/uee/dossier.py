from __future__ import annotations

import html
from pathlib import Path
from typing import Any


CSS = """
@page { size: A4; margin: 18mm 17mm 20mm; @bottom-center { content: counter(page); color: #64748b; font-size: 9pt; } }
:root { color-scheme: light; --ink:#17212b; --muted:#5d6b78; --line:#d9e0e6; --accent:#285c63; --soft:#edf4f3; }
* { box-sizing:border-box; }
body { margin:0; color:var(--ink); font-family:"Noto Naskh Arabic","Noto Sans Arabic","Amiri",serif; font-size:12pt; line-height:1.85; }
main { max-width:850px; margin:0 auto; }
header { border-bottom:3px solid var(--accent); padding-bottom:16px; margin-bottom:28px; }
h1 { font-size:26pt; line-height:1.4; margin:0 0 8px; color:var(--accent); }
h2 { font-size:19pt; margin:30px 0 12px; padding-bottom:7px; border-bottom:1px solid var(--line); }
h3 { font-size:15pt; margin:22px 0 8px; }
p { margin:8px 0 14px; }
.meta,.muted { color:var(--muted); font-size:10pt; }
section { break-inside:auto; }
.callout { background:var(--soft); border-inline-start:4px solid var(--accent); padding:12px 16px; margin:14px 0; break-inside:avoid; }
table { width:100%; border-collapse:collapse; margin:14px 0; font-size:10.5pt; break-inside:auto; }
th,td { border:1px solid var(--line); padding:8px 10px; vertical-align:top; }
th { background:var(--soft); }
[dir="rtl"] { direction:rtl; text-align:right; }
[dir="ltr"] { direction:ltr; text-align:left; }
.page-break { break-before:page; }
@media screen { body { background:#f2f5f6; padding:24px; } main { background:white; padding:36px; box-shadow:0 8px 32px #10203012; } }
@media print { body { font-size:11.5pt; } main { max-width:none; } }
"""


def render_dossier(data: dict[str, Any], output: str | Path) -> Path:
    direction = "rtl" if data.get("language", "ar").startswith("ar") else "ltr"
    title = html.escape(str(data.get("title", "دوسية تعليمية")))
    subtitle = html.escape(str(data.get("subtitle", "")))
    source = html.escape(str(data.get("source_edition", "")))
    sections = data.get("sections", [])
    chunks = []
    for section in sections:
        heading = html.escape(str(section.get("heading", "موضوع")))
        paragraphs = section.get("paragraphs", [])
        body = "".join(f"<p>{html.escape(str(p))}</p>" for p in paragraphs)
        definitions = section.get("definitions", [])
        for item in definitions:
            term = html.escape(str(item.get("term", "")))
            definition = html.escape(str(item.get("definition", "")))
            body += f'<div class="callout"><strong>{term}</strong><br>{definition}</div>'
        examples = section.get("examples", [])
        for example in examples:
            label = html.escape(str(example.get("label", "مثال")))
            text = html.escape(str(example.get("text", "")))
            body += f'<div class="callout"><strong>{label}</strong><br>{text}</div>'
        refs = section.get("page_refs", [])
        if refs:
            body += f'<p class="muted">صفحات المصدر: {html.escape(", ".join(map(str, refs)))}</p>'
        chunks.append(f"<section><h2>{heading}</h2>{body}</section>")

    document = f"""<!doctype html>
<html lang="{html.escape(data.get('language','ar'))}" dir="{direction}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{CSS}</style></head>
<body><main><header><h1>{title}</h1><p>{subtitle}</p><p class="meta">{source}</p></header>
<nav aria-label="جدول المحتويات"><h2>الفهرس</h2><ol>{''.join(f'<li>{html.escape(str(s.get("heading","موضوع")))}</li>' for s in sections)}</ol></nav>
{''.join(chunks)}
</main></body></html>"""
    target = Path(output)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.suffix.lower() == ".pdf":
        try:
            from weasyprint import HTML  # type: ignore
        except ImportError as exc:
            raise RuntimeError("PDF export requires: pip install -e '.[pdf-export]'") from exc
        HTML(string=document, base_url=str(target.parent.resolve())).write_pdf(str(target))
    else:
        target.write_text(document, encoding="utf-8")
    return target
