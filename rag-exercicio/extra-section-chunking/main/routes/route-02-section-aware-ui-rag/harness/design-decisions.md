# Route 02 Design Decisions

## R2-DD-001 - Section Is The Primary Chunk

- Decision: use regulatory section boundaries as the primary chunking unit.
- Reason: Part 25 is naturally organized by section and legal meaning can break when a section is split.
- Status: accepted.

## R2-DD-002 - Keep Baseline Separate

- Decision: create a separate UI/RAG Knowledge for Route 2.
- Reason: Route 2 must not overwrite `TE-251` baseline artifacts.
- Status: accepted.

## R2-DD-003 - JSONL First, Markdown Export If Needed

- Decision: store canonical extracted sections as JSONL and export Markdown for UI tools when required.
- Reason: JSONL is better for validation and evaluation, while many UIs ingest Markdown more reliably.
- Status: accepted.

## R2-DD-004 - Skip PDF Front Matter Before Extraction

- Decision: begin extraction at PDF page 22 for the local 14 CFR Part 25 file.
- Reason: pages 1-21 contain SFAR/front matter and a table-of-contents-like section listing that produces false section chunks.
- Trade-off: the route focuses on the Part 25 regulatory body; SFAR text before the main part is not part of this first section-aware corpus.
- Status: accepted after validation failure/root-cause analysis.

## R2-DD-005 - Keep Heading-Only Sections Auditable

- Decision: keep short/heading-only section records if they remain under the validation threshold.
- Reason: some valid CFR headings in the source PDF have no extractable body text between adjacent headings; deleting them would hide an extraction limitation.
- Current threshold: maximum 10% short/heading-only records.
- Status: accepted.

## R2-DD-006 - Unsloth Studio Is Mandatory For Route 2

- Decision: Route 2 uses Unsloth Studio Data Recipes as the required UI/workflow.
- Reason: Route 1 already covers Open WebUI; Route 2 must isolate the effect of section-aware memory in a distinct tool route.
- Implementation: prepare `data/unsloth-studio-import/part25_section_seed.jsonl` and `part25_section_seed.csv` from the canonical section JSONL.
- Constraint: if Unsloth Studio hides internal retrieval/dataset behavior, document the limitation instead of switching back to Open WebUI.
- Status: accepted after user correction.

## R2-DD-007 - Data Recipe Serialized Envelope (Recipe + Run + UI)

- Observation: exported or API-facing Studio recipes follow a stable envelope, not only the graph canvas.
- Structure:
  - **`recipe`**: `model_providers`, `mcp_providers`, `model_configs`, `seed_config` (source type, paths, chunking or file binding, sampling/selection), `tool_configs`, **`columns`** (pipeline columns such as `llm-structured` with `prompt`, `model_alias`, JSON `output_format`), `processors`.
  - **`run`**: execution knobs such as `rows`, `preview`, `output_formats` (e.g. `jsonl`).
  - **`ui`**: editor state — `nodes` (ids, positions, `node_type` including `markdown_note`), `edges` (`from`/`to`, `type` such as `semantic` vs `canvas`, handle ids like `semantic-out` / `data-in`), plus seed preview metadata and unstructured chunk fields when applicable.
- Pattern in the shared **unstructured** example: seed documents are chunked client-side into rows exposing **`{{ chunk_text }}`**; one **`llm-structured`** column asks the model for `question` / `answer` / `evidence_quote` grounded in that chunk; model wiring chains **provider → model_config alias → column**.
- Route 2 mapping: canonical work uses **pre-sectioned structured JSONL** (`section_id`, `title`, `text`, …), so prompts should reference those column names, and **`seed_config.source`** should match Studio’s **structured / local file** mode for that file — not the unstructured `chunk_size` / `chunk_overlap` path unless we deliberately reproduce chunk-RAG inside Studio for comparison.
- Benefit: recipes can be versioned, diffed, imported, and aligned with `POST /api/data-recipe/jobs`-style automation once the exact schema for structured seeds is frozen for our Studio version.
- Status: accepted as working mental model; validate `seed_config` enums and optional fields against the Studio build in use before treating any hand-edited JSON as authoritative.

## R2-DD-008 - Duplicate `section_id` In Extracted Corpus (Documented, No Fix)

