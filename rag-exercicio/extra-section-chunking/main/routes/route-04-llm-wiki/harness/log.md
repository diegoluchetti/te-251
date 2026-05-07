# Route 04 Log

Append-only log for LLM Wiki implementation.

## 2026-05-02

- Route harness structure created.
- Wiki generation has not started.

## 2026-05-07

- Added Route 4 scripts: wiki generation, graph/index builder, Studio eval (single + batch), KPI aggregators.
- Generated wiki corpus under `data/wiki/` (sections/subparts/concepts).
- Built graph/index outputs (`nodes.json`, `edges.json`, `section_index.csv`, `all_pages_index.csv`).
- Completed Studio Benchmark B run for Llama (`route4-studio-eval/llama3_2_1b/route4_studio_eval.jsonl`, N=10).
- Generated paper fragments `route4_kpis_aggregate.tex` and `route_llama_r1234_aggregate.tex`.
