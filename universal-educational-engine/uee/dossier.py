from __future__ import annotations

import html
from pathlib import Path
from typing import Any


CSS = """
@page { size: A4; margin: 18mm 17mm 20mm; @bottom-center { content: counter(page); color: #64748b; font-size: 9pt; } }
:root { color-scheme: light; --ink:#17212b; --muted:#5d6b78; --line:#d9e0e6; --accent:#285c63; --soft:#edf4f3; --warning:#fff7e8; }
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
.exception { background:var(--warning); border-inline-start-color:#b7791f; }
table { width:100%; border-collapse:collapse; margin:14px 0; font-size:10.5pt; break-inside:auto; }
th,td { border:1px solid var(--line); padding:8px 10px; vertical-align:top; }
th { background:var(--soft); }
li { margin:4px 0; }
[dir="rtl"] { direction:rtl; text-align:right; }
[dir="ltr"] { direction:ltr; text-align:left; }
a { color:var(--accent); text-decoration:none; }
.toc { padding:14px 18px; background:#f7f9fa; border:1px solid var(--line); }
.page-break { break-before:page; }
@media screen { body { background:#f2f5f6; padding:24px; } main { background:white; padding:36px; box-shadow:0 8px 32px #10203012; } }
@media print { body { font-size:11.5pt; } main { max-width:none; } }
"""


def _e(value: Any) -> str:
    return html.escape(str(value if value is not None else ""))


def _render_list(items: Any) -> str:
    if not isinstance(items, list) or not items:
        return ""
    return "<ul>" + "".join(f"<li>{_e(item)}</li>" for item in items) + "</ul>"


def _render_table(table: Any) -> str:
    if not isinstance(table, dict):
        return ""
    headers = table.get("headers", [])
    rows = table.get("rows", [])
    if not isinstance(headers, list) or not isinstance(rows, list):
        return ""
    head = "<thead><tr>" + "".join(f"<th>{_e(cell)}</th>" for cell in headers) + "</tr></thead>" if headers else ""
    body_rows = []
    for row in rows:
        if isinstance(row, (list, tuple)):
            body_rows.append("<tr>" + "".join(f"<td>{_e(cell)}</td>" for cell in row) + "</tr>")
    if not head and not body_rows:
        return ""
    return "<table>" + head + "<tbody>" + "".join(body_rows) + "</tbody></table>"


def _render_callouts(items: Any, label_key: str, body_key: str, default_label: str, css_class: str = "") -> str:
    if not isinstance(items, list):
        return ""
    rendered = []
    for item in items:
        if not isinstance(item, dict):
            continue
        label = _e(item.get(label_key, default_label))
        body = _e(item.get(body_key, ""))
        rendered.append(f'<div class="callout {css_class}"><strong>{label}</strong><br>{body}</div>')
    return "".join(rendered)


def render_dossier(data: dict[str, Any], output: str | Path) -> Path:
    if not isinstance(data, dict):
        raise ValueError("Dossier input must be a JSON object.")

    language = str(data.get("language", "ar"))
    direction = "rtl" if language.casefold().startswith("ar") else "ltr"
    title = _e(data.get("title", "دوسية تعليمية"))
    subtitle = _e(data.get("subtitle", ""))
    source = _e(data.get("source_edition", ""))
    sections = data.get("sections", [])
    if not isinstance(sections, list):
        raise ValueError("Dossier sections must be a JSON array.")

    chunks: list[str] = []
    toc_items: list[str] = []
    for index, section in enumerate(sections, start=1):
        if not isinstance(section, dict):
            continue
        section_id = f"section-{index}"
        heading_text = str(section.get("heading", f"موضوع {index}"))
        heading = _e(heading_text)
        toc_items.append(f'<li><a href="#{section_id}">{heading}</a></li>')

        body = "".join(f"<p>{_e(p)}</p>" for p in section.get("paragraphs", []) if p is not None) if isinstance(section.get("paragraphs", []), list) else ""
        summary = section.get("summary")
        if summary:
            body += f'<div class="callout"><strong>الخلاصة</strong><br>{_e(summary)}</div>'

        body += _render_callouts(section.get("definitions", []), "term", "definition", "تعريف")
        body += _render_callouts(section.get("rules", []), "title", "text", "قاعدة")
        body += _render_callouts(section.get("exceptions", []), "title", "text", "استثناء", "exception")
        body += _render_callouts(section.get("examples", []), "label", "text", "مثال")
        body += _render_callouts(section.get("worked_examples", []), "title", "solution", "مثال محلول")
        body += _render_callouts(section.get("common_mistakes", []), "mistake", "correction", "خطأ شائع", "exception")

        for table in section.get("tables", []) if isinstance(section.get("tables", []), list) else []:
            body += _render_table(table)

        for comparison in section.get("comparisons", []) if isinstance(section.get("comparisons", []), list) else []:
            if isinstance(comparison, dict):
                body += f'<h3>{_e(comparison.get("title", "مقارنة"))}</h3>'
                body += _render_table(comparison.get("table", {}))
                body += _render_list(comparison.get("points", []))

        body += _render_list(section.get("key_points", []))
        body += _render_list(section.get("formulas", []))

        refs = section.get("page_refs", [])
        if isinstance(refs, list) and refs:
            body += f'<p class="muted">صفحات المصدر: {_e(", ".join(map(str, refs)))}</p>'
        chunks.append(f'<section id="{section_id}"><h2>{heading}</h2>{body}</section>')

    toc = f'<nav class="toc" aria-label="جدول المحتويات"><h2>الفهرس</h2><ol>{"".join(toc_items)}</ol></nav>' if toc_items else ""
    document = f"""<!doctype html>
<html lang="{_e(language)}" dir="{direction}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{CSS}</style></head>
<body><main><header><h1>{title}</h1><p>{subtitle}</p><p class="meta">{source}</p></header>
{toc}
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
