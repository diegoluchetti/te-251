# Route 2 Studio eval - B4 - unsloth/gemma-3-1b-it

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B4
- studio_active_model: `unsloth/gemma-3-1b-it`
- latency_seconds: 14.859
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2207 |
| context_isolation_jaccard | 0.2143 |
| citation_adherence | 0.0000 |

## Question

```text
What kinds of takeoff or landing performance requirements appear in Part 25?
```

## Rubric (Benchmark B)

```text
Must mention takeoff/landing performance and specified conditions.
```

## Retrieved sections

- **25.703** (score=0.2481) pages 128-128 — Takeoff warning system
- **25.489** (score=0.2224) pages 96-97 — Ground handling conditions
- **25.1533** (score=0.2135) pages 263-263 — Additional operating limitations
- **25.529** (score=0.2097) pages 105-105 — Hull and main float landing conditions
- **25.609** (score=0.2097) pages 116-116 — Protection of structure

## Model response

```text
The takeoff warning system requirements appear in § 25.703.
The ground handling conditions requirements appear in § 25.489.
Additional operating limitations require establishing maximum takeoff weights and maximum landing weights based on compliance with applicable provisions.
```
