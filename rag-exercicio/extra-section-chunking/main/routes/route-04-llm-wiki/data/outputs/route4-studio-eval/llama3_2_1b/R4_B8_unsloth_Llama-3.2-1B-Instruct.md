# Route 4 Studio eval - B8 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-04-llm-wiki
- prompt_id: B8
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 22.855
- retrieval: lexical top-2 over wiki Markdown corpus

## KPI proxies

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1621 |
| context_isolation_jaccard | 0.3133 |
| citation_adherence | 0.0000 |

## Question

```text
How are equipment and instruments treated under Part 25 requirements?
```

## Rubric

```text
Must mention equipment, instruments, and applicable requirements.
```

## Retrieved wiki pages

- **sections/25.856.md** (score=0.1696)
- **sections/25.629.md** (score=0.1547)

## Model response

```text
According to the excerpts, equipment and instruments are treated under Part 25 requirements as follows:

* Any equipment or instrument that is not specifically exempted from the requirements of Part 25 must meet the applicable test criteria prescribed in part I of appendix F of the part or other approved equivalent methods.
* Equipment or instruments that are specifically exempted from the requirements of Part 25 must be protected so that they cannot be damaged by the movement of cargo in the compartment.
* For equipment or instruments that are not specifically exempted, the aeroelastic stability evaluation required under this section must include the following:
	+ Continuous joints in metal plating, welded joints, and scarf joints in wood.
	+ Whirl modes associated with any propeller or rotating device that contributes significant dynamic forces.
	+ Condition of operation within the maneuvering envelope.
```
