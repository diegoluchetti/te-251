# Route 4 Studio eval - B4 - unsloth/gemma-3-1b-it

## Metadata

- route: route-04-llm-wiki
- prompt_id: B4
- studio_active_model: `unsloth/gemma-3-1b-it`
- latency_seconds: 276.901
- retrieval: lexical top-5 over wiki Markdown corpus

## KPI proxies

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1396 |
| context_isolation_jaccard | 0.2087 |
| citation_adherence | 1.0000 |

## Question

```text
What kinds of takeoff or landing performance requirements appear in Part 25?
```

## Rubric

```text
Must mention takeoff/landing performance and specified conditions.
```

## Retrieved wiki pages

- **sections/25.671.md** (score=0.1531)
- **sections/25.239.md** (score=0.1424)
- **sections/25.703.md** (score=0.1409)
- **sections/25.1533.md** (score=0.1336)
- **sections/25.525.md** (score=0.1280)

## Model response

```text
According to the text, takeoff warning systems must be installed and meet the following requirements:

*   The maximum takeoff weights must be established as the weights at which compliance is shown with the applicable provisions of this part (including the takeoff climb provisions of § 25.121(a) through (c)).
*   The maximum landing weights must be established as the weights at which compliance is shown with the applicable provisions of this part (including the landing and approach climb provisions of §§ 25.121(a) through (c)).
*   The requirements of this section and §§ 25.121(a), 25.123(c), 25.143(b)(1) and (2), 25.149, 25.201(c)(2), 25.239, and 25.251(b) through (e) apply also to amphibians.
*   The requirements of this section and §§ 25.121(a), 25.123(c), 25.143(b)(1) and (2) apply also to seaplanes.
*   The design weights must be met at each operating weight up to the design landing weight except that, for the takeoff condition prescribed in § 25.531, the design water takeoff weight (the maximum weight for water taxi and takeoff run) must be used.
*   The critical centers of gravity within the limits for which certification is requested must be considered to reach maximum design loads for each part of the seaplane structure.
*   Unless otherwise prescribed, the seaplane as a whole is assumed to be subjected to the loads corresponding to the load factors specified in § 25.527.
*   In applying the loads resulting from the load factors prescribed in § 25.527, the loads may be distributed over the hull or main float bottom (in order to avoid excessive local shear loads and bending moments at the location of water load application) using pressures not less than those prescribed in § 25.533(c).
```
