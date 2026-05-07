from __future__ import annotations

import importlib.util
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "extract_sections.py"
spec = importlib.util.spec_from_file_location("route02_extract_sections", SCRIPT_PATH)
extract_sections = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(extract_sections)


def test_find_section_headings_with_section_symbol():
    text = "§ 25.571 Damage-tolerance and fatigue evaluation of structure.\n(a) General."

    headings = extract_sections.find_section_headings(text)

    assert headings[0]["section_id"] == "25.571"
    assert headings[0]["title"] == "Damage-tolerance and fatigue evaluation of structure"


def test_find_section_headings_with_sec_prefix():
    text = "Sec. 25.1309 Equipment, systems, and installations.\nThe equipment must be designed."

    headings = extract_sections.find_section_headings(text)

    assert headings[0]["section_id"] == "25.1309"
    assert headings[0]["title"] == "Equipment, systems, and installations"


def test_build_sections_extracts_cross_refs_and_modals():
    pages = [
        {
            "page_number": 10,
            "text": (
                "Subpart D--Design and Construction\n"
                "§ 25.571 Damage-tolerance and fatigue evaluation of structure.\n"
                "The applicant must evaluate damage tolerance under § 25.613 and 25.619.\n"
                "§ 25.613 Material strength properties and design values.\n"
                "The values may be established by tests unless otherwise shown.\n"
            ),
        }
    ]

    sections = extract_sections.build_sections(pages, source_file="part25.pdf")

    assert len(sections) == 2
    assert sections[0]["section_id"] == "25.571"
    assert sections[0]["subpart"] == "D"
    assert sections[0]["cross_references"] == ["25.613", "25.619"]
    assert sections[0]["modal_keywords"] == ["must"]
    assert sections[1]["modal_keywords"] == ["may", "unless"]


def test_filter_pages_by_start_page_removes_front_matter():
    pages = [
        {"page_number": 1, "text": "§ 25.1 Applicability."},
        {"page_number": 22, "text": "§ 25.1 Applicability.\nThis part must be followed."},
    ]

    filtered = extract_sections.filter_pages(pages, start_page=22)

    assert filtered == [{"page_number": 22, "text": "§ 25.1 Applicability.\nThis part must be followed."}]


def test_markdown_export_keeps_duplicate_section_filenames(tmp_path):
    sections = [
        {
            "section_id": "25.1",
            "subpart": "A",
            "title": "General",
            "text": "First section text.",
            "cross_references": [],
            "modal_keywords": [],
            "start_page": 1,
            "end_page": 1,
            "source_file": "part25.pdf",
        },
        {
            "section_id": "25.1",
            "subpart": "A",
            "title": "General",
            "text": "Second section text.",
            "cross_references": [],
            "modal_keywords": [],
            "start_page": 2,
            "end_page": 2,
            "source_file": "part25.pdf",
        },
    ]

    extract_sections.write_markdown_sections(sections, tmp_path)

    assert len(list(tmp_path.glob("*.md"))) == 2
