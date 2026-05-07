# Route 2 Studio eval - B10 - unsloth/Qwen2.5-0.5B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B10
- studio_active_model: `unsloth/Qwen2.5-0.5B-Instruct`
- latency_seconds: 4.928
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1558 |
| context_isolation_jaccard | 0.0233 |
| citation_adherence | 0.0000 |

## Question

```text
At a high level, compare how a Part 25 structural section and a systems section address design safety.
```

## Rubric (Benchmark B)

```text
Must mention two areas/sections and the relationship between structural and systems requirements.
```

## Retrieved sections

- **25.609** (score=0.1734) pages 116-116 — Protection of structure
- **25.581** (score=0.1607) pages 114-115 — Lightning protection
- **25.1729** (score=0.1539) pages 275-275 — Instructions for Continued Airworthiness: EWIS
- **25.4** (score=0.1459) pages 23-23 — Definitions
- **25.1101** (score=0.1451) pages 206-207 — Carburetor air preheater design

## Model response

```text
A Part 25 structural section evaluates the structural safety of an airplane, while a systems section evaluates the safety of the airplane's systems. The structural section focuses on the aircraft's structural integrity, while the systems section focuses on the aircraft's overall safety, including the aircraft's systems.
```
