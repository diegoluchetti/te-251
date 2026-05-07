# Route 2 Studio eval - B3 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B3
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 66.434
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2060 |
| context_isolation_jaccard | 0.3217 |
| citation_adherence | 0.0000 |

## Question

```text
How does Part 25 address weight limits and center of gravity?
```

## Rubric (Benchmark B)

```text
Must mention weight limits, center-of-gravity limits, and approved envelope/conditions.
```

## Retrieved sections

- **25.1519** (score=0.2582) pages 261-261 — Weight, center of gravity, and weight distribution
- **25.27** (score=0.2254) pages 27-27 — Center of gravity limits
- **25.609** (score=0.1952) pages 116-116 — Protection of structure
- **25.25** (score=0.1782) pages 26-27 — Weight limits
- **25.1729** (score=0.1732) pages 275-275 — Instructions for Continued Airworthiness: EWIS

## Model response

```text
Part 25 of the Federal Aviation Regulations (FARs) addresses weight limits and center of gravity (COG) in several sections. Here's a breakdown of the key points:

**Weight Limits:**

* Part 25.25 establishes the requirements for establishing weight limits for aircraft, including the maximum weights corresponding to specific operating conditions.
* The maximum weights are determined based on the airplane's operating conditions, such as ramp, ground, water taxi, takeoff, en route, and landing.
* The maximum weights are specified in terms of the highest weight selected by the applicant for each condition.

**Center of Gravity (COG):**

* Part 25.27 establishes the requirements for establishing COG limits.
* The COG limits are determined based on the airplane's weight distribution, including the spanwise distribution.
* The COG limits are specified in terms of the maximum weights corresponding to specific conditions, such as the maximum weight at the selected condition.

**Additional Requirements:**

* Part 25.609 requires that each part of the aircraft be shown using the ice accretions defined in Part II of Appendix C of the FARs, assuming normal operation of the aircraft and its ice protection system.
* Part 25.609 also requires that compliance be shown using the ice accretions defined in Part II, paragraphs (b) and (d) of Appendix O, assuming normal operation of the aircraft and its ice protection system.

**Exceptions:**

* Part 25.121(a) requires that the applicant meet the requirements for flight in icing conditions, except for the requirements for compliance with Part 25.121(a)(1), (2), (b)(1), (2), (c)(1), 25.149, 25.201(c)(2), 25.207(c), (d), and (e)(1), 25.239, and 25.251(b) through (e), which are met in the Appendix O icing conditions for which certification is not sought.
* Part 25.207(c) and (d) require that compliance be shown using the ice accretions defined in Part II, paragraphs (c) and (d) of Appendix O, assuming normal operation of the aircraft and its ice protection system in the landing configuration for which certification is sought, but need not be met for other configurations.

In summary, Part 25 establishes the requirements for establishing weight limits and COG limits for aircraft, including the maximum weights and COG limits determined based on specific operating conditions. The requirements also include exceptions for certain conditions, such as flight in icing conditions, and compliance must be shown using the ice accretions defined in Part II of Appendix O.
```
