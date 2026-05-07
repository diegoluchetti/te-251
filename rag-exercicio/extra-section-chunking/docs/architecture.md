# Architecture - Section-Aware RAG Extra Track

## Purpose

This extra track evaluates whether regulatory section-aware chunking improves RAG reliability for small language models on 14 CFR Part 25.

The baseline is the current Open WebUI Knowledge `TE-251`, created by ingesting the whole PDF with Open WebUI defaults. The treatment is a Route 2 Unsloth Studio Data Recipe, `TE-251 Route 2 Section Chunks`, built from preprocessed section-level seed data.

## High-Level Flow

```text
raw/corpus/14_cfr_part_25_2026-04-30.pdf
        |
        v
PDF text extraction
        |
        v
Section segmentation by §25.x
        |
        v
Metadata enrichment
  - section_id
  - subpart
  - title
  - page range
  - cross references
  - modal keywords
        |
        v
Validation
        |
        +----------------------------+
        |                            |
        v                            v
sections/part25_sections.jsonl       unsloth-studio-import/*.jsonl,csv
                                     |
                                     v
                              Unsloth Studio Data Recipe
                              TE-251 Route 2 Section Chunks
```

## Baseline vs Treatment

| Variant | Ingestion strategy | Expected benefit | Main risk |
|---|---|---|---|
| Baseline `TE-251` | Whole PDF ingested by Open WebUI defaults | Simple, already working | Token chunks may cut regulatory sections |
| Treatment `TE-251 Route 2 Section Chunks` | One semantic unit per regulatory section in Unsloth Studio Data Recipes | Better section citation and evidence localization | Extraction errors or hidden UI settings can create evaluation limits |

## Neural Computer KPI Mapping

The KPI layer is derived from Zhuge et al., `Neural Computers`, arXiv:2604.06425. The paper proposes Neural Computers as learned runtimes that unify computation, memory, and I/O, and describes mature CNC behavior in terms of stable execution, explicit reprogramming, controlled updates, and durable capability reuse.

This extra track does not claim to build a Neural Computer. It translates those requirements into practical stress tests for RAG reliability:

### 1. Effective Memory Efficiency

Derived from the requirement for stable/unbounded effective memory in universal neural computation.

In this project, it measures whether a sub-1B model can combine retrieved evidence from multiple Part 25 sections without dropping facts or taking shortcuts.

Test pattern:

```text
Ask a question whose answer requires §25.A + §25.B, then check whether both are represented.
```

Measured fields:

- `expected_sections`
- `retrieved_or_cited_sections`
- `section_accuracy`
- `evidence_score_1_3`

### 2. Context Isolation / Drift Rate

Derived from the run/update contract: execution should use installed context without silently changing or overriding persistent behavior.

In this project, it measures whether the model follows retrieved Part 25 evidence rather than pretrained guesses.

Test pattern:

```text
Ask about a narrow regulatory requirement and mark drift if the model adds unsupported aviation-general knowledge.
```

Measured fields:

- `drift_detected`
- `evidence_score_1_3`
- `notes`

### 3. Prompting Efficiency and System Adherence

Derived from universal programmability: routines should be installable, invoked, composed, and retained.

In this project, it measures whether the model maintains a strict answer schema and citation rule across repeated benchmark questions.

Test pattern:

```text
Require every answer to include: section, evidence, answer, caveat.
```

Measured fields:

- `format_adherence`
- `section_accuracy`
- `notes`

## Data Boundaries

- Canonical source: `raw/corpus/14_cfr_part_25_2026-04-30.pdf`.
- eCFR website: allowed as human reference, not required for automated extraction.
- Stirling PDF: allowed as local diagnostic/OCR support.
- No classified, private, employer, or personal data should enter the extra track.

## Model Boundary

Use the same models as the main TE-251 delivery:

- `qwen2.5:0.5b`
- `gemma3:1b`
- `llama3.2:1b`

Do not introduce larger models in the direct comparison, because that would break comparability with the main exercise.
