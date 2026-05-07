# Route 02 Runbook

## Phase 1 - Extraction

1. Extract text from the local Part 25 PDF.
2. Detect section headings.
3. Write section records to `data/sections/part25_sections.jsonl`.
4. Write index to `data/sections/part25_sections_index.csv`.

Current command:

```powershell
python extra-section-chunking\main\routes\route-02-section-aware-ui-rag\scripts\extract_sections.py `
  --pdf "..\14 CFR Part 25 (up to date as of 4-30-2026).pdf" `
  --start-page 22 `
  --out-jsonl extra-section-chunking\main\routes\route-02-section-aware-ui-rag\data\sections\part25_sections.jsonl `
  --out-index extra-section-chunking\main\routes\route-02-section-aware-ui-rag\data\sections\part25_sections_index.csv `
  --out-markdown-dir extra-section-chunking\main\routes\route-02-section-aware-ui-rag\data\openwebui-import
```

`--start-page 22` is required for this PDF because pages 1-21 include front matter and a table-of-contents-like listing that duplicates section headings.

## Phase 2 - Validation

1. Validate required fields.
2. Validate page ranges.
3. Validate cross-reference format.
4. Validate modal keyword detection.
5. Save validation output in `logs/`.

Current command:

```powershell
python extra-section-chunking\main\routes\route-02-section-aware-ui-rag\scripts\validate_sections.py `
  --jsonl extra-section-chunking\main\routes\route-02-section-aware-ui-rag\data\sections\part25_sections.jsonl `
  --min-sections 100 `
  --max-short-ratio 0.10
```

Current result: validation passed with 420 sections and 31 short/heading-only records.

Known data limitation (documented only, **R2-DD-008**): `section_id` is **not guaranteed unique** across rows (e.g. duplicate `25.1535` — mis-segmented Subpart A block vs real Subpart G section). Disambiguate with `subpart`, `page_range`, and/or `retrieval_label` when scoring or joining.

## Phase 3 - UI Import

1. Prepare Unsloth Studio seed files in `data/unsloth-studio-import/`. Optional starter recipes: `data/unsloth-studio-import/recipes/` (adjust absolute `seed_config` path in JSON for your WSL user; see `recipes/README.md`).
2. Open Unsloth Studio locally.
3. Create a Data Recipe named `TE-251 Route 2 Section Chunks`.
4. Add a local seed/data block using `data/unsloth-studio-import/part25_section_seed.jsonl`.
5. Connect the Seed block output to at least one downstream block (for example **Expression** columns that pass through `{{ section_id }}`, `{{ title }}`, `{{ text }}`, etc.). A Seed node alone triggers validation errors such as `This block has no connections`.
6. Preserve `section_id`, `title`, `page_range`, `cross_references`, `modal_keywords`, and `text`.
7. Validate the recipe, run preview, then run the full dataset build.
8. Capture screenshots in `data/screenshots/`.

Preparation command:

```powershell
python extra-section-chunking\main\routes\route-02-section-aware-ui-rag\scripts\prepare_unsloth_studio_import.py `
  --sections-jsonl extra-section-chunking\main\routes\route-02-section-aware-ui-rag\data\sections\part25_sections.jsonl `
  --output-dir extra-section-chunking\main\routes\route-02-section-aware-ui-rag\data\unsloth-studio-import
```

Route 2 tool commitment: use Unsloth Studio. Do not substitute Open WebUI for this route.

Current local Studio setup:

```powershell
wsl.exe bash -lc 'source ~/.unsloth/studio/unsloth_studio/bin/activate && unsloth studio stop 2>/dev/null; unsloth studio -H 0.0.0.0 -p 8888'
```

Use `unsloth studio stop` before starting again so the process reloads the venv (e.g. after `uv pip install data-designer`). Avoid `pkill` patterns that can match the new server process.

Open `http://localhost:8888` and sign in with the local admin account created by Studio. On first boot the bootstrap password is stored inside WSL at `~/.unsloth/studio/auth/.bootstrap_password`; if you already changed the password, that file may be gone and you must use your current password (see `studio_upload_dataset.sh` + `UNSLOTH_STUDIO_PASSWORD`). For **automation without password login**, create a Studio API key (`sk-unsloth-…`) in the UI and set `UNSLOTH_STUDIO_API_KEY` in `data/unsloth-studio-import/.env`; `studio_route2_eval.py` uses it as `Authorization: Bearer`.

