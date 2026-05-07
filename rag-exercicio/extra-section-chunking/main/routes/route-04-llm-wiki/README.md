# Route 04 - LLM Wiki

## Role

Structured external-memory route. It converts 14 CFR Part 25 into a Markdown wiki for human and agent navigation.

## Harness

Route-specific harness files live in `harness/`.

## Scripts

- `scripts/generate_wiki.py`: generate section/subpart/concept markdown pages from Route 2 JSONL.
- `scripts/build_wiki_index.py`: emit graph (`nodes.json`, `edges.json`) and CSV indexes.
- `scripts/studio_route4_wiki_eval.py`: single-model Benchmark B eval over wiki lexical retrieval.
- `scripts/studio_route4_wiki_eval_batch.py`: load models in Studio and run eval per slug.
- `scripts/aggregate_route4_kpis.py`: write `paper/route4_kpis_aggregate.tex`.
- `scripts/aggregate_llama_r1234_comparison_tex.py`: write `paper/route_llama_r1234_aggregate.tex`.

## Data Boundary

All wiki pages, graph files, indexes, and wiki evaluation outputs stay inside this route folder.
