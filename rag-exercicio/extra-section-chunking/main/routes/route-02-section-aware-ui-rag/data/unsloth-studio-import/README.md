# Unsloth Studio Import - Route 02

This folder contains the section-aware seed data for **Unsloth Studio Data Recipes**.

## Secrets (local only)

Optional ``.env`` in **this folder** (shell ``KEY=value`` lines). ``studio_route2_eval.py`` reads it before calling the Studio API: use ``UNSLOTH_STUDIO_PASSWORD`` (login as ``unsloth``), a JWT in ``UNSLOTH_STUDIO_TOKEN``, or a Studio API key ``sk-unsloth-...`` in ``UNSLOTH_STUDIO_API_KEY`` (Bearer, no password login). Bash helpers ``studio_upload_dataset.sh`` / ``studio_validate_recipe.sh`` still expect ``UNSLOTH_STUDIO_PASSWORD`` unless you export a token yourself. Optional: ``HF_TOKEN`` for Hugging Face in the same file (loaded into the Python process). **Do not commit** ``.env``.

## Files

- `part25_section_seed.jsonl`: preferred local seed file for Unsloth Studio.
- `part25_section_seed.csv`: CSV alternative if the JSONL upload path is less convenient.

## Import Procedure

1. Open Unsloth Studio locally.
2. Go to `Data Recipes`.
3. Create a recipe named `TE-251 Route 2 Section Chunks`.
4. Add a local seed/data block using `part25_section_seed.jsonl`.
5. Preserve these fields in the recipe output: `section_id`, `title`, `page_range`, `cross_references`, `modal_keywords`, and `text`.
6. Use `retrieval_label` and `text` as the main retrieval/context fields for the aviation regulatory assistant task.
7. Validate the recipe, run a preview, then run the full dataset build.
8. Use the same model set from Route 1 for evaluation so the comparison measures the memory/chunking route, not a model change.

## Current Package

- Rows: 420
- Route: `route-02-section-aware-ui-rag`
- Tool commitment: Unsloth Studio is mandatory for Route 2.
