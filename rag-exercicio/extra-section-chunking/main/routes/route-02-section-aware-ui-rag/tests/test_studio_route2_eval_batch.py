"""CLI validation for studio_route2_eval_batch.py (no Studio required)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def _script() -> Path:
    return Path(__file__).resolve().parents[1] / "scripts" / "studio_route2_eval_batch.py"


def test_only_slugs_rejects_unknown() -> None:
    proc = subprocess.run(
        [sys.executable, str(_script()), "--only-slugs", "not_a_slug"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode != 0
    out = (proc.stderr or "") + (proc.stdout or "")
    assert "unknown slug" in out.lower()


def test_only_slugs_llama_parses() -> None:
    proc = subprocess.run(
        [sys.executable, str(_script()), "--only-slugs", "llama3_2_1b", "--help"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "--only-slugs" in proc.stdout
