# Route 2 Studio eval - B9 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B9
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 14.187
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1607 |
| context_isolation_jaccard | 0.0717 |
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
The sections of Part 25 that relate to electrical systems or the powerplant are:

* 25.609 Protection of structure
* 25.1709 System safety: EWIS
* 25.1337 Powerplant instruments
* 25.657 Hinges
* 25.657 Control systems
* 25.609 Protection of structure (again, as it is mentioned in relation to the powerplant)

These sections cover various aspects of electrical systems and powerplant operation, including safety, instrumentation, and control systems.
```