If Studio or a recipe job fails with `No module named 'data_designer'`, install NeMo Data Designer into the **same** Studio venv, then restart Studio:

```bash
source ~/.unsloth/studio/unsloth_studio/bin/activate
uv pip install data-designer
```

If `pip` exists in the venv, `pip install data-designer` is equivalent. (PyPI name is `data-designer`; Python imports use `data_designer`.)

Route 2 import files are also copied inside WSL:

```text
~/te251-route2-unsloth-import/part25_section_seed.jsonl
~/te251-route2-unsloth-import/part25_section_seed.csv
```

### Optional: upload seed via API (automation)

If the Studio admin password is no longer the bootstrap file (common after first login), set it and run from WSL:

```bash
# If the file was saved with Windows line endings, fix once:
sed -i 's/\r$//' /mnt/c/Users/Administrator/Documents/te-251/rag-exercicio/extra-section-chunking/main/routes/route-02-section-aware-ui-rag/scripts/studio_upload_dataset.sh

export UNSLOTH_STUDIO_PASSWORD='your-studio-password'
bash /mnt/c/Users/Administrator/Documents/te-251/rag-exercicio/extra-section-chunking/main/routes/route-02-section-aware-ui-rag/scripts/studio_upload_dataset.sh
```

This calls `POST /api/auth/login` and `POST /api/datasets/upload`. It does **not** build the visual Data Recipe graph; that part remains in the Studio UI unless you serialize a full `recipe` JSON for `POST /api/data-recipe/jobs`.

Validate a recipe JSON from WSL (needs `UNSLOTH_STUDIO_PASSWORD` or bootstrap file; fix CRLF on the script if edited on Windows: `sed -i 's/\r$//' .../studio_validate_recipe.sh`):

```bash
bash /mnt/c/Users/Administrator/Documents/te-251/rag-exercicio/extra-section-chunking/main/routes/route-02-section-aware-ui-rag/scripts/studio_validate_recipe.sh \
  /mnt/c/Users/Administrator/Documents/te-251/rag-exercicio/extra-section-chunking/main/routes/route-02-section-aware-ui-rag/data/unsloth-studio-import/recipes/te251-route2-pass-through.recipe.json
```

Studio can export/import the full envelope: top-level **`recipe`** (logical pipeline: providers, `seed_config`, `columns` such as `llm-structured`), **`run`** (preview/rows/output formats), and **`ui`** (node positions and `edges` with `semantic` vs `canvas` handles). See **R2-DD-007** in `harness/design-decisions.md`. Unstructured templates use `{{ chunk_text }}`; Route 2 structured seed uses column names from `part25_section_seed.jsonl`.

## Phase 4 - Evaluation

### Benchmark B language (English, shared by Route 1 and Route 2)

Canonical prompts live in `src/benchmark/benchmark_b_prompts_en.json`. The consolidated log is `raw/benchmark_outputs/benchmark_b_results.json`.

1. **Migrate** (backs up Portuguese JSON to `raw/benchmark_outputs/archive/` and clears Route 1 fields for re-run):

```bash
python3 src/benchmark/migrate_benchmark_b_to_english.py
```

2. **Re-fill Route 1** via Open WebUI API (requires UI up, API key, Knowledge collection UUID):

```bash
export OPEN_WEBUI_API_KEY='...'
export OPEN_WEBUI_KNOWLEDGE_COLLECTION_ID='...'   # TE-251 collection id from Open WebUI
python3 src/benchmark/run_route1_benchmark_b_openwebui.py
# Optional: python3 src/benchmark/run_route1_benchmark_b_openwebui.py --dry-run
```

3. **Re-run Route 2** batch (Studio) after migration, e.g. `studio_route2_eval_batch.py` with `--no-resume` if you need a clean JSONL slate for English queries.

`src/benchmark/benchmark_b_questions.csv` mirrors the English text for spreadsheet editing.

