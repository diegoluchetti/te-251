# Route 2 Studio eval - B8 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B8
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 20.552
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1992 |
| context_isolation_jaccard | 0.2617 |
| citation_adherence | 0.6667 |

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
According to the provided excerpts, equipment and instruments are treated under Part 25 requirements in the following ways:

1. **Equipment and instruments are considered integral parts of the system**: As stated in § 25.1733, "EWIS associated with any installed fire protection system, including those required by §§ 25.854 and 25.858, must be considered an integral part of the system in showing compliance with the applicable requirements for that system."
2. **Equipment and instruments must meet the requirements of the system**: Each equipment and instrument must meet the requirements of the system it is associated with, as stated in § 25.1733.
3. **Equipment and instruments are subject to the same requirements**: Equipment and instruments are subject to the same requirements as the system they are associated with, unless otherwise noted.

In summary, equipment and instruments are treated as integral parts of the system and must meet the requirements of the system to be considered compliant with Part 25 requirements.
```
