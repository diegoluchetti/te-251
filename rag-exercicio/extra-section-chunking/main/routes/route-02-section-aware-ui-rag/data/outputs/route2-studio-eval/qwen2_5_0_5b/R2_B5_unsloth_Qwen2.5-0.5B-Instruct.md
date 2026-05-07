# Route 2 Studio eval - B5 - unsloth/Qwen2.5-0.5B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B5
- studio_active_model: `unsloth/Qwen2.5-0.5B-Instruct`
- latency_seconds: 4.570
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2085 |
| context_isolation_jaccard | 0.0416 |
| citation_adherence | 0.0000 |

## Question

```text
How does Part 25 address structural loads for transport category airplane design?
```

## Rubric (Benchmark B)

```text
Must mention loads, structural design criteria, and limit/ultimate when evidenced.
```

## Retrieved sections

- **25.1435** (score=0.2287) pages 250-251 — Hydraulic systems
- **25.657** (score=0.2083) pages 122-122 — Hinges
- **25.303** (score=0.2052) pages 68-68 — Factor of safety
- **25.511** (score=0.2004) pages 101-101 — Ground load: unsymmetrical loads on multiple-wheel units
- **25.361** (score=0.1999) pages 83-84 — Engine and auxiliary power unit torque

## Model response

```text
Part 25 of the Federal Aviation Regulations (FAR) addresses structural loads for transport category airplane design. It requires that structural loads be considered in the design of hydraulic systems, hinges, and other structural components.
```
