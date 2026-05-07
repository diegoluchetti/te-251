# Route 02 Architecture

## Strategy

Section-aware external memory. The PDF is transformed into regulatory sections before ingestion.

## Components

- PDF extraction and section segmentation.
- Section JSONL and section index.
- Markdown export as a human-readable audit artifact.
- Unsloth Studio Data Recipes as the mandatory Route 2 UI/workflow.
- Unsloth Studio seed package in JSONL/CSV format.
- Same sub-1B model set when possible.

## Data Flow

```text
14 CFR Part 25 PDF
        |
        v
section extraction
        |
        v
sections JSONL / Markdown import files
        |
        v
Unsloth Studio Data Recipe seed dataset
        |
        v
common evaluation questions
```

## Recipe serialization (Studio)

Persisted recipes split into **`recipe`** (NeMo-style config: seed source, model providers, `columns` pipeline), **`run`** (preview vs full, row count, output formats), and **`ui`** (graph layout: nodes, typed edges). This matches export/import and job APIs. Structured Route 2 seed rows expose regulatory columns in prompts; unstructured Studio templates expose `chunk_text` from client-side chunking instead.

## Output

Route 2 Unsloth Studio seed package, result CSV, raw answers, screenshots, and extraction validation logs.
