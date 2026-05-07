# Route 2 Studio eval - B9 - unsloth/Qwen2.5-0.5B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B9
- studio_active_model: `unsloth/Qwen2.5-0.5B-Instruct`
- latency_seconds: 1.200
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1607 |
| context_isolation_jaccard | 0.0067 |
| citation_adherence | 0.0000 |

## Question

```text
What Part 25 concerns relate to electrical systems or the powerplant?
```

## Rubric (Benchmark B)

```text
Must mention electrical systems or powerplant, and safety or redundancy when applicable.
```

## Retrieved sections

- **25.609** (score=0.2020) pages 116-116 — Protection of structure
- **25.1709** (score=0.1612) pages 272-273 — System safety: EWIS
- **25.1337** (score=0.1547) pages 234-235 — Powerplant instruments
- **25.1326** (score=0.1440) pages 232-232 — Pitot heat indication systems
- **25.657** (score=0.1417) pages 122-122 — Hinges

## Model response

```text
Electrical systems and equipment.
```
