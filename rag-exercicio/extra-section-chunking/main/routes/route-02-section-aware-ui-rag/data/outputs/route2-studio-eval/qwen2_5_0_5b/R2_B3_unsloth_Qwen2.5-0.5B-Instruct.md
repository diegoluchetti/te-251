# Route 2 Studio eval - B3 - unsloth/Qwen2.5-0.5B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B3
- studio_active_model: `unsloth/Qwen2.5-0.5B-Instruct`
- latency_seconds: 5.239
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2060 |
| context_isolation_jaccard | 0.0758 |
| citation_adherence | 0.0000 |

## Question

```text
How does Part 25 address weight limits and center of gravity?
```

## Rubric (Benchmark B)

```text
Must mention weight limits, center-of-gravity limits, and approved envelope/conditions.
```

## Retrieved sections

- **25.1519** (score=0.2582) pages 261-261 — Weight, center of gravity, and weight distribution
- **25.27** (score=0.2254) pages 27-27 — Center of gravity limits
- **25.609** (score=0.1952) pages 116-116 — Protection of structure
- **25.25** (score=0.1782) pages 26-27 — Weight limits
- **25.1729** (score=0.1732) pages 275-275 — Instructions for Continued Airworthiness: EWIS

## Model response

```text
Part 25 of the Federal Aviation Regulations (FAR) is primarily concerned with the weight and center of gravity (COG) limitations of aircraft, which are essential for ensuring safe flight operations. The text states that the airplane weight, center of gravity, and weight distribution limitations must be established as operating limitations.
```
