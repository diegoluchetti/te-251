# Route 2 Studio eval - B7 - unsloth/Qwen2.5-0.5B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B7
- studio_active_model: `unsloth/Qwen2.5-0.5B-Instruct`
- latency_seconds: 5.197
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2488 |
| context_isolation_jaccard | 0.1667 |
| citation_adherence | 0.0000 |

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
Fire protection requirements appear in Parts 25.1201 through 25.1713, which are grouped into the following sections: Fire extinguishing system materials, Fire detector systems, Fire protection: EWIS, Fire protection: EWIS, Fire protection: EWIS, Fire protection: EWIS, Fire protection: EWIS, Fire protection: EWIS.
```
