# Route 4 Studio eval - B5 - unsloth/gemma-3-1b-it

## Metadata

- route: route-04-llm-wiki
- prompt_id: B5
- studio_active_model: `unsloth/gemma-3-1b-it`
- latency_seconds: 112.910
- retrieval: lexical top-5 over wiki Markdown corpus

## KPI proxies

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1814 |
| context_isolation_jaccard | 0.1085 |
| citation_adherence | 0.0000 |

## Question

```text
How does Part 25 address structural loads for transport category airplane design?
```

## Rubric

```text
Must mention loads, structural design criteria, and limit/ultimate when evidenced.
```

## Retrieved wiki pages

- **sections/25.1435.md** (score=0.2041)
- **sections/25.305.md** (score=0.1807)
- **sections/25.657.md** (score=0.1777)
- **sections/25.362.md** (score=0.1738)
- **sections/25.511.md** (score=0.1709)

## Model response

```text
According to the text, the ground load requirements for multiple-wheel landing gear units are determined by the distribution of the limit loads among the wheels. The text states that the transverse shift in the load centroid due to unsymmetrical load distribution must be considered. This means that the distribution of the limit loads among the wheels must be established for each landing, taxiing, and ground handling condition, taking into account the effects of the following factors:

*   The number of wheels and their physical arrangements.
*   Any differentials in tire diameters resulting from a combination of manufacturing tolerances, tire growth, and tire wear.
*   The maximum tire-diameter differential equal to 2/3 of the most unfavorable combination of diameter variations that is obtained when taking into account manufacturing tolerances, tire growth, and tire wear.

The text also states that a maximum tire-diameter differential equal to 2/3 of the most unfavorable combination of diameter variations that is obtained when taking into account manufacturing tolerances, tire growth, and tire wear may be assumed.
```
