"""Build ``paper/route3_llama_route123_aggregate.tex``: Llama 3.2 1B only, Routes 1 vs 2 vs 3.

Route 1: ``raw/benchmark_outputs/benchmark_b_results.json`` (``llama3.2:1b``).
Route 2: ``.../route2-studio-eval/llama3_2_1b/route2_studio_eval.jsonl``.
Route 3: ``.../route3-studio-eval/llama_ft/route3_studio_eval.jsonl`` (optional).

Same decoding defaults as Route~2 Studio: ``temperature=0.2``, ``top_p=0.9``; same
Benchmark~B English question text per ``prompt_id``. Route~3 has **no** lexical
retrieval: memory-efficiency proxies from Eqs.~\\eqref{eq:mr1}/\\eqref{eq:mr2} are
**not** reported (``---``); isolation/citation use rubric+question as ``c_j``.

Re-run after ``studio_route3_benchmark_eval.py`` completes.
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
    n = len(recs)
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
    return (
        n,
        fmt(mean(mems)),
        fmt(mean(jacs)),
        fmt(mean(cits)),
        fmt(mean(lats)),
    )


def route2_llama_stats(path: Path) -> tuple[int, str, str, str, str]:
    rows = load_jsonl(path)
    mems, jacs, cits, lats = [], [], [], []
    for r in rows:
        mems.append(float(r.get("kpi_memory_efficiency_retrieval_mean", 0.0)))
        jacs.append(float(r.get("kpi_context_isolation_jaccard", 0.0)))
        cits.append(float(r.get("kpi_citation_adherence", 0.0)))
        lats.append(float(r.get("latency_seconds", 0.0)))
    n = len(rows)
    return (n, fmt(mean(mems)), fmt(mean(jacs)), fmt(mean(cits)), fmt(mean(lats)))


def route3_stats(path: Path) -> tuple[int, str, str, str, str, str]:
    rows = load_jsonl(path)
    if not rows:
        return (0, "---", "---", "---", "---", "(pending Studio eval)")
    label = str(rows[0].get("studio_active_model", "studio"))
    if len(label) > 48:
        label = label[:45] + "..."
    mems = [float(r["kpi_memory_efficiency_retrieval_mean"]) for r in rows if "kpi_memory_efficiency_retrieval_mean" in r]
    jacs = [float(r["kpi_context_isolation_jaccard"]) for r in rows if "kpi_context_isolation_jaccard" in r]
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
        "--out-tex",
        type=Path,
        default=root / "extra-section-chunking" / "paper" / "route3_llama_route123_aggregate.tex",
    )
    args = p.parse_args()

    n1, m1, j1, c1, l1 = route1_llama_stats(ev, args.benchmark_json)
    n2, m2, j2, c2, l2 = route2_llama_stats(args.route2_jsonl)
    n3, m3, j3, c3, l3, lab3 = route3_stats(args.route3_jsonl)

    def parse_f(s: str) -> Optional[float]:
        if s == "---":
            return None
        try:
            return float(s)
        except ValueError:
            return None

    fj1, fj2, fj3 = parse_f(j1), parse_f(j2), parse_f(j3)
    fc1, fc2, fc3 = parse_f(c1), parse_f(c2), parse_f(c3)
    fl1, fl2, fl3 = parse_f(l1), parse_f(l2), parse_f(l3)

    verdict_j = verdict_c = verdict_l = "pending"
    if fj3 is not None:
        verdict_j = fmt_cmp(fj3, fj2, higher_better=True)
        verdict_c = fmt_cmp(fc3, fc2, higher_better=True) if fc3 is not None and fc2 is not None else "pending"
        verdict_l = fmt_cmp(fl3, fl2, higher_better=False) if fl3 is not None and fl2 is not None else "pending"

    if n3 == 0:
        read_para = (
            r"\paragraph{Document-centric read (14 CFR Part~25 task).} "
            r"The Route~3 row is \textbf{empty} until \texttt{studio\_route3\_benchmark\_eval.py} writes "
            r"\texttt{route3\_studio\_eval.jsonl} (Unsloth Studio with the fine-tuned Llama checkpoint loaded; "
            r"same Benchmark~B file and decoding as Route~2). Re-run \texttt{aggregate\_route3\_llama\_r123\_comparison\_tex.py} "
            r"after that JSONL exists. Once populated, the paragraph below compares $J$, $\mathrm{CIT}$, and latency proxies to Route~2; "
            r"memory-efficiency remains ``---'' because Route~3 performs no lexical retrieval."
        )
    else:
        read_para = "\n".join(
            [
                r"\paragraph{Document-centric read (14 CFR Part~25 task).}",
                r"The exercise asks whether a sub-1B assistant stays useful and auditable when external memory is reshaped (PDF chunks vs.\ sections vs.\ parametric weights trained on section-aligned supervision). Routes~1--2 differ in \emph{what text is visible at inference}; Route~3 removes retrieval entirely, so the model must recall Part~25-style answers from weights alone. Under the logged \textbf{proxy} means above, context-isolation $J$ vs.\ Route~2 is \textbf{"
                + verdict_j
                + r"} on average; citation proxy vs.\ Route~2 is \textbf{"
                + verdict_c
                + r"}; mean latency vs.\ Route~2 is \textbf{"
                + verdict_l
                + r"} (lower latency is better for the same prompt batch). These automata are heuristics, not human rubric scores: a low $J$ on Route~3 can co-occur with correct regulatory reasoning if the answer paraphrases beyond rubric+question token overlap.",
            ]
        )

    body = "\n".join(
        [
            r"% Auto-generated by aggregate_route3_llama_r123_comparison_tex.py — do not hand-edit.",
            rf"% R3 Studio label snapshot: {lab3}",
            "",
            r"\begin{table}[htbp]",
            r"\caption{Llama 3.2 1B on Benchmark~B: Route~1 (Open WebUI PDF chunks), Route~2 (Studio lexical top-5 section bodies), and Route~3 (Studio, \textbf{fine-tuned} checkpoint loaded; \textbf{no} lexical retrieval). \textbf{Same} English \texttt{prompt\_id} set, \textbf{same} decoding knobs as Route~2 Studio (\texttt{temperature}${=}0.2$, \texttt{top\_p}${=}0.9$). \textbf{No retrieval-context analysis on Route~3:} $M^{\mathrm{R1}}_j$ and $M^{\mathrm{R2}}_j$ are undefined without logged distances/lexical scores; the table shows ``---'' in the Mem.\ eff.\ column for Route~3. Isolation $J_j$ and citation $\mathrm{CIT}_j$ still use Eq.~\eqref{eq:jaccard}--\eqref{eq:cit}, but for Route~3 only $c_j{=}$\,rubric+question (grading hints), \emph{not} CFR text injected at inference---so $J$ and $\mathrm{CIT}$ are \textbf{not} directly comparable to Routes~1--2 as ``grounding in retrieved Part~25'' scores; they measure lexical overlap and \S{}25-style hits \emph{relative to the stated task text}. Latency is end-to-end per harness (Ollama vs.\ Studio). Rebuild: \texttt{aggregate\_route3\_llama\_r123\_comparison\_tex.py} after \texttt{studio\_route3\_benchmark\_eval.py}.}",
            r"\label{tab:route3-llama-r123}",
            r"\centering",
            r"\footnotesize",
            r"\setlength{\tabcolsep}{2.0pt}",
            r"\resizebox{\columnwidth}{!}{%",
            r"\begin{tabular}{@{}p{0.36\columnwidth}lccccc@{}}",
            r"\toprule",
            r"Surface (Llama 3.2 1B) & $N$ & Mem.\ eff. & Ctx.\ isol. & Cit.\ adher. & Lat.\,(s) \\",
            r"\midrule",
            rf"R1: Open WebUI; $c_j$ from PDF chunks (Sec.~\ref{{sec:route1-retrieval-logging}}) & {n1} & {m1} & {j1} & {c1} & {l1} \\",
            rf"R2: Studio; $c_j$ from injected \S{{}}25 section bodies & {n2} & {m2} & {j2} & {c2} & {l2} \\",
            rf"R3: Studio FT; no retrieval; $c_j{{=}}$ rubric+question & {n3} & {m3} & {j3} & {c3} & {l3} \\",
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
    print(f"Wrote {args.out_tex} (route3 n={n3})")


if __name__ == "__main__":
    main()
