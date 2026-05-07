# Route 2 Studio eval - B7 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B7
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 8.453
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2488 |
| context_isolation_jaccard | 0.1972 |
| citation_adherence | 1.0000 |

## Question

```text
What kinds of fire protection requirements appear in Part 25?
```

## Rubric (Benchmark B)

```text
Must mention fire protection and applicable materials/systems.
```

## Retrieved sections

- **25.609** (score=0.3145) pages 116-116 — Protection of structure
- **25.1713** (score=0.2481) pages 273-274 — Fire protection: EWIS
- **25.1733** (score=0.2454) pages 275-275 — Fire detector systems, general: EWIS
- **25.1201** (score=0.2265) pages 218-218 — Fire extinguishing system materials
- **25.843** (score=0.2097) pages 169-170 — Tests for pressurized cabins

## Model response

```text
Based on the provided excerpts, the following fire protection requirements appear in Part 25:

1. Protection of structure (§ 25.609)
2. Fire detector systems, general (§ 25.1733)
3. Fire extinguishing system materials (§ 25.1201)

These requirements are related to fire protection and are part of the overall structure and fire protection system.
```
