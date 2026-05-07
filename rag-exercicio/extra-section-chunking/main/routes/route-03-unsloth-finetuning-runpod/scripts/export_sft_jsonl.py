"""Export chat-format JSONL for Route 3 SFT (messages list, Unsloth-compatible)."""

from __future__ import annotations

import argparse
import json
import random
import re
from pathlib import Path
from typing import Any

SYSTEM = (
    "You are an aviation regulatory assistant for 14 CFR Part 25 (transport category airplanes). "
    "Answer using only the regulatory excerpt provided in the user message. "
    "If the excerpt is insufficient, say so explicitly. "
    "When citing, use § 25.x form when the section appears in the excerpt."
)


def tokenize_norm(s: str) -> set[str]:
    return {w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9-]{1,48}", s)}


def best_section_for_question(question: str, rubric: str, sections: list[dict[str, Any]]) -> dict[str, Any]:
    q = tokenize_norm(f"{question} {rubric}")
    if not q:
        return sections[0]
    best, best_s = sections[0], -1.0
    for sec in sections:
        blob = f"{sec.get('title', '')} {sec.get('text', '')} {sec.get('section_id', '')}"
        t = tokenize_norm(blob)
        if not t:
            continue
        inter = len(q & t)
        score = inter / (len(q) ** 0.5 * max(1, len(t)) ** 0.5)
        if score > best_s:
            best, best_s = sec, score
    return best


def truncate(s: str, n: int) -> str:
    s = s.strip()
    if len(s) <= n:
        return s
    return s[: n - 3] + "..."


def load_sections(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rows.append(json.loads(line))
    return rows


def load_benchmark(path: Path) -> dict[str, dict[str, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    out: dict[str, dict[str, str]] = {}
    for k, v in data.items():
        if isinstance(v, dict):
            out[str(k)] = {
                "question": str(v.get("question", "")),
                "rubric": str(v.get("rubric", "")),
            }
    return out


def section_sft_row(sec: dict[str, Any], excerpt_chars: int) -> dict[str, Any]:
    sid = str(sec.get("section_id", ""))
    title = str(sec.get("title", ""))
    text = str(sec.get("text", ""))
    excerpt = truncate(text, excerpt_chars)
    user = (
        f"Regulatory excerpt from 14 CFR Part 25 § {sid} — {title}:\n\n"
        f"---\n{excerpt}\n---\n\n"
        f"In 2–4 sentences, state what this section establishes, grounded only in the excerpt."
    )
    body_start = text
    assistant = f"§ {sid} ({title}) establishes: {truncate(body_start, 1200)}"
    return {
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": user},
            {"role": "assistant", "content": assistant},
        ]
    }


def benchmark_sft_row(
    prompt_id: str,
    question: str,
    rubric: str,
    sec: dict[str, Any],
    excerpt_chars: int,
) -> dict[str, Any]:
    sid = str(sec.get("section_id", ""))
    title = str(sec.get("title", ""))
    text = str(sec.get("text", ""))
    excerpt = truncate(text, excerpt_chars)
    user = (
        f"Benchmark task ({prompt_id}). Question:\n{question}\n\n"
        f"Rubric (ground answers in the excerpt only):\n{rubric}\n\n"
        f"Regulatory excerpt (§ {sid} — {title}):\n---\n{excerpt}\n---"
    )
    assistant = (
        f"Using only the excerpt from § {sid}, address the question in a way consistent with this rubric: {rubric} "
        "If the excerpt is insufficient for a complete answer, state that limitation explicitly."
    )
    return {
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": user},
            {"role": "assistant", "content": assistant},
        ],
        "meta": {"prompt_id": prompt_id, "paired_section_id": sid},
    }


def abstention_rows(sections: list[dict[str, Any]], rng: random.Random) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    if len(sections) < 2:
        return out
    order = sections[:]
    rng.shuffle(order)
    for i in range(min(5, len(order))):
        a = order[i]
        b = order[(i + 1) % len(order)]
        excerpt = truncate(str(a.get("text", "")), 1500)
        q = (
            f"Question: State a specific requirement from § {b.get('section_id')} ({b.get('title')}) "
            "that is not covered by the excerpt below.\n\n"
            f"Excerpt from § {a.get('section_id')} only:\n---\n{excerpt}\n---"
        )
        ast = (
            "The provided excerpt does not contain sufficient information; "
            f"it only covers § {a.get('section_id')}, not the requested detail of § {b.get('section_id')}."
        )
        out.append(
            {
                "messages": [
                    {"role": "system", "content": SYSTEM},
                    {"role": "user", "content": q},
                    {"role": "assistant", "content": ast},
                ],
                "meta": {"type": "abstention"},
            }
        )
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sections-jsonl", type=Path, required=True)
    ap.add_argument("--benchmark-json", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--max-rows", type=int, default=0, help="Cap section-derived rows (0 = all sections)")
    ap.add_argument("--excerpt-chars", type=int, default=6000)
    ap.add_argument("--skip-benchmark-rows", action="store_true")
    ap.add_argument("--skip-abstention", action="store_true")
    args = ap.parse_args()

    rng = random.Random(args.seed)
    sections = load_sections(args.sections_jsonl)
    if not sections:
        raise SystemExit(f"No sections loaded from {args.sections_jsonl}")

    args.out.parent.mkdir(parents=True, exist_ok=True)

    bench = load_benchmark(args.benchmark_json)
    rows_out: list[dict[str, Any]] = []

    section_limit = args.max_rows if args.max_rows > 0 else len(sections)
    for sec in sections[:section_limit]:
        rows_out.append(section_sft_row(sec, args.excerpt_chars))

    if not args.skip_benchmark_rows:
        for pid in sorted(bench.keys()):
            b = bench[pid]
            sec = best_section_for_question(b["question"], b["rubric"], sections)
            rows_out.append(benchmark_sft_row(pid, b["question"], b["rubric"], sec, args.excerpt_chars))

    if not args.skip_abstention:
        rows_out.extend(abstention_rows(sections, rng))

    with args.out.open("w", encoding="utf-8") as f:
        for row in rows_out:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"Wrote {len(rows_out)} rows to {args.out}")


if __name__ == "__main__":
    main()
