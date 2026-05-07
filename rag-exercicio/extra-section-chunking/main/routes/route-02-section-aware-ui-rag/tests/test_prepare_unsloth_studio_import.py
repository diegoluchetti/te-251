from __future__ import annotations

import importlib.util
import json
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "prepare_unsloth_studio_import.py"
spec = importlib.util.spec_from_file_location("route02_prepare_unsloth", SCRIPT_PATH)
prepare_unsloth = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(prepare_unsloth)


def test_build_seed_row_preserves_section_metadata():
    section = {
        "section_id": "25.571",
        "subpart": "D",
        "title": "Damage-tolerance and fatigue evaluation of structure",
        "text": "The applicant must evaluate damage tolerance.",
        "cross_references": ["25.613"],
        "modal_keywords": ["must"],
        "start_page": 113,
        "end_page": 116,
        "source_file": "part25.pdf",
    }

    row = prepare_unsloth.build_seed_row(section)

    assert row["route"] == "route-02-section-aware-ui-rag"
    assert row["section_id"] == "25.571"
    assert row["page_range"] == "113-116"
    assert row["retrieval_label"] == "§25.571 Damage-tolerance and fatigue evaluation of structure"
    assert row["cross_references"] == "25.613"
    assert row["modal_keywords"] == "must"


def test_write_unsloth_package_outputs_jsonl_csv_and_readme(tmp_path):
    sections = [
        {
            "section_id": "25.571",
            "subpart": "D",
            "title": "Damage-tolerance and fatigue evaluation of structure",
            "text": "The applicant must evaluate damage tolerance.",
            "cross_references": ["25.613"],
            "modal_keywords": ["must"],
            "start_page": 113,
            "end_page": 116,
            "source_file": "part25.pdf",
        }
    ]

    prepare_unsloth.write_unsloth_package(sections, tmp_path)

    jsonl_path = tmp_path / "part25_section_seed.jsonl"
    csv_path = tmp_path / "part25_section_seed.csv"
    readme_path = tmp_path / "README.md"
    assert jsonl_path.exists()
    assert csv_path.exists()
    assert readme_path.exists()
    assert json.loads(jsonl_path.read_text(encoding="utf-8").splitlines()[0])["section_id"] == "25.571"
    assert "Unsloth Studio Data Recipes" in readme_path.read_text(encoding="utf-8")
