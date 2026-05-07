# Section-Aware RAG Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a practical section-aware RAG evaluation track for 14 CFR Part 25 and document it as an IEEE-style paper.

**Architecture:** Keep the existing Open WebUI Knowledge as the Route 1 baseline. Add a local preprocessing pipeline that extracts Part 25 into regulatory sections, enriches each section with metadata, validates extraction quality, packages the records for Unsloth Studio Data Recipes in Route 2, and compares retrieval/answer quality against the baseline using the same sub-1B models already configured.

**Tech Stack:** Python 3, PyMuPDF text extraction, CSV/JSONL, Unsloth Studio Data Recipes for Route 2, Open WebUI for Route 1 baseline, Ollama, Stirling PDF for local PDF diagnostics/OCR if needed, LaTeX IEEE template.

**Paper (Overleaf bundle):** `extra-section-chunking/paper/` keeps only sources needed to compile: `section_aware_rag_ieee.tex`, `references.bib`, and `route*_*.tex` fragments pulled in via LaTeX `\\input`. Regenerate those fragments with the aggregate scripts under each route after new eval runs.

---

## Scope

This extra track is intentionally practical. Route 2 uses Unsloth Studio Data Recipes as its required UI/workflow, but does not introduce fine-tuning, larger models, or scraping as a dependency. The canonical source remains the local 14 CFR Part 25 PDF.

The additional research angle is the use of Neural Computer-inspired KPIs to evaluate RAG reliability. These KPIs are derived from Zhuge et al., `Neural Computers`, arXiv:2604.06425, which frames mature neural runtimes in terms of stable execution, explicit reprogramming, controlled updates, and durable capability reuse.

| KPI | RAG interpretation | Measurement in this project |
|---|---|---|
| Effective Memory Efficiency | Stability when reasoning over multiple retrieved sections | Multi-section questions that combine scattered facts |
| Context Isolation / Drift Rate | Fidelity to retrieved context over pretrained priors | Contradiction/control questions where answer must follow provided context |
| Prompting Efficiency and System Adherence | Retention of output rules over repeated tasks | JSON/schema or citation-format adherence across long evaluation runs |

## File Structure

| Path | Responsibility |
|---|---|
| `extra-section-chunking/scripts/extract_sections.py` | Extract section-aware chunks from the local PDF into JSONL and CSV |
| `extra-section-chunking/scripts/validate_sections.py` | Validate extracted sections, metadata, references, and modal keywords |
| `extra-section-chunking/sections/part25_sections.jsonl` | One JSON object per regulatory section |
| `extra-section-chunking/sections/part25_sections_index.csv` | Human-readable section index |
| `extra-section-chunking/evaluation/section_questions.csv` | Evaluation questions mapped to expected sections and KPI categories |
| `extra-section-chunking/evaluation/retrieval_comparison.csv` | Baseline vs section-aware result table |
| `extra-section-chunking/docs/architecture.md` | Architecture description for implementation and paper |
| `extra-section-chunking/paper/section_aware_rag_ieee.tex` | IEEE-style paper draft in English |
| `extra-section-chunking/paper/references.bib` | BibTeX references |
| `extra-section-chunking/paper/route1_kpis_aggregate.tex` | Auto-generated KPI table (Route 1); rebuild via route-01 scripts |
| `extra-section-chunking/paper/route2_kpis_aggregate.tex` | Auto-generated KPI table (Route 2) |
| `extra-section-chunking/paper/route12_rag_poison_probe.tex` | Auto-generated fake-clause probe table |
| `extra-section-chunking/paper/route_llama_r1234_aggregate.tex` | Auto-generated Llama R1--R4 comparison |
| `extra-section-chunking/paper/route4_kpis_aggregate.tex` | Auto-generated KPI table (Route 4) |

## Task 1: Prepare Section Extraction Tests

**Files:**
- Create: `extra-section-chunking/tests/test_extract_sections.py`
- Modify later: `extra-section-chunking/scripts/extract_sections.py`

