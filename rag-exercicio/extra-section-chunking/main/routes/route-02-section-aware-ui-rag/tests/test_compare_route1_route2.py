from __future__ import annotations

import importlib.util
from pathlib import Path


def _load():
    path = Path(__file__).resolve().parents[1] / "scripts" / "compare_route1_route2_bench.py"
    spec = importlib.util.spec_from_file_location("cmp", path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_studio_matches_route1_model():
    m = _load()
    assert m.studio_matches_route1_model("unsloth/gemma-3-1b-GGUF", "gemma3:1b")
    assert m.studio_matches_route1_model("Qwen2.5-0.5B", "qwen2.5:0.5b")
    assert m.studio_matches_route1_model("Llama-3.2-1B", "llama3.2:1b")
    assert not m.studio_matches_route1_model("Llama-3.2-1B", "gemma3:1b")


def test_pick_route2_for_row_latest():
    m = _load()
    rows = [
        {"prompt_id": "B1", "studio_active_model": "gemma-A", "latency_seconds": 1},
        {"prompt_id": "B1", "studio_active_model": "gemma-B", "latency_seconds": 2},
    ]
    assert m.pick_route2_for_row(rows, "B1", "gemma3:1b")["latency_seconds"] == 2
