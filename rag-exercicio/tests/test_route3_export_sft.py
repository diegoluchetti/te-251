"""Smoke tests for Route 3 SFT export."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def test_export_sft_jsonl_small(tmp_path: Path) -> None:
    root = repo_root()
    sections = (
        root
        / "extra-section-chunking"
        / "main"
        / "routes"
        / "route-02-section-aware-ui-rag"
        / "data"
        / "sections"
        / "part25_sections.jsonl"
    )
    bench = root / "src" / "benchmark" / "benchmark_b_prompts_en.json"
    if not sections.is_file() or not bench.is_file():
        import pytest

        pytest.skip("Section corpus or benchmark JSON not present")
    out = tmp_path / "sft_mini.jsonl"
    script = (
        root
        / "extra-section-chunking"
        / "main"
        / "routes"
        / "route-03-unsloth-finetuning-runpod"
        / "scripts"
        / "export_sft_jsonl.py"
    )
    r = subprocess.run(
        [
            sys.executable,
            str(script),
            "--sections-jsonl",
            str(sections),
            "--benchmark-json",
            str(bench),
            "--out",
            str(out),
            "--max-rows",
            "15",
            "--excerpt-chars",
            "2000",
        ],
        cwd=str(root),
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert r.returncode == 0, r.stderr + r.stdout
    lines = out.read_text(encoding="utf-8").strip().splitlines()
    assert len(lines) >= 15
    for line in lines[:3]:
        obj = json.loads(line)
        assert "messages" in obj
        assert len(obj["messages"]) == 3
        assert obj["messages"][0]["role"] == "system"

