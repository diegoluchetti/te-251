# Route 04 Runbook

## Phases

1. Read validated section records from Route 2 (`.../route-02-.../data/sections/part25_sections.jsonl`).
2. Generate wiki pages (`generate_wiki.py`).
3. Build graph and indexes (`build_wiki_index.py`).
4. Evaluate Benchmark B with Studio retrieval over wiki pages (`studio_route4_wiki_eval.py` or batch).
5. Aggregate LaTeX tables for paper (`aggregate_route4_kpis.py`, `aggregate_llama_r1234_comparison_tex.py`).

## Commands used in this snapshot

```powershell
python scripts/generate_wiki.py --limit 5 --skip-llm --resume
python scripts/generate_wiki.py --skip-llm --resume
python scripts/build_wiki_index.py
```

```bash
# executed from WSL because Studio endpoint was reachable there
export ROUTE4_WIKI_EVAL_MAX_CHARS=1200
python3 scripts/studio_route4_wiki_eval_batch.py --studio-url http://127.0.0.1:8888 --only-slugs llama3_2_1b --no-resume --top-k 2
```

```powershell
python scripts/aggregate_route4_kpis.py
python scripts/aggregate_llama_r1234_comparison_tex.py
```
