"""Render the TE-251 Markdown report into styled HTML for PDF conversion."""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path


INLINE_CODE_RE = re.compile(r"`([^`]+)`")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")


def render_inline(text: str) -> str:
    escaped = html.escape(text)
    escaped = INLINE_CODE_RE.sub(r"<code>\1</code>", escaped)
    escaped = BOLD_RE.sub(r"<strong>\1</strong>", escaped)
    return escaped


def is_table_separator(line: str) -> bool:
    stripped = line.strip()
    return stripped.startswith("|") and set(stripped.replace("|", "").replace(":", "").replace("-", "").strip()) == set()


def split_table_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def render_table(lines: list[str], start: int) -> tuple[str, int]:
    header = split_table_row(lines[start])
    rows: list[list[str]] = []
    idx = start + 2
    while idx < len(lines) and lines[idx].strip().startswith("|"):
        rows.append(split_table_row(lines[idx]))
        idx += 1

    thead = "".join(f"<th>{render_inline(cell)}</th>" for cell in header)
    tbody_rows = []
    for row in rows:
        cells = "".join(f"<td>{render_inline(cell)}</td>" for cell in row)
        tbody_rows.append(f"<tr>{cells}</tr>")
    return f"<table><thead><tr>{thead}</tr></thead><tbody>{''.join(tbody_rows)}</tbody></table>", idx


def render_markdown(markdown_text: str) -> str:
    lines = markdown_text.splitlines()
    out: list[str] = []
    paragraph: list[str] = []
    in_list = False
    idx = 0

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            out.append(f"<p>{render_inline(' '.join(paragraph))}</p>")
            paragraph = []

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    while idx < len(lines):
        line = lines[idx].rstrip()
        stripped = line.strip()

        if not stripped:
            flush_paragraph()
            close_list()
            idx += 1
            continue

        if stripped.startswith("|") and idx + 1 < len(lines) and is_table_separator(lines[idx + 1]):
            flush_paragraph()
            close_list()
            table_html, idx = render_table(lines, idx)
            out.append(table_html)
            continue

        if stripped.startswith("# "):
            flush_paragraph()
            close_list()
            out.append(f"<h1>{render_inline(stripped[2:].strip())}</h1>")
        elif stripped.startswith("## "):
            flush_paragraph()
            close_list()
            out.append(f"<h2>{render_inline(stripped[3:].strip())}</h2>")
        elif stripped.startswith("### "):
            flush_paragraph()
            close_list()
            out.append(f"<h3>{render_inline(stripped[4:].strip())}</h3>")
        elif stripped.startswith("#### "):
            flush_paragraph()
            close_list()
            out.append(f"<h4>{render_inline(stripped[5:].strip())}</h4>")
        elif stripped.startswith("- "):
            flush_paragraph()
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{render_inline(stripped[2:].strip())}</li>")
        elif IMAGE_RE.fullmatch(stripped):
            flush_paragraph()
            close_list()
            match = IMAGE_RE.fullmatch(stripped)
            assert match is not None
            alt, src = match.groups()
            out.append(
                '<figure>'
                f'<img src="{html.escape(src, quote=True)}" alt="{html.escape(alt, quote=True)}">'
                f'<figcaption>{render_inline(alt)}</figcaption>'
                '</figure>'
            )
        else:
            close_list()
            paragraph.append(stripped)

        idx += 1

    flush_paragraph()
    close_list()
    return "\n".join(out)


def build_html(body: str, title: str) -> str:
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <title>{html.escape(title)}</title>
  <style>
    @page {{
      size: A4;
      margin: 18mm 16mm 20mm 16mm;
      @bottom-center {{
        content: "TE-251 - Segunda Entrega | pagina " counter(page) " de " counter(pages);
        color: #64748b;
        font-size: 9px;
      }}
    }}
    * {{ box-sizing: border-box; }}
    body {{
      color: #162033;
      font-family: "Noto Sans", "Segoe UI", Arial, sans-serif;
      font-size: 10.5pt;
      line-height: 1.5;
    }}
    h1, h2, h3, h4 {{ color: #0f2f57; line-height: 1.18; }}
    h1 {{
      border-bottom: 4px solid #0f766e;
      font-size: 25pt;
      margin: 0 0 9mm;
      padding-bottom: 5mm;
    }}
    h2 {{
      border-left: 5px solid #0f766e;
      font-size: 15pt;
      margin: 10mm 0 3mm;
      padding-left: 3mm;
    }}
    h3 {{
      color: #155e75;
      font-size: 12pt;
      margin: 6mm 0 2mm;
    }}
    h4 {{
      color: #334155;
      font-size: 10.5pt;
      margin: 4mm 0 1.5mm;
      text-transform: uppercase;
      letter-spacing: 0.4px;
    }}
    p {{ margin: 0 0 3.4mm; }}
    ul {{ margin: 0 0 4mm 5mm; padding-left: 5mm; }}
    li {{ margin-bottom: 1.5mm; }}
    code {{
      background: #eef6f7;
      border: 1px solid #cce5e8;
      border-radius: 4px;
      color: #0f4c5c;
      font-family: "Cascadia Mono", Consolas, monospace;
      font-size: 9pt;
      padding: 0.4mm 1mm;
    }}
    table {{
      border-collapse: collapse;
      margin: 4mm 0 6mm;
      width: 100%;
      page-break-inside: avoid;
    }}
    th {{
      background: #0f2f57;
      color: white;
      font-size: 9.2pt;
      padding: 2.2mm;
      text-align: left;
    }}
    td {{
      border-bottom: 1px solid #dbe5ea;
      padding: 2.1mm;
      vertical-align: top;
    }}
    tr:nth-child(even) td {{ background: #f7fafc; }}
    figure {{
      border: 1px solid #dbe5ea;
      border-radius: 10px;
      margin: 5mm 0 7mm;
      padding: 3mm;
      page-break-inside: avoid;
    }}
    figure img {{
      display: block;
      max-height: 120mm;
      max-width: 100%;
      object-fit: contain;
      width: 100%;
    }}
    figcaption {{
      color: #475569;
      font-size: 9pt;
      margin-top: 2mm;
      text-align: center;
    }}
    .cover {{
      background: linear-gradient(135deg, #0f2f57, #0f766e);
      border-radius: 16px;
      color: white;
      margin-bottom: 10mm;
      padding: 14mm;
    }}
    .cover .eyebrow {{ font-size: 10pt; letter-spacing: 1.2px; text-transform: uppercase; }}
    .cover .title {{ font-size: 26pt; font-weight: 800; line-height: 1.1; margin: 8mm 0 4mm; }}
    .cover .meta {{ color: #d8f3f0; font-size: 11pt; }}
    .note {{
      background: #f0fdfa;
      border-left: 4px solid #0f766e;
      margin: 5mm 0;
      padding: 3mm 4mm;
    }}
  </style>
</head>
<body>
  <section class="cover">
    <div class="eyebrow">TE-251 | Inteligencia Artificial Aplicada ao Setor Aeronautico</div>
    <div class="title">Segunda Entrega: Open WebUI, RAG Local e Benchmark de Modelos</div>
    <div class="meta">Responsavel: Diego Luchetti Rego<br>Entrega 2026.1</div>
  </section>
  <main>
{body}
  </main>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    markdown_text = args.source.read_text(encoding="utf-8")
    body = render_markdown(markdown_text)
    html_text = build_html(body, "TE251 2026.1 - Segunda Entrega")
    args.output.write_text(html_text, encoding="utf-8")


if __name__ == "__main__":
    main()
