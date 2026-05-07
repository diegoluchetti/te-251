# Route 02 - Section-Aware UI/RAG

## Role

Primary implementation route for the next phase. It uses section-aware chunks from 14 CFR Part 25 and imports them into **Unsloth Studio** through Data Recipes. Open WebUI remains the Route 1 baseline and must not be used as the Route 2 UI.

## Harness

Route-specific harness files live in `harness/`:

- `architecture.md`
- `design-decisions.md`
- `runbook.md`
- `evaluation.md`
- `prompts.md`
- `tools.md`
- `log.md`

## Data Boundary

All section extraction outputs, imports, screenshots, and benchmark outputs for this route stay inside this route folder unless promoted to shared artifacts.

## Current Extraction Status

- Source PDF: `..\14 CFR Part 25 (up to date as of 4-30-2026).pdf`.
- Extraction command uses `--start-page 22` to skip front matter and TOC-like headings.
- Canonical output: `data/sections/part25_sections.jsonl`.
- Index output: `data/sections/part25_sections_index.csv`.
- Markdown reference output: `data/openwebui-import/` with one Markdown file per extracted section. This folder is retained only as a human-readable/export artifact.
- Unsloth Studio import output: `data/unsloth-studio-import/part25_section_seed.jsonl` and `data/unsloth-studio-import/part25_section_seed.csv`.
- Current validated result: 420 sections, 420 Markdown files, 31 short/heading-only records.

## Next Practical Step

1. Unsloth Studio: Data Recipe `TE-251 Route 2 Section Chunks` + seed `data/unsloth-studio-import/part25_section_seed.jsonl` (dataset build as needed).
2. **Automated eval:** run `scripts/studio_route2_eval_batch.py` (loads the three Studio identifiers via API, eval, merge CSV — see `harness/runbook.md` Phase 4). Use `--only-slugs llama3_2_1b` to run a subset without reloading Gemma/Qwen. **Or** manually load each model in Studio Chat and run `scripts/studio_route2_eval.py` plus `scripts/compare_route1_route2_bench.py`.
