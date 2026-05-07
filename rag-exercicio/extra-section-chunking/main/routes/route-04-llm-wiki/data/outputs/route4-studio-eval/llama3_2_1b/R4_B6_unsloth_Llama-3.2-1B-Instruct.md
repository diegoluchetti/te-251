# Route 4 Studio eval - B6 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-04-llm-wiki
- prompt_id: B6
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 31.925
- retrieval: lexical top-2 over wiki Markdown corpus

## KPI proxies

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1501 |
| context_isolation_jaccard | 0.3584 |
| citation_adherence | 1.0000 |

## Question

```text
What concerns does Part 25 establish for aircraft control systems?
```

## Rubric

```text
Must mention control systems and operability/safety.
```

## Retrieved wiki pages

- **sections/25.1309.md** (score=0.1623)
- **sections/25.333.md** (score=0.1380)

## Model response

```text
Part 25 of the Federal Aviation Regulations (FARs) establishes requirements for aircraft control systems, including:

1. **Flight control systems**: The requirements of this section, except as identified below, apply to any system on the airplane that is used for flight control.
2. **Flight control jam conditions**: Part 25 addresses specific flight control conditions, such as:
	* Single failures in the brake system
	* Failure of the flight control jam conditions addressed by § 25.671(c)(3)
	* Uncontained engine rotor failure
	* Engine case rupture
	* Engine case burn-through failures
	* Propeller debris release failures
3. **Flight deck pitch control motion**: The effects of systems that can affect pitch control, such as a stick pusher, must be taken into account.
4. **Airplane loads**: The requirements for airplane loads, including normal acceleration at the center of gravity, must be met within specific boundaries.
5. **Flight maneuvering envelope**: The flight deck pitch control motion must be within the boundaries of the representative maneuvering envelope (V-n diagram) to ensure safe flight operations.

These requirements are specified in Part 25 of the FARs, which is up to date as of 4/30/2026.
```
