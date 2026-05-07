# Route 02 Evaluation

Use the common evaluation protocol in `../../../harness/evaluation-protocol.md`.

Route-specific expectations:

- section accuracy should improve over Route 1;
- auditability should improve because chunks map to regulatory sections;
- drift should decrease if retrieved section context is cleaner;
- latency may increase or stay similar depending on the UI/retriever.

## Route Result File

Suggested output:

```text
data/outputs/route-02-results.csv
```

## Automation (Unsloth Studio Chat API)

- `scripts/studio_route2_eval.py` — Benchmark B prompts from `raw/benchmark_outputs/benchmark_b_results.json`, section context via lexical retrieval, Studio chat completions; emits JSONL/CSV/Markdown under `data/outputs/route2-studio-eval/`.
- `scripts/compare_route1_route2_bench.py` — merges Route 1 `benchmark_b_results.json` with Route 2 JSONL into `extra-section-chunking/evaluation/retrieval_comparison.csv`. Use **`--route2-jsonl-dir`** when you ran one JSONL per Route 1 model (`gemma3:1b`, `qwen2.5:0.5b`, `llama3.2:1b`); pairing uses **R2-DD-010** heuristics (gemma/qwen/llama substrings in `studio_active_model`).
- `scripts/aggregate_route1_kpis.py` — writes `extra-section-chunking/paper/route1_kpis_aggregate.tex` (same proxy heuristics as Route~2, applied to `benchmark_b_results.json`).

KPI proxies (see `main/harness/metrics.md`): `kpi_memory_efficiency_retrieval_mean`, `kpi_context_isolation_jaccard`, `kpi_citation_adherence`. They complement, but do not replace, human **1-3** scoring from `vault/benchmark-b.md`.
