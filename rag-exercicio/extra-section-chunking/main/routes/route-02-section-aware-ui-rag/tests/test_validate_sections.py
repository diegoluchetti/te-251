from __future__ import annotations

import importlib.util
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "validate_sections.py"
spec = importlib.util.spec_from_file_location("route02_validate_sections", SCRIPT_PATH)
validate_sections = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(validate_sections)


def test_validate_section_accepts_valid_record():
    section = {
        "section_id": "25.571",
        "subpart": "D",
        "title": "Damage-tolerance and fatigue evaluation of structure",
        "text": "The airplane must satisfy § 25.613.",
        "cross_references": ["25.613"],
        "modal_keywords": ["must"],
        "start_page": 10,
        "end_page": 11,
        "source_file": "part25.pdf",
    }

    errors = validate_sections.validate_section(section, line_number=1)

    assert errors == []


def test_validate_section_rejects_bad_page_range_and_modal():
    section = {
        "section_id": "25.571",
        "subpart": "D",
        "title": "Damage-tolerance and fatigue evaluation of structure",
        "text": "Bad range.",
        "cross_references": ["25.bad"],
        "modal_keywords": ["maybe"],
        "start_page": 12,
        "end_page": 10,
        "source_file": "part25.pdf",
    }

    errors = validate_sections.validate_section(section, line_number=1)

    assert any("start_page" in error for error in errors)
    assert any("cross reference" in error for error in errors)
    assert any("modal" in error for error in errors)


def test_validate_collection_allows_small_heading_only_ratio():
    sections = [
        {
            "section_id": f"25.{100 + index}",
            "subpart": "B",
            "title": "Example",
            "text": "This extracted regulatory section has enough text for validation.",
            "cross_references": ["25.571"] if index == 0 else [],
            "modal_keywords": [],
            "start_page": 10,
            "end_page": 10,
            "source_file": "part25.pdf",
        }
        for index in range(10)
    ]
    sections[0]["text"] = "§ 25.100 Example."

    errors = validate_sections.validate_collection(sections, min_sections=10, max_short_ratio=0.10)

    assert errors == []