### Automated Studio run (Benchmark B questions + KPI proxies)

Uses the same questions as Route 1 (`raw/benchmark_outputs/benchmark_b_results.json`), **lexical top-K retrieval** over `data/sections/part25_sections.jsonl`, then **`POST /api/inference/chat/completions`** on the Studio backend (model must already be loaded in the UI). Prompts are **English**; the Route~2 harness uses an English system prompt and context wrapper.

**Models (R2-DD-010):** compare **section chunking** vs Route 1 **token** chunking using the **same three** checkpoints as Benchmark B: **`gemma3:1b`**, **`qwen2.5:0.5b`**, **`llama3.2:1b`**. In Studio, load the matching GGUF for each (one active model at a time), run the script **three times** with a **different `--output-dir` per model** so files are not overwritten, for example:

| Route 1 id | Example `--output-dir` under `data/outputs/route2-studio-eval/` |
|---|---|
| `gemma3:1b` | `gemma3_1b/` |
| `qwen2.5:0.5b` | `qwen2_5_0_5b/` |
| `llama3.2:1b` | `llama3_2_1b/` |

**One-shot (recommended):** load the three Studio identifiers via API, eval, then merge CSV and regenerate the paper KPI fragment:

```bash
cd /mnt/c/Users/Administrator/Documents/te-251/rag-exercicio
python3 -u extra-section-chunking/main/routes/route-02-section-aware-ui-rag/scripts/studio_route2_eval_batch.py \
  --studio-url http://127.0.0.1:8888
```

Writes `data/outputs/route2-studio-eval/{gemma3_1b,qwen2_5_0_5b,llama3_2_1b}/route2_studio_eval.jsonl`, updates `extra-section-chunking/evaluation/retrieval_comparison.csv` (unless `--skip-compare`), and writes `extra-section-chunking/paper/route2_kpis_aggregate.tex` (unless `--skip-kpi-tex`). **Resume is on by default:** interrupted runs skip existing `prompt_id` rows; use `--no-resume` to wipe per-model outputs. Single-model: `studio_route2_eval.py --resume ...`.

**Only Llama (or any subset)** after Gemma+Qwen succeeded — avoid reloading the first models:

```bash
python3 -u extra-section-chunking/main/routes/route-02-section-aware-ui-rag/scripts/studio_route2_eval_batch.py \
  --studio-url http://127.0.0.1:8888 \
  --only-slugs llama3_2_1b
```

Comma-separated list is allowed (e.g. `qwen2_5_0_5b,llama3_2_1b`). Slugs must match the directory names above.

**Manual** (fix CRLF on scripts edited on Windows if needed): load one model in the UI at a time, then:

```bash
cd /mnt/c/Users/Administrator/Documents/te-251/rag-exercicio
python3 extra-section-chunking/main/routes/route-02-section-aware-ui-rag/scripts/studio_route2_eval.py \
  --studio-url http://127.0.0.1:8888 \
  --output-dir extra-section-chunking/main/routes/route-02-section-aware-ui-rag/data/outputs/route2-studio-eval/gemma3_1b
# Repeat for Qwen and Llama with their output dirs.
```

Each run writes `route2_studio_eval.jsonl`, `route2_studio_eval_summary.csv`, and per-prompt `R2_B*.md` under that directory.

Merge **all three** Route 2 runs with Route 1 (pairing by `prompt_id` + model family):

```bash
python3 extra-section-chunking/main/routes/route-02-section-aware-ui-rag/scripts/compare_route1_route2_bench.py \
  --route2-jsonl-dir extra-section-chunking/main/routes/route-02-section-aware-ui-rag/data/outputs/route2-studio-eval
```

Writes `extra-section-chunking/evaluation/retrieval_comparison.csv`. Optional `--route2-model-substring` still filters Route 2 rows before pairing when needed.

### Manual / rubric

1. Run common questions (if not using the script).
2. Save raw answers in `data/outputs/`.
3. Fill route result CSV and human scores (Benchmark B scale 1-3) as needed.
4. Compare against Route 1 baseline using `retrieval_comparison.csv` and `reports/results.csv`.
