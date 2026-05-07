"""Tests for lexical retrieval helpers in studio_route2_eval."""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path


def _load_module():
    path = Path(__file__).resolve().parents[1] / "scripts" / "studio_route2_eval.py"
    spec = importlib.util.spec_from_file_location("studio_route2_eval", path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_tokenize_drops_stopwords():
    mod = _load_module()
    t = mod.tokenize("The transport category airplane and the weight limits")
    assert "transport" in t and "weight" in t and "limits" in t
    assert "the" not in t and "and" not in t


def test_lexical_score_prefers_matching_section():
    mod = _load_module()
    sec_a = {"title": "Weight and balance", "text": "center of gravity limits must be respected", "retrieval_label": ""}
    sec_b = {"title": "Fire protection", "text": "flammability tests for cabin materials", "retrieval_label": ""}
    q = "What are center of gravity limits under Part 25?"
    assert mod.lexical_score(q, sec_a) > mod.lexical_score(q, sec_b)


def test_pick_top_sections_order():
    mod = _load_module()
    sections = [
        {"section_id": "1", "title": "Alpha", "text": "zzz unrelated", "retrieval_label": ""},
        {"section_id": "2", "title": "Beta weight", "text": "weight balance envelope", "retrieval_label": ""},
    ]
    top = mod.pick_top_sections(sections, "weight limits", "must discuss balance", k=1)
    assert top[0][0]["section_id"] == "2"


def test_load_env_file_does_not_override(tmp_path):
    mod = _load_module()
    p = tmp_path / ".env"
    os.environ["ROUTE02_TEST_VAR"] = "from_env"
    p.write_text('ROUTE02_TEST_VAR=from_file\nROUTE02_NEW_ONLY=newval\n', encoding="utf-8")
    mod.load_env_file(p)
    assert os.environ["ROUTE02_TEST_VAR"] == "from_env"
    assert os.environ["ROUTE02_NEW_ONLY"] == "newval"
    del os.environ["ROUTE02_TEST_VAR"]
    del os.environ["ROUTE02_NEW_ONLY"]


def test_resolve_studio_bearer_token_api_key(monkeypatch):
    mod = _load_module()
    for k in (
        "UNSLOTH_STUDIO_TOKEN",
        "UNSLOTH_STUDIO_API_KEY",
        "UNSLOTH_STUDIO_PASSWORD",
    ):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("UNSLOTH_STUDIO_API_KEY", "sk-unsloth-testkey")
    assert mod.resolve_studio_bearer_token("http://127.0.0.1:8888") == "sk-unsloth-testkey"


def test_resolve_studio_bearer_token_token_wins_over_api_key(monkeypatch):
    mod = _load_module()
    monkeypatch.setenv("UNSLOTH_STUDIO_TOKEN", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.x.y")
    monkeypatch.setenv("UNSLOTH_STUDIO_API_KEY", "sk-unsloth-other")
    monkeypatch.delenv("UNSLOTH_STUDIO_PASSWORD", raising=False)
    assert mod.resolve_studio_bearer_token("http://127.0.0.1:8888").startswith("eyJ")


def test_wait_until_model_active(monkeypatch):
    mod = _load_module()
    seq = iter(
        [
            {"active_model": None, "loading": ["x"]},
            {"active_model": "m", "loading": []},
        ]
    )

    def fake_status(_b, _t):
        return next(seq)

    monkeypatch.setattr(mod, "studio_status", fake_status)
    assert mod.wait_until_model_active("http://x", "tok", timeout_s=5.0, poll_s=0.01) == "m"
