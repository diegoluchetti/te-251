# Route 4 Studio eval - B1 - unsloth/gemma-3-1b-it

## Metadata

- route: route-04-llm-wiki
- prompt_id: B1
- studio_active_model: `unsloth/gemma-3-1b-it`
- latency_seconds: 72.284
- retrieval: lexical top-5 over wiki Markdown corpus

## KPI proxies

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2246 |
| context_isolation_jaccard | 0.0235 |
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

- **sections/25.1801.md** (score=0.2357)
- **sections/25.1317.md** (score=0.2232)
- **sections/25.907.md** (score=0.2229)
- **sections/25.399.md** (score=0.2216)
- **sections/25.657.md** (score=0.2194)

## Model response

```text
According to the text, the requirements apply to aircraft that have “movable tail surfaces” installed. Specifically, the requirements are found in sections 25.619, 25.625, and 25.161.
```
