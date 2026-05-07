"""Build ``paper/route_llama_r1234_aggregate.tex``: Llama 3.2 1B, Routes 1--4.

Route 4: ``.../route4-studio-eval/llama3_2_1b/route4_studio_eval.jsonl`` (lexical wiki retrieval).

Re-run after Route 4 Studio eval and JSONL exists.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import statistics
from pathlib import Path
from typing import Any, Optional


def repo_root_from_script() -> Path:
    return Path(__file__).resolve().parents[5]


def _eval_mod():
    path = (
        Path(__file__).resolve().parents[2]
        / "route-02-section-aware-ui-rag"
        / "scripts"
        / "studio_route2_eval.py"
    )
    spec = importlib.util.spec_from_file_location("ev", path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def distance_to_scores(distances: list[float]) -> list[float]:
    out: list[float] = []
    for d in distances:
        try:
            x = float(d)
        except (TypeError, ValueError):
            continue
        out.append(max(0.0, min(1.0, 1.0 - x)))
    return out


def mean(xs: list[float]) -> Optional[float]:
    return statistics.mean(xs) if xs else None


def fmt(x: Optional[float]) -> str:
    if x is None:
        return "---"
    return f"{x:.4f}"


def fmt_cmp(a: Optional[float], b: Optional[float], *, higher_better: bool) -> str:
    if a is None or b is None:
        return "pending"
    eps = 0.02
    if abs(a - b) < eps:
        return "similar"
    if higher_better:
        return "better" if a > b else "worse"
    return "better" if a < b else "worse"


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        rows.append(json.loads(line))
    return rows


def route1_llama_stats(ev: Any, benchmark_json: Path) -> tuple[int, str, str, str, str]:
    with benchmark_json.open(encoding="utf-8") as f:
        data: list[dict[str, Any]] = json.load(f)
    recs = [r for r in data if str(r.get("model", "")).strip() == "llama3.2:1b"]
    mems, jacs, cits, lats = [], [], [], []
    for r in recs:
        ctx = str(r.get("retrieved_context", "") or "")
        resp = str(r.get("response", "") or "")
        dists = r.get("retrieval_distances") or []
        dlist: list[float] = []
        for x in dists:
            try:
                dlist.append(float(x))
            except (TypeError, ValueError):
                continue
        scores = distance_to_scores(dlist)
        mems.append(ev.kpi_memory_efficiency_proxy(scores) if scores else 0.0)
        jacs.append(ev.kpi_context_isolation(resp, ctx))
        cits.append(ev.kpi_citation_adherence(resp, ctx))
        try:
            lats.append(float(r.get("latency_seconds", 0.0)))
        except (TypeError, ValueError):
            lats.append(0.0)
    n = len(recs)
    return (
        n,
        fmt(mean(mems)),
        fmt(mean(jacs)),
        fmt(mean(cits)),
        fmt(mean(lats)),
    )


def route234_stats(path: Path) -> tuple[int, str, str, str, str]:
    rows = load_jsonl(path)
    mems, jacs, cits, lats = [], [], [], []
    for r in rows:
        mems.append(float(r.get("kpi_memory_efficiency_retrieval_mean", 0.0)))
        jacs.append(float(r.get("kpi_context_isolation_jaccard", 0.0)))
        cits.append(float(r.get("kpi_citation_adherence", 0.0)))
        lats.append(float(r.get("latency_seconds", 0.0)))
    n = len(rows)
    return (n, fmt(mean(mems)), fmt(mean(jacs)), fmt(mean(cits)), fmt(mean(lats)))


def route3_ft_stats(path: Path) -> tuple[int, str, str, str, str, str]:
    rows = load_jsonl(path)
    if not rows:
        return (0, "---", "---", "---", "---", "(pending Studio eval)")
    label = str(rows[0].get("studio_active_model", "studio"))
    if len(label) > 48:
        label = label[:45] + "..."
    mems = [
        float(r["kpi_memory_efficiency_retrieval_mean"])
        for r in rows
        if "kpi_memory_efficiency_retrieval_mean" in r
    ]
    jacs = [
        float(r["kpi_context_isolation_jaccard"]) for r in rows if "kpi_context_isolation_jaccard" in r
    ]
    cits = [float(r["kpi_citation_adherence"]) for r in rows if "kpi_citation_adherence" in r]
    lats = [float(r["latency_seconds"]) for r in rows if "latency_seconds" in r]
    n = len(rows)
    mj, mc, ml = mean(jacs), mean(cits), mean(lats)
    return (
        n,
        "---",
        fmt(mj),
        fmt(mc),
        fmt(ml),
        label.replace("_", r"\_").replace("%", r"\%"),
    )


def main() -> None:
    root = repo_root_from_script()
    ev = _eval_mod()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--benchmark-json",
        type=Path,
        default=root / "raw" / "benchmark_outputs" / "benchmark_b_results.json",
    )
    p.add_argument(
        "--route2-jsonl",
        type=Path,
        default=root
        / "extra-section-chunking"
        / "main"
        / "routes"
        / "route-02-section-aware-ui-rag"
        / "data"
        / "outputs"
        / "route2-studio-eval"
        / "llama3_2_1b"
        / "route2_studio_eval.jsonl",
    )
    p.add_argument(
        "--route3-jsonl",
        type=Path,
        default=root
        / "extra-section-chunking"
        / "main"
        / "routes"
        / "route-03-unsloth-finetuning-runpod"
        / "data"
        / "outputs"
        / "route3-studio-eval"
        / "llama_ft"
        / "route3_studio_eval.jsonl",
    )
    p.add_argument(
        "--route4-jsonl",
        type=Path,
        default=root
        / "extra-section-chunking"
        / "main"
        / "routes"
        / "route-04-llm-wiki"
        / "data"
        / "outputs"
        / "route4-studio-eval"
        / "llama3_2_1b"
        / "route4_studio_eval.jsonl",
    )
    p.add_argument(
        "--out-tex",
        type=Path,
        default=root / "extra-section-chunking" / "paper" / "route_llama_r1234_aggregate.tex",
    )
    args = p.parse_args()

    n1, m1, j1, c1, l1 = route1_llama_stats(ev, args.benchmark_json)
    n2, m2, j2, c2, l2 = route234_stats(args.route2_jsonl)
    n3, m3, j3, c3, l3, lab3 = route3_ft_stats(args.route3_jsonl)
    n4, m4, j4, c4, l4 = route234_stats(args.route4_jsonl)

    def parse_f(s: str) -> Optional[float]:
        if s == "---":
            return None
        try:
            return float(s)
        except ValueError:
            return None

    fj1, fj2, fj3, fj4 = parse_f(j1), parse_f(j2), parse_f(j3), parse_f(j4)
    fc1, fc2, fc3, fc4 = parse_f(c1), parse_f(c2), parse_f(c3), parse_f(c4)
    fl1, fl2, fl3, fl4 = parse_f(l1), parse_f(l2), parse_f(l3), parse_f(l4)

    verdict_j = verdict_c = verdict_l = "pending"
    if n4 > 0 and fj4 is not None and fj2 is not None:
        verdict_j = fmt_cmp(fj4, fj2, higher_better=True)
        verdict_c = (
            fmt_cmp(fc4, fc2, higher_better=True) if fc4 is not None and fc2 is not None else "pending"
        )
        verdict_l = (
            fmt_cmp(fl4, fl2, higher_better=False) if fl4 is not None and fl2 is not None else "pending"
        )

    if n4 == 0:
        read_para = (
            r"\paragraph{Route~4 vs.\ Route~2 (Llama, proxy read).} "
            r"The Route~4 row is \textbf{empty} until \texttt{studio\_route4\_wiki\_eval.py} (or batch) writes "
            r"\texttt{route4\_studio\_eval.jsonl} with the wiki corpus built under \texttt{route-04-llm-wiki/data/wiki}. "
            r"Re-run \texttt{aggregate\_llama\_r1234\_comparison\_tex.py} after that JSONL exists. "
            r"When populated, the paragraph below compares $J$, $\mathrm{CIT}$, and latency proxies to Route~2 "
            r"(structured Markdown external memory vs.\ raw section JSON bodies)."
        )
    else:
        read_para = "\n".join(
            [
                r"\paragraph{Route~4 vs.\ Route~2 (Llama, proxy read).}",
                r"Route~4 injects lexical top-$K$ \emph{wiki pages} (sections, subpart indices, concept hubs) rather than only raw \S{}25 section bodies. Under logged \textbf{proxy} means, context-isolation $J$ vs.\ Route~2 is \textbf{"
                + verdict_j
                + r"} on average; citation proxy vs.\ Route~2 is \textbf{"
                + verdict_c
                + r"}; mean latency vs.\ Route~2 is \textbf{"
                + verdict_l
                + r"}. These are automata over strings, not human rubrics.",
            ]
        )

    body = "\n".join(
        [
            r"% Auto-generated by aggregate_llama_r1234_comparison_tex.py — do not hand-edit.",
            rf"% R3 Studio label snapshot: {lab3}",
            "",
            r"\begin{table}[htbp]",
            r"\caption{Llama 3.2 1B on Benchmark~B: Route~1 (Open WebUI PDF chunks), Route~2 (Studio lexical top-5 section bodies), Route~3 (Studio fine-tuned; no retrieval; rubric+question anchor), Route~4 (Studio lexical top-5 \textbf{wiki} pages). Same \texttt{prompt\_id} set and decoding as Route~2 (\texttt{temperature}${=}0.2$, \texttt{top\_p}${=}0.9$). Route~3 Mem.\ eff.\ is ``---'' (no retrieval). Rebuild: \texttt{aggregate\_llama\_r1234\_comparison\_tex.py}.}",
            r"\label{tab:route-llama-r1234}",
            r"\centering",
            r"\footnotesize",
            r"\setlength{\tabcolsep}{1.8pt}",
            r"\resizebox{\columnwidth}{!}{%",
            r"\begin{tabular}{@{}p{0.34\columnwidth}lccccc@{}}",
            r"\toprule",
            r"Surface (Llama 3.2 1B) & $N$ & Mem.\ eff. & Ctx.\ isol. & Cit.\ adher. & Lat.\,(s) \\",
            r"\midrule",
            rf"R1: Open WebUI; PDF chunks & {n1} & {m1} & {j1} & {c1} & {l1} \\",
            rf"R2: Studio; section JSON bodies & {n2} & {m2} & {j2} & {c2} & {l2} \\",
            rf"R3: Studio FT; rubric+question anchor & {n3} & {m3} & {j3} & {c3} & {l3} \\",
            rf"R4: Studio; wiki Markdown pages & {n4} & {m4} & {j4} & {c4} & {l4} \\",
            r"\bottomrule",
            r"\end{tabular}%",
            r"}",
            r"\end{table}",
            "",
            read_para,
            "",
        ]
    )
    args.out_tex.write_text(body, encoding="utf-8")
    print(f"Wrote {args.out_tex} (route4 n={n4})")


if __name__ == "__main__":
    main()
