# Common Architecture

## Common Problem

All routes implement the same aviation regulatory assistant:

```text
User question about 14 CFR Part 25
        |
        v
Knowledge strategy for the route
        |
        v
Sub-1B model response
        |
        v
Scoring: section accuracy, evidence, drift, adherence, latency, auditability
```

## Route Variable

The variable under study is the memory/access strategy:

| Route | Memory/access strategy |
|---|---|
| Route 1 | Default Open WebUI vector Knowledge over whole PDF |
| Route 2 | Section-aware chunks in UI/RAG workflow |
| Route 3 | Fine-tuned parametric memory with Unsloth |
| Route 4 | Markdown LLM Wiki with graph/index memory |

## Shared Invariants

- Corpus: 14 CFR Part 25 local PDF.
- Problem: regulatory question answering with citation and evidence.
- Model class: sub-1B models whenever direct comparison is required.
- Evaluation: same task families and KPI definitions.
- Transparency: no route may claim improvement without raw outputs and CSV evidence.