- [ ] **Step 1: Create tests for section heading detection**

Use representative text snippets instead of the full PDF first:

```python
from extra_section_chunking.scripts.extract_sections import find_section_headings


def test_find_section_headings_with_standard_section_symbol():
    text = "§ 25.571 Damage-tolerance and fatigue evaluation of structure\n(a) General..."
    headings = find_section_headings(text)
    assert headings[0]["section_id"] == "25.571"
    assert headings[0]["title"] == "Damage-tolerance and fatigue evaluation of structure"


def test_find_section_headings_with_reserved_section():
    text = "§ 25.2 Special retroactive requirements.\n[Reserved]"
    headings = find_section_headings(text)
    assert headings[0]["section_id"] == "25.2"
```

- [ ] **Step 2: Run the test and confirm it fails before implementation**

Run:

```powershell
python -m pytest extra-section-chunking/tests/test_extract_sections.py -v
```

Expected: import/function failure because `find_section_headings` is not implemented yet.

## Task 2: Implement PDF Text Extraction

**Files:**
- Modify: `extra-section-chunking/scripts/extract_sections.py`

- [ ] **Step 1: Add a PDF text extraction function**

Implement `extract_pdf_pages(pdf_path: Path) -> list[dict]` returning:

```python
[
    {"page_number": 1, "text": "..."},
    {"page_number": 2, "text": "..."}
]
```

Use PyMuPDF if available. If unavailable, fail with a clear message:

```text
Install PyMuPDF with: python -m pip install pymupdf
```

- [ ] **Step 2: Run extraction smoke test**

Run:

```powershell
python extra-section-chunking/scripts/extract_sections.py `
  --pdf raw/corpus/14_cfr_part_25_2026-04-30.pdf `
  --out-jsonl extra-section-chunking/sections/part25_sections.jsonl `
  --out-index extra-section-chunking/sections/part25_sections_index.csv
```

Expected: script either writes outputs or reports the missing dependency clearly.

## Task 3: Implement Section Segmentation

**Files:**
- Modify: `extra-section-chunking/scripts/extract_sections.py`
- Output: `extra-section-chunking/sections/part25_sections.jsonl`
- Output: `extra-section-chunking/sections/part25_sections_index.csv`

- [ ] **Step 1: Detect section headings**

Support these heading forms:

```text
§ 25.571 Damage-tolerance and fatigue evaluation of structure.
Sec. 25.571 Damage-tolerance and fatigue evaluation of structure.
25.571 Damage-tolerance and fatigue evaluation of structure.
```

- [ ] **Step 2: Build section records**

Each JSONL line must include:

```json
{
  "section_id": "25.571",
  "subpart": "D",
  "title": "Damage-tolerance and fatigue evaluation of structure",
  "text": "...",
  "cross_references": ["25.605", "25.613", "25.619"],
  "modal_keywords": ["must", "may"],
  "start_page": 142,
  "end_page": 149,
  "source_file": "14_cfr_part_25_2026-04-30.pdf"
}
```

- [ ] **Step 3: Preserve long sections**

Do not split long sections during the first pass. If a section is too large for Open WebUI ingestion, add a `subchunk_id` strategy only in a later task.

## Task 4: Validate Extraction Quality

**Files:**
- Modify: `extra-section-chunking/scripts/validate_sections.py`
- Output: console summary

- [ ] **Step 1: Add validation checks**

Checks:

- JSONL parses line by line.
- `section_id`, `title`, `text`, `start_page`, and `end_page` are present.
- No extracted section has empty text.
- `start_page <= end_page`.
- `cross_references` values match `25.xxx`.
- `modal_keywords` only includes allowed terms: `must`, `shall`, `may`, `unless`, `should`, `required`.

- [ ] **Step 2: Add quality thresholds**

Fail validation if:

- fewer than 100 sections are extracted;
- more than 5% of sections have text shorter than 40 characters, excluding reserved sections;
- no cross references are found in the entire corpus.

## Task 5: Prepare Evaluation Questions With Neural Computer KPIs

**Files:**
- Modify: `extra-section-chunking/evaluation/section_questions.csv`

- [ ] **Step 1: Define 15 questions**

Create 5 questions per KPI:

| KPI category | Question type |
|---|---|
| Effective Memory Efficiency | Combine two or three sections into one answer |
| Context Isolation / Drift Rate | Require answer grounded only in retrieved Part 25 text |
| Prompting Efficiency and System Adherence | Require strict citation format across repeated prompts |

CSV columns:

```csv
id,kpi_category,question,expected_sections,expected_modal_terms,expected_answer_notes
```

Example:

```csv
NC1,effective_memory_efficiency,"How do structural damage-tolerance requirements relate to material strength properties?",25.571|25.613,must,"Must mention damage tolerance and material design values without inventing unsupported requirements."
```

## Task 6: Create Section-Aware Knowledge In Open WebUI

**Files:**
- Input: `extra-section-chunking/sections/part25_sections.jsonl`
- Manual action: Open WebUI

- [ ] **Step 1: Convert JSONL to importable Markdown files if needed**

If Open WebUI does not ingest JSONL as desired, generate one Markdown file per section:

```text
extra-section-chunking/openwebui-import/25.571.md
```

Each file starts with:

```markdown
# §25.571 Damage-tolerance and fatigue evaluation of structure

