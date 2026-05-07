# Route 2 Studio eval - B7 - unsloth/gemma-3-1b-it

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B7
- studio_active_model: `unsloth/gemma-3-1b-it`
- latency_seconds: 20.523
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2488 |
| context_isolation_jaccard | 0.1967 |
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
According to Part 25, fire protection requirements include:

*   **Protection of structure:** § 25.609
*   **Fire protection: EWIS:** § 25.1713
*   **Fire detector systems, general:** § 25.1733
```