- Observation: `part25_sections.jsonl` / `part25_section_seed.jsonl` can contain **more than one row with the same `section_id`** when the PDF mixes body references with structural headings. Example observed: **`25.1535`** appears twice — (1) Subpart **A** with a fragment title starting *“for an airplane manufactured…”* and body that continues **§25.4 Definitions** content (mis-segmented heading); (2) Subpart **G** with title **“ETOPS approval”**, the actual **§ 25.1535** regulation block.
- Impact: **`section_id` alone is not a unique key** for this extraction; RAG keys, joins, or benchmarks that assume one row per `section_id` may attach evidence to the wrong chunk unless disambiguated (e.g. **`subpart`**, **`page_range`**, **`retrieval_label`**, or full row hash).
- Decision: **document only** for TE-251 Route 2 deliverables; do not change `extract_sections.py` in this task unless a later iteration prioritises deduplication or stricter heading heuristics.
- Status: accepted as known limitation.

## R2-DD-009 - Automated Studio Evaluation Harness

- Decision: add Python scripts (stdlib HTTP) that reuse **Benchmark B** questions from `raw/benchmark_outputs/benchmark_b_results.json`, build **section-aware context** by **lexical retrieval** over `data/sections/part25_sections.jsonl`, call **`POST /api/inference/chat/completions`** on Unsloth Studio, and emit JSONL/CSV/Markdown plus a **merge CSV** against Route 1 (`compare_route1_route2_bench.py` → `extra-section-chunking/evaluation/retrieval_comparison.csv`).
- Reason: Studio Data Recipes do not expose the same vector-RAG path as Open WebUI; automation must still hold **models and questions** constant vs Route 1 while isolating the **memory layout** (sections injected explicitly).
- KPI mapping: script records proxies aligned with `main/harness/metrics.md` (memory efficiency from retrieval scores, context isolation via token Jaccard response↔context, citation adherence via §25.x overlap). Human 1-3 rubric remains manual or offline.
- Constraint: one **actively loaded** Studio model per run; repeat runs after swapping models to mirror the three Route 1 checkpoints, filtering merge with `--route2-model-substring`.
- Status: accepted.

## R2-DD-010 - Same Three Route 1 Models For Section vs Token Chunking Comparison

- Decision: Route 2 evaluation **must** use the **same three sub-1B models** as Route 1 Benchmark B, so the experiment isolates **chunking/memory layout** (section-aware via Studio + injected section context) vs **Open WebUI default token chunks**, not a change in model family.
- Canonical Route 1 identifiers (Ollama / `benchmark_b_results.json`): **`gemma3:1b`**, **`qwen2.5:0.5b`**, **`llama3.2:1b`**.
- Benchmark B **prompt language:** English prompts and rubrics in `src/benchmark/benchmark_b_prompts_en.json` / `benchmark_b_results.json` (migration script clears Route~1 fields for Open WebUI re-run); Route~2 harness uses English system and context labels.
- Operational mapping: load the **corresponding GGUF/checkpoint in Unsloth Studio Chat** for each run (one active model at a time), run `studio_route2_eval.py` into a **distinct output subdirectory per model**, then merge with `compare_route1_route2_bench.py --route2-jsonl-dir ...` so each Route 1 row pairs with the Route 2 row whose `studio_active_model` matches the same family (gemma / qwen / llama substring heuristic).
- Status: accepted.

## R2-DD-011 - Batch Studio Eval Via Inference Load API

- Decision: provide `studio_route2_eval_batch.py` that calls `POST /api/inference/unload` (best-effort) and `POST /api/inference/load` with Studio list identifiers **`unsloth/gemma-3-1b-it`**, **`unsloth/Qwen2.5-0.5B-Instruct`**, **`unsloth/Llama-3.2-1B-Instruct`**, waits for `active_model`, runs `run_eval` per slug directory, then invokes `compare_route1_route2_bench.py` (unless `--skip-compare`).
- Reason: removes manual UI model swapping for the three-way TE-251 comparison while keeping the same prompts and retrieval path as single-model `studio_route2_eval.py`.
- Helpers live in `studio_route2_eval.py`: `studio_inference_load`, `studio_inference_unload`, `wait_until_model_active`.
- **`--only-slugs`** (comma-separated, e.g. `llama3_2_1b`): run a subset of the three default loops so a failed late model does not force reloading Gemma/Qwen; resume semantics unchanged per directory.
- Status: accepted.

## R2-DD-012 - Resume Eval And Paper KPI Table Generation

- Decision: `studio_route2_eval.py` supports **`--resume`**: skip `prompt_id` rows already present in `route2_studio_eval.jsonl`, merge, rewrite JSONL+CSV. Batch enables resume by default (`--no-resume` for clean slate). After batch, `aggregate_route2_kpis.py` writes `extra-section-chunking/paper/route2_kpis_aggregate.tex` for `\\input` in the IEEE draft.
- Reason: long Studio runs can be interrupted; partial outputs must remain usable without duplicating prompts or hand-editing LaTeX.
- Status: accepted.
