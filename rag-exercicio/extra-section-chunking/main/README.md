# Main Harness - Multi-Route Regulatory Assistant Study

This directory organizes the practical implementation of the four routes that solve the same common problem:

> Build a local, reliable, explainable, and accessible aviation regulatory assistant for 14 CFR Part 25 using sub-1B language models.

## Structure

| Path | Purpose |
|---|---|
| `harness/` | Common architecture, design decisions, metrics, prompts, and evaluation protocol |
| `shared/` | Shared corpus references, schemas, prompts, paper inputs, and evaluation templates |
| `routes/route-01-openwebui-baseline/` | Route 1: baseline Open WebUI RAG over full PDF |
| `routes/route-02-section-aware-ui-rag/` | Route 2: section-aware chunks in Unsloth Studio Data Recipes |
| `routes/route-03-unsloth-finetuning-runpod/` | Route 3: Unsloth LoRA/QLoRA fine-tuning on RunPod |
| `routes/route-04-llm-wiki/` | Route 4: Markdown LLM Wiki and graph memory |

## Harness Rule

Each route has its own harness. Do not mix route-specific outputs, screenshots, logs, prompts, or decisions across routes. Shared schemas and common evaluation definitions live under `main/shared/` and `main/harness/`.

## Comparison Rule

All routes must be evaluated on the same task families:

1. single-section lookup;
2. multi-section reasoning;
3. modal language interpretation;
4. insufficient-evidence abstention;
5. fixed response schema adherence.

The final comparison measures route efficiency, not different tasks.