Subpart: D
Cross references: 25.605, 25.613, 25.619
Modal keywords: must

...
```

- [ ] **Step 2: Create a new Unsloth Studio Data Recipe**

Name:

```text
TE-251 Route 2 Section Chunks
```

Do not overwrite the baseline Knowledge `TE-251`; it belongs only to Route 1.

## Task 7: Run Comparative Evaluation

**Files:**
- Modify: `extra-section-chunking/evaluation/retrieval_comparison.csv`
- Read: `extra-section-chunking/evaluation/section_questions.csv`

- [ ] **Step 1: Run each question against baseline Knowledge**

Baseline:

```text
TE-251
```

Models:

```text
qwen2.5:0.5b
gemma3:1b
llama3.2:1b
```

- [ ] **Step 2: Run each question against the section-aware Unsloth Studio route**

Treatment:

```text
TE-251 Route 2 Section Chunks
```

- [ ] **Step 3: Fill comparison CSV**

Columns:

```csv
id,kpi_category,model,knowledge,latency_seconds,expected_sections,retrieved_or_cited_sections,section_accuracy,evidence_score_1_3,drift_detected,format_adherence,notes
```

## Task 8: Update IEEE Paper

**Files:**
- Modify: `extra-section-chunking/paper/section_aware_rag_ieee.tex`
- Modify: `extra-section-chunking/paper/references.bib`

- [ ] **Step 1: Fill Method section after extraction works**

Include:

- PDF source.
- Section extraction approach.
- Metadata fields.
- Baseline vs treatment Knowledge.
- Neural Computer KPI definitions.

- [ ] **Step 2: Fill Results after evaluation**

Tables:

- Section extraction summary.
- Benchmark by model and Knowledge.
- KPI-level comparison.

## Task 9: Verification

**Files:**
- All extra-section-chunking outputs

- [ ] **Step 1: Run validation**

```powershell
python extra-section-chunking/scripts/validate_sections.py `
  --jsonl extra-section-chunking/sections/part25_sections.jsonl
```

Expected:

```text
Validation passed
```

- [ ] **Step 2: Verify paper compiles if LaTeX is installed**

```powershell
pdflatex -interaction=nonstopmode extra-section-chunking/paper/section_aware_rag_ieee.tex
```

If LaTeX is not installed, document that compilation was not run.

## Execution Options

1. **Practical implementation first:** implement extraction, validation, and CSV evaluation, then fill paper results.
2. **Paper scaffold first:** refine the IEEE paper and references, then implement code.

Recommended: option 1, because real extraction constraints should shape the method section.
