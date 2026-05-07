# Route 2 Studio eval - B1 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B1
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 4.357
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2865 |
| context_isolation_jaccard | 0.0158 |
| citation_adherence | 0.0000 |

## Question

```text
Under 14 CFR Part 25, which aircraft do these airworthiness requirements apply to?
```

## Rubric (Benchmark B)

```text
Must mention transport category airplanes and applicability of Part 25.
```

## Retrieved sections

- **25.1360** (score=0.3068) pages 271-271 — Precautions against injury
- **25.399** (score=0.3027) pages 89-89 — Dual control system
- **25.781** (score=0.2866) pages 140-141 — Cockpit control knob shape
- **25.497** (score=0.2772) pages 98-98 — Tail-wheel yawing
- **25.1415** (score=0.2591) pages 245-246 — must be near an exit available during an unplanned ditching

## Model response

```text
Based on the provided excerpts, the airworthiness requirements appear to apply to transport category airplanes.
```
