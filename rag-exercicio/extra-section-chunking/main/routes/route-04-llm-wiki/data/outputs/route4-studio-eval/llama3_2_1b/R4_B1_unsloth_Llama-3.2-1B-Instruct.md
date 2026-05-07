# Route 4 Studio eval - B1 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-04-llm-wiki
- prompt_id: B1
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 4.213
- retrieval: lexical top-2 over wiki Markdown corpus

## KPI proxies

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2457 |
| context_isolation_jaccard | 0.0303 |
| citation_adherence | 0.0000 |

## Question

```text
Under 14 CFR Part 25, which aircraft do these airworthiness requirements apply to?
```

## Rubric

```text
Must mention transport category airplanes and applicability of Part 25.
```

## Retrieved wiki pages

- **sections/25.335.md** (score=0.2488)
- **sections/25.1515.md** (score=0.2425)

## Model response

```text
The airworthiness requirements specified in the excerpts appear to apply to transport category airplanes.
```
