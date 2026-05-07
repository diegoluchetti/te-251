"""Validate section-aware chunks for Route 02."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


REQUIRED_FIELDS = (
    "section_id",
    "subpart",
    "title",
    "text",
    "cross_references",
    "modal_keywords",
    "start_page",
    "end_page",
    "source_file",
)
SECTION_ID_RE = re.compile(r"^25\.\d{1,4}[A-Za-z-]*$")
ALLOWED_MODAL_TERMS = {"must", "shall", "may", "unless", "should", "required"}


def validate_section(section: dict, line_number: int) -> list[str]:
    errors = []

    for field in REQUIRED_FIELDS:
        if field not in section:
            errors.append(f"line {line_number}: missing required field {field}")

    if errors:
        return errors

    if not SECTION_ID_RE.match(str(section["section_id"])):
        errors.append(f"line {line_number}: invalid section_id {section['section_id']}")

    if not str(section["title"]).strip():
        errors.append(f"line {line_number}: title is empty")

    if not str(section["text"]).strip():
        errors.append(f"line {line_number}: text is empty")

    if int(section["start_page"]) > int(section["end_page"]):
        errors.append(f"line {line_number}: start_page is greater than end_page")

    if not isinstance(section["cross_references"], list):
        errors.append(f"line {line_number}: cross_references must be a list")
    else:
        for ref in section["cross_references"]:
            if not SECTION_ID_RE.match(str(ref)):
                errors.append(f"line {line_number}: invalid cross reference {ref}")

    if not isinstance(section["modal_keywords"], list):
        errors.append(f"line {line_number}: modal_keywords must be a list")
    else:
        for modal in section["modal_keywords"]:
            if modal not in ALLOWED_MODAL_TERMS:
                errors.append(f"line {line_number}: invalid modal keyword {modal}")

    return errors


def load_jsonl(path: Path) -> list[dict]:
    sections = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            section = json.loads(line)
            section["_line_number"] = line_number
            sections.append(section)
    return sections


def validate_collection(sections: list[dict], min_sections: int = 100, max_short_ratio: float = 0.10) -> list[str]:
    errors = []
    short_sections = 0
    cross_ref_count = 0

    if len(sections) < min_sections:
        errors.append(f"collection: extracted {len(sections)} sections, expected at least {min_sections}")

    for index, section in enumerate(sections, start=1):
        line_number = int(section.get("_line_number", index))
        errors.extend(validate_section(section, line_number))
        text = str(section.get("text", "")).strip()
        if "[Reserved]" not in text and len(text) < 40:
            short_sections += 1
        cross_ref_count += len(section.get("cross_references", []))

    if sections and short_sections / len(sections) > max_short_ratio:
        threshold = f"{max_short_ratio:.0%}"
        errors.append(f"collection: {short_sections} sections shorter than 40 chars exceeds {threshold} threshold")

    if sections and cross_ref_count == 0:
        errors.append("collection: no cross references found")

    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate Route 02 section JSONL.")
    parser.add_argument("--jsonl", type=Path, required=True)
    parser.add_argument("--min-sections", type=int, default=100)
    parser.add_argument("--max-short-ratio", type=float, default=0.10)
    args = parser.parse_args()

    sections = load_jsonl(args.jsonl)
    errors = validate_collection(sections, min_sections=args.min_sections, max_short_ratio=args.max_short_ratio)

    if errors:
        print("Validation failed")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print("Validation passed")
    print(f"Sections: {len(sections)}")
    short_sections = sum(1 for section in sections if "[Reserved]" not in str(section.get("text", "")) and len(str(section.get("text", "")).strip()) < 40)
    print(f"Heading-only/short sections: {short_sections}")


if __name__ == "__main__":
    main()
