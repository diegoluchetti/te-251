# Route 02 Log

Append-only log for section-aware UI/RAG implementation.

## 2026-05-02

- Route harness structure created.
- Practical implementation started from the route brainstorm.
- Added TDD coverage for section heading detection, cross-reference extraction, modal keyword extraction, front-matter filtering, Markdown filename collision handling, and validation rules.
- Implemented `scripts/extract_sections.py` with PDF extraction through PyMuPDF, section JSONL output, CSV index output, and Markdown export for UI ingestion.
- Implemented `scripts/validate_sections.py` with required-field checks, page range checks, cross-reference checks, modal keyword checks, and collection-level quality checks.
- Root cause found during first validation: the PDF front matter/table of contents looked like real section headings and produced 828 candidate sections with 265 short records.
- Final extraction uses `--start-page 22` to begin at the Part 25 regulatory body and avoid front-matter/TOC false positives.
- Final output: 420 JSONL section records, 420 Markdown import files, and `data/sections/part25_sections_index.csv`.
- Validation passed with 31 short/heading-only sections (7.4%), below the explicit 10% threshold. These are kept as auditable extraction limitations from the source PDF.
- User correction: Route 2 must use Unsloth Studio, not "Unsloth Studio or similar" and not Open WebUI fallback.
- Added `scripts/prepare_unsloth_studio_import.py` to create Unsloth Studio Data Recipes seed files.
- Generated `data/unsloth-studio-import/part25_section_seed.jsonl` and `data/unsloth-studio-import/part25_section_seed.csv` with 420 rows.
- Installed Unsloth Studio through WSL2 `Ubuntu-24.04` after the Windows installer hit network timeouts on large packages.
- Installed WSL system dependencies `cmake`, `build-essential`, and `libcurl4-openssl-dev`.
- Completed Studio startup at `http://localhost:8888`; health endpoint returned `healthy` for Unsloth UI Backend `2026.4.8`.
- Studio detected CUDA hardware: NVIDIA RTX A1000 6GB Laptop GPU.
- Copied Route 2 seed files to `~/te251-route2-unsloth-import/` inside WSL for easier import.
- Next step: sign in to Unsloth Studio, create Data Recipe `TE-251 Route 2 Section Chunks`, import `part25_section_seed.jsonl`, validate/preview/run the recipe, then evaluate with the shared questions.
