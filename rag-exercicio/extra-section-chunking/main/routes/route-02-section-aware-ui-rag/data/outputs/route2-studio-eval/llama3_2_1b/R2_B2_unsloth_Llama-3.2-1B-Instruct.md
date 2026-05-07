# Route 2 Studio eval - B2 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B2
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 6.778
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1725 |
| context_isolation_jaccard | 0.1900 |
| citation_adherence | 1.0000 |

## Question

```text
What does the proof-of-compliance rule generally require to demonstrate compliance?
```

## Rubric (Benchmark B)

```text
Must mention demonstrating compliance with applicable Part 25 requirements.
```

## Retrieved sections

- **25.1533** (score=0.1988) pages 263-263 — Additional operating limitations
- **25.609** (score=0.1952) pages 116-116 — Protection of structure
- **25.1729** (score=0.1732) pages 275-275 — Instructions for Continued Airworthiness: EWIS
- **25.1733** (score=0.1523) pages 275-275 — Fire detector systems, general: EWIS
- **25.537** (score=0.1432) pages 109-109 — Seawing loads

## Model response

```text
The proof-of-compliance rule generally requires that the maximum takeoff weights and landing weights be established as the weights at which compliance is shown with the applicable provisions of this part, including the takeoff climb provisions of § 25.121(a) through (c), for altitudes and ambient temperatures.
```
