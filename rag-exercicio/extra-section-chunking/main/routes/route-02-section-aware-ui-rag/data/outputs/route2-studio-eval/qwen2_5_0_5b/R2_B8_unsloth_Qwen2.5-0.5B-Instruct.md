# Route 2 Studio eval - B8 - unsloth/Qwen2.5-0.5B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B8
- studio_active_model: `unsloth/Qwen2.5-0.5B-Instruct`
- latency_seconds: 1.471
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1992 |
| context_isolation_jaccard | 0.0333 |
| citation_adherence | 0.0000 |

## Question

```text
How are equipment and instruments treated under Part 25 requirements?
```

## Rubric (Benchmark B)

```text
Must mention equipment, instruments, and applicable requirements.
```

## Retrieved sections

- **25.609** (score=0.2279) pages 116-116 — Protection of structure
- **25.1729** (score=0.2023) pages 275-275 — Instructions for Continued Airworthiness: EWIS
- **25.737** (score=0.1974) pages 134-134 — Skis
- **25.953** (score=0.1907) pages 187-187 — Fuel system independence
- **25.1733** (score=0.1778) pages 275-275 — Fire detector systems, general: EWIS

## Model response

```text
Equipment and instruments are treated as integral parts of the structure under Part 25 requirements.
```
