# Route 4 Studio eval - B2 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-04-llm-wiki
- prompt_id: B2
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 16.865
- retrieval: lexical top-2 over wiki Markdown corpus

## KPI proxies

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1283 |
| context_isolation_jaccard | 0.2308 |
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

## Model response

```text
The proof-of-compliance rule generally requires the applicant to prepare Instructions for Continued Airworthiness (ICAW) that are approved by the FAA and applicable to the specific aircraft type (H section) and are designed to demonstrate compliance with the applicable provisions of the part (H section) through the takeoff climb provisions (§§ 25.121(a) through (c)) and landing and approach climb provisions (§§ 25.121(d) through (f)).

This means that the applicant must establish the maximum takeoff weights and landing weights for the specific aircraft type, and demonstrate that these weights are met for the specific altitudes and ambient temperatures specified in the applicable provisions.
```
