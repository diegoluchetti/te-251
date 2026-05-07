# Route Brainstorm Summary

## Route 1 - Open WebUI Simple RAG

**Category:** baseline RAG.

**Key idea:** preserve the already executed Open WebUI Knowledge `TE-251` as the control condition.

**Strengths:**

- low setup;
- aligned with TE-251 assignment;
- already has benchmark outputs and report;
- easy to reproduce.

**Weaknesses:**

- default chunking may split regulatory sections;
- limited observability of retrieval internals;
- small models may ignore or distort retrieved context.

## Route 2 - Unsloth Studio Or Similar With Section Chunking

**Category:** section-aware RAG/UI workflow.

**Key idea:** use the same PDF, but ingest preprocessed regulatory sections rather than token chunks.

**Strengths:**

- better section grounding;
- better citation evaluation;
- stronger connection to Neural Computer KPIs;
- main likely contribution for the paper.

**Weaknesses:**

- Unsloth Studio may be more fine-tuning oriented than RAG oriented;
- section extraction can become the bottleneck;
- UI settings may be less transparent than a script.

## Route 3 - Unsloth Fine-Tuning On RunPod

**Category:** parametric memory / model adaptation.

**Key idea:** choose the best Route 1 model and fine-tune it with LoRA/QLoRA using Unsloth on rented GPU.

**Strengths:**

- tests SFT vs RAG directly;
- may reduce latency for common regulatory patterns;
- strong research comparison.

**Weaknesses:**

- needs GPU budget;
- risks catastrophic forgetting;
- can create confident hallucinations;
- Hugging Face checkpoint compatibility must be verified before spending RunPod time.

## Route 4 - LLM Wiki

**Category:** structured external memory.

**Key idea:** convert Part 25 into a Markdown wiki with pages, cross-links, concepts, indexes, and graph metadata.

**Strengths:**

- highest auditability;
- excellent for human+agent navigation;
- can feed Route 2 and Route 3;
- aligns with Karpathy-style LLM Wiki and project vault philosophy.

**Weaknesses:**

- more curation work;
- summaries can distort legal meaning if not marked as secondary;
- requires good prompts/search to become useful in generation.

## Recommended Strategy

Implement in this order:

1. Freeze Route 1 as baseline.
2. Build section extraction once.
3. Use section extraction for Route 2 and Route 4.
4. Generate fine-tuning dataset only after section validation passes.
5. Use AIRA/ARIS to improve paper writing after real route outputs exist.
