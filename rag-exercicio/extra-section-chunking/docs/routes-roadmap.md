# Multi-Route Roadmap

## Purpose

This roadmap turns the extra idea into four practical implementation routes. Route 1 is the completed baseline; Routes 2-4 extend it into a comparative research track.

## Common Problem

All routes solve the same task:

```text
Build a local, reliable, explainable, and accessible aviation regulatory assistant for 14 CFR Part 25 using sub-1B language models.
```

The user scenario is constant: an airworthiness engineer asks whether a design decision is supported by Part 25 and expects a grounded answer with section citation, evidence, and caveat.

The experimental variable is the memory/access strategy:

- default vector Knowledge;
- section-aware chunks;
- fine-tuned parametric memory;
- Markdown wiki/graph memory.

This makes the final comparison an efficiency study, not four unrelated demos.

## Route Summary

| Route | Name | Main memory form | Main tool | Output |
|---|---|---|---|---|
| 1 | Open WebUI Baseline RAG | OpenWebUI vector Knowledge over full PDF | Open WebUI | Baseline scores |
| 2 | Section-Aware UI/RAG | External section chunks | Unsloth Studio Data Recipes | Improved retrieval comparison |
| 3 | Unsloth Fine-Tuning | Parametric memory via LoRA/QLoRA | Unsloth + RunPod | Fine-tuned checkpoint/adapters |
| 4 | LLM Wiki | Markdown graph memory | Filesystem + search | Human/agent knowledge base |

## Implementation Tree

Practical implementation lives under `extra-section-chunking/main/`.

```text
main/
  harness/      common architecture, design decisions, prompts, metrics
  shared/       common schemas, evaluation questions, paper inputs
  routes/       isolated harness and artifacts for each route
```

Each route has its own `harness/`, `data/`, and `logs/`. Route-specific decisions must be written inside that route, while cross-route decisions stay in `main/harness/`.

## Dependencies

```text
Route 1 baseline results
        |
        v
Section extraction and validation
        |
        +------------------+
        |                  |
        v                  v
Route 2 section RAG     Route 4 LLM Wiki
        |                  |
        +---------+--------+
                  |
                  v
       Route 3 fine-tuning dataset
```

Route 3 should not start before section extraction is validated. Otherwise, the fine-tuning dataset may encode extraction errors.

## Route 1 - Baseline Freeze

Keep current artifacts as baseline:

- Knowledge: `TE-251`;
- models: `qwen2.5:0.5b`, `gemma3:1b`, `llama3.2:1b`;
- results: `reports/TE251_2026-1_2E_diegolr_results.csv`;
- report: `reports/TE251_2026-1_2E_diegolr_relatorio.md`.

No new implementation is required, except documenting any rerun or environment drift.

## Route 2 - Section-Aware RAG/UI

Implementation focus:

1. Extract section chunks from the PDF.
2. Validate section IDs, titles, page ranges, modal keywords, and cross references.
3. Import section chunks into Unsloth Studio Data Recipes.
4. Compare against Route 1 using the Neural Computer KPI mapping.

Primary files:

- `data/sections/part25_sections.jsonl`;
- `data/sections/part25_sections_index.csv`;
- `data/unsloth-studio-import/part25_section_seed.jsonl`;
- `data/unsloth-studio-import/part25_section_seed.csv`;
- `evaluation/section_questions.csv`;
- `evaluation/retrieval_comparison.csv`.

## Route 3 - Fine-Tuning With Unsloth/RunPod

Implementation focus:

1. Choose candidate model from Route 1.
2. Confirm Hugging Face checkpoint compatibility with Unsloth.
3. Generate section-grounded SFT dataset.
4. Run a small RunPod dry run.
5. Train LoRA/QLoRA adapter.
6. Evaluate base vs fine-tuned vs RAG.

Primary future files:

- `fine-tuning/datasets/train.jsonl`;
- `fine-tuning/datasets/valid.jsonl`;
- `fine-tuning/datasets/test.jsonl`;
- `fine-tuning/runpod-cost-log.md`;
- `fine-tuning/unsloth_train.ipynb` or `fine-tuning/train_unsloth.py`;
- `evaluation/finetune_comparison.csv`.

## Route 4 - LLM Wiki

Implementation focus:

1. Generate one Markdown page per section.
2. Generate subpart and concept pages.
3. Parse cross-reference graph.
4. Build lexical search first; add embeddings later if needed.
5. Evaluate retrieval and human audit efficiency.

Primary future files:

- `wiki/sections/*.md`;
- `wiki/subparts/*.md`;
- `wiki/concepts/*.md`;
- `wiki/graph/nodes.json`;
- `wiki/graph/edges.json`;
- `wiki/indexes/section_index.csv`;
- `evaluation/wiki_retrieval_results.csv`.

## Common KPIs

All routes should report:

- answer score;
- section accuracy;
- evidence score;
- drift rate;
- format adherence;
- latency;
- cost or setup complexity;
- auditability.

## Common Evaluation Task Families

Each route should be tested on the same task families:

| Family | Measures |
|---|---|
| Single-section lookup | Basic section retrieval and citation |
| Multi-section reasoning | Effective Memory Efficiency |
| Modal language interpretation | Correct handling of `must`, `may`, `shall`, `unless` |
| Insufficient evidence | Abstention and hallucination resistance |
| Fixed response schema | Prompting Efficiency and System Adherence |

## Efficiency Definition

Efficiency means more than speed. For this project, route efficiency includes:

- latency;
- cost;
- section accuracy;
- evidence quality;
- drift rate;
- prompt/schema adherence;
- human audit time;
- update effort when the corpus changes.

## Paper Integration

The IEEE paper should treat:

- Route 1 as baseline;
- Route 2 as the main method contribution;
- Route 3 as a parametric-memory comparison;
- Route 4 as a knowledge-substrate and auditability comparison.

No result should be written as completed until the corresponding CSV and raw outputs exist.
