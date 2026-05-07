# Route 4 Studio eval - B7 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-04-llm-wiki
- prompt_id: B7
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 13.945
- retrieval: lexical top-2 over wiki Markdown corpus

## KPI proxies

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2021 |
| context_isolation_jaccard | 0.1503 |
| citation_adherence | 0.0000 |

## Question

```text
What kinds of fire protection requirements appear in Part 25?
```

## Rubric

```text
Must mention fire protection and applicable materials/systems.
```

## Retrieved wiki pages

- **sections/25.1723.md** (score=0.2171)
- **sections/25.856.md** (score=0.1872)

## Model response

```text
The provided excerpts from the text indicate that the following fire protection requirements appear in Part 25:

1. Flammable fluid fire protection
2. Electrical fire protection
3. Thermal/Acoustic insulation materials
4. Fire-resistant materials for electrical wiring and cables
5. Fire-resistant materials for aircraft wiring and cables
6. Fire-resistant materials for cargo compartments
7. Fire-resistant materials for critical systems and structure
8. Fire-resistant materials for ceiling and sidewall liner panels in cargo compartments
9. Fire-resistant materials for other cargo compartments
```
