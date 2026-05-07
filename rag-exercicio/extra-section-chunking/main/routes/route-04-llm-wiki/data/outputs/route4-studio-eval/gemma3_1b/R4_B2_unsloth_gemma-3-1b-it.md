# Route 4 Studio eval - B2 - unsloth/gemma-3-1b-it

## Metadata

- route: route-04-llm-wiki
- prompt_id: B2
- studio_active_model: `unsloth/gemma-3-1b-it`
- latency_seconds: 44.864
- retrieval: lexical top-5 over wiki Markdown corpus

## KPI proxies

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1209 |
| context_isolation_jaccard | 0.0369 |
| citation_adherence | 1.0000 |

## Question

```text
What does the proof-of-compliance rule generally require to demonstrate compliance?
```

## Rubric

```text
Must mention demonstrating compliance with applicable Part 25 requirements.
```

## Retrieved wiki pages

- **sections/25.1729.md** (score=0.1322)
- **sections/25.1533.md** (score=0.1243)
- **sections/25.856.md** (score=0.1227)
- **sections/25.105.md** (score=0.1132)
- **sections/25.869.md** (score=0.1121)

## Model response

```text
According to the text, the proof-of-compliance rule generally requires that the aircraft be equipped with fire protection systems that meet the requirements of § 25.1713. Specifically, it requires that the aircraft be at least fire-resistant and protected from heat that could generate ignition hazards.  It also requires that electrical systems be designed to prevent ignition and that oxygen equipment and lines be protected from heat and flame.
```
