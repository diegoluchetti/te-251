"""Prepare Route 02 section chunks as seed data for Unsloth Studio."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


ROUTE_ID = "route-02-section-aware-ui-rag"
FIELDNAMES = [
    "route",
    "source_file",
    "section_id",
    "subpart",
    "title",
    "page_range",
    "cross_references",
    "modal_keywords",
    "retrieval_label",
    "text",
]


def load_sections(path: Path) -> list[dict]:
    sections = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                sections.append(json.loads(line))
    return sections


def build_seed_row(section: dict) -> dict:
    section_id = str(section["section_id"])
    title = str(section["title"])
    return {
        "route": ROUTE_ID,
        "source_file": section["source_file"],
        "section_id": section_id,
        "subpart": section.get("subpart", ""),
        "title": title,
        "page_range": f"{section['start_page']}-{section['end_page']}",
        "cross_references": "|".join(section.get("cross_references", [])),
        "modal_keywords": "|".join(section.get("modal_keywords", [])),
        "retrieval_label": f"§{section_id} {title}",
        "text": section["text"],
    }


def write_jsonl(rows: list[dict], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_csv(rows: list[dict], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)


def write_readme(output_dir: Path, row_count: int) -> None:
    content = f"""# Unsloth Studio Import - Route 02

This folder contains the section-aware seed data for **Unsloth Studio Data Recipes**.

## Files

- `part25_section_seed.jsonl`: preferred local seed file for Unsloth Studio.
- `part25_section_seed.csv`: CSV alternative if the JSONL upload path is less convenient.

## Import Procedure

1. Open Unsloth Studio locally.
2. Go to `Data Recipes`.
3. Create a recipe named `TE-251 Route 2 Section Chunks`.
4. Add a local seed/data block using `part25_section_seed.jsonl`.
5. Preserve these fields in the recipe output: `section_id`, `title`, `page_range`, `cross_references`, `modal_keywords`, and `text`.
6. Use `retrieval_label` and `text` as the main retrieval/context fields for the aviation regulatory assistant task.
7. Validate the recipe, run a preview, then run the full dataset build.
8. Use the same model set from Route 1 for evaluation so the comparison measures the memory/chunking route, not a model change.

## Current Package

- Rows: {row_count}
- Route: `route-02-section-aware-ui-rag`
- Tool commitment: Unsloth Studio is mandatory for Route 2.
"""
    (output_dir / "README.md").write_text(content, encoding="utf-8")


def write_unsloth_package(sections: list[dict], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    rows = [build_seed_row(section) for section in sections]
    write_jsonl(rows, output_dir / "part25_section_seed.jsonl")
    write_csv(rows, output_dir / "part25_section_seed.csv")
    write_readme(output_dir, len(rows))


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare Route 02 seed data for Unsloth Studio.")
    parser.add_argument("--sections-jsonl", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    sections = load_sections(args.sections_jsonl)
    write_unsloth_package(sections, args.output_dir)
    print(f"Prepared {len(sections)} Unsloth Studio seed rows")


if __name__ == "__main__":
    main()
