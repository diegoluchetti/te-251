"""Extract section-aware chunks from the local 14 CFR Part 25 PDF."""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path


SECTION_HEADING_RE = re.compile(
    r"(?m)^\s*(?:§\s*|Sec\.\s*)?(25\.\d{1,4}[A-Za-z-]*)\s+([^\n]+?)\.?\s*$"
)
SUBPART_RE = re.compile(r"(?mi)^\s*Subpart\s+([A-Z])\s*(?:--|-|—)?\s*([^\n]*)$")
CROSS_REF_RE = re.compile(r"(?:§\s*)?\b(25\.\d{1,4}[A-Za-z-]*)\b")
MODAL_TERMS = ("must", "shall", "may", "unless", "should", "required")


def clean_title(title: str) -> str:
    return re.sub(r"\s+", " ", title).strip().rstrip(".")


def find_section_headings(text: str) -> list[dict]:
    headings = []
    for match in SECTION_HEADING_RE.finditer(text):
        headings.append(
            {
                "section_id": match.group(1),
                "title": clean_title(match.group(2)),
                "start": match.start(),
                "end": match.end(),
            }
        )
    return headings


def find_subparts(text: str) -> list[dict]:
    subparts = []
    for match in SUBPART_RE.finditer(text):
        subparts.append(
            {
                "subpart": match.group(1),
                "title": clean_title(match.group(2)),
                "start": match.start(),
            }
        )
    return subparts


def unique_in_order(values: list[str]) -> list[str]:
    seen = set()
    ordered = []
    for value in values:
        if value not in seen:
            ordered.append(value)
            seen.add(value)
    return ordered


def extract_cross_references(text: str, own_section_id: str) -> list[str]:
    refs = [match.group(1) for match in CROSS_REF_RE.finditer(text)]
    refs = [ref for ref in refs if ref != own_section_id]
    return unique_in_order(refs)


def extract_modal_keywords(text: str) -> list[str]:
    found = []
    lower_text = text.lower()
    for term in MODAL_TERMS:
        match = re.search(rf"\b{re.escape(term)}\b", lower_text)
        if match:
            found.append((match.start(), term))
    return [term for _, term in sorted(found)]


def extract_pdf_pages(pdf_path: Path) -> list[dict]:
    try:
        import fitz  # type: ignore
    except ImportError as exc:
        raise SystemExit("PyMuPDF is required. Install with: python -m pip install pymupdf") from exc

    pages = []
    with fitz.open(pdf_path) as document:
        for index, page in enumerate(document, start=1):
            pages.append({"page_number": index, "text": page.get_text("text")})
    return pages


def filter_pages(pages: list[dict], start_page: int = 1) -> list[dict]:
    return [page for page in pages if int(page["page_number"]) >= start_page]


def combine_pages(pages: list[dict]) -> tuple[str, list[dict]]:
    combined_parts = []
    spans = []
    offset = 0
    for page in pages:
        page_text = page.get("text", "") or ""
        start = offset
        combined_parts.append(page_text)
        offset += len(page_text)
        combined_parts.append("\n")
        offset += 1
        spans.append({"page_number": int(page["page_number"]), "start": start, "end": offset})
    return "".join(combined_parts), spans


def page_for_offset(offset: int, page_spans: list[dict]) -> int:
    for span in page_spans:
        if span["start"] <= offset <= span["end"]:
            return span["page_number"]
    return page_spans[-1]["page_number"] if page_spans else 0


def subpart_for_offset(offset: int, subparts: list[dict]) -> str:
    current = ""
    for subpart in subparts:
        if subpart["start"] <= offset:
            current = subpart["subpart"]
        else:
            break
    return current


def build_sections(pages: list[dict], source_file: str) -> list[dict]:
    text, page_spans = combine_pages(pages)
    headings = find_section_headings(text)
    subparts = find_subparts(text)
    sections = []

    for index, heading in enumerate(headings):
        next_start = headings[index + 1]["start"] if index + 1 < len(headings) else len(text)
        section_text = text[heading["start"] : next_start].strip()
        section = {
            "section_id": heading["section_id"],
            "subpart": subpart_for_offset(heading["start"], subparts),
            "title": heading["title"],
            "text": section_text,
            "cross_references": extract_cross_references(section_text, heading["section_id"]),
            "modal_keywords": extract_modal_keywords(section_text),
            "start_page": page_for_offset(heading["start"], page_spans),
            "end_page": page_for_offset(max(heading["start"], next_start - 1), page_spans),
            "source_file": source_file,
        }
        sections.append(section)

    return sections


def write_jsonl(sections: list[dict], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="\n") as handle:
        for section in sections:
            handle.write(json.dumps(section, ensure_ascii=False) + "\n")


def write_index_csv(sections: list[dict], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "section_id",
                "subpart",
                "title",
                "start_page",
                "end_page",
                "cross_references",
                "modal_keywords",
                "text_chars",
            ],
        )
        writer.writeheader()
        for section in sections:
            writer.writerow(
                {
                    "section_id": section["section_id"],
                    "subpart": section["subpart"],
                    "title": section["title"],
                    "start_page": section["start_page"],
                    "end_page": section["end_page"],
                    "cross_references": "|".join(section["cross_references"]),
                    "modal_keywords": "|".join(section["modal_keywords"]),
                    "text_chars": len(section["text"]),
                }
            )


def safe_filename(section_id: str, title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return f"{section_id.replace('.', '-')}-{slug[:80]}.md"


def write_markdown_sections(sections: list[dict], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for old_file in output_dir.glob("*.md"):
        old_file.unlink()
    used_filenames: dict[str, int] = {}
    for section in sections:
        filename = safe_filename(section["section_id"], section["title"])
        used_filenames[filename] = used_filenames.get(filename, 0) + 1
        if used_filenames[filename] > 1:
            stem = Path(filename).stem
            filename = f"{stem}-{used_filenames[filename]}.md"
        path = output_dir / filename
        content = "\n".join(
            [
                f"# §{section['section_id']} {section['title']}",
                "",
                f"Subpart: {section['subpart'] or 'unknown'}",
                f"Pages: {section['start_page']}-{section['end_page']}",
                f"Cross references: {', '.join(section['cross_references']) or 'none'}",
                f"Modal keywords: {', '.join(section['modal_keywords']) or 'none'}",
                f"Source file: {section['source_file']}",
                "",
                "## Source Text",
                "",
                section["text"],
                "",
            ]
        )
        path.write_text(content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract Part 25 section chunks.")
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--out-jsonl", type=Path, required=True)
    parser.add_argument("--out-index", type=Path, required=True)
    parser.add_argument("--out-markdown-dir", type=Path)
    parser.add_argument("--start-page", type=int, default=1)
    args = parser.parse_args()

    pages = filter_pages(extract_pdf_pages(args.pdf), start_page=args.start_page)
    sections = build_sections(pages, source_file=args.pdf.name)
    write_jsonl(sections, args.out_jsonl)
    write_index_csv(sections, args.out_index)
    if args.out_markdown_dir:
        write_markdown_sections(sections, args.out_markdown_dir)
    print(f"Extracted {len(sections)} sections")


if __name__ == "__main__":
    main()
