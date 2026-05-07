# Route 2 Studio eval - B3 - unsloth/gemma-3-1b-it

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B3
- studio_active_model: `unsloth/gemma-3-1b-it`
- latency_seconds: 77.928
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2060 |
| context_isolation_jaccard | 0.2642 |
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
Part 25 addresses weight limits and center of gravity through the following points:

*   **Weight Limits:** The document specifies that weight limits must be established using ice accretions defined in Part II of Appendix C, assuming normal operation of the airplane and its ice protection system.  If the applicant doesn’t seek certification for flight in icing conditions defined in Appendix O, these requirements are met using the ice accretions defined in Appendix O.
*   **Center of Gravity Limits:** The document states that the extreme forward and aft center of gravity limitations must be established for “practically separable operating conditions.”  If the applicant doesn’t seek certification for flight in icing conditions defined in Appendix O, these limits must be met using the ice accretions defined in Appendix O.
*   **Protection of Structure:**  Each part of the structure must meet weight limits, and these limits must be established using ice accretions defined in Part II, paragraphs (b) and (d) of Appendix O, assuming normal operation of the airplane and its ice protection system.
*   **Maximum Weights:**  The document specifies ranges of weights and centers of gravity that must be established, with limitations on exceeding those limits.
*   **Instructions for Continued Airworthiness (EWIS):**  The applicant must prepare Instructions for Continued Airworthiness (EWIS) applicable to EWIS in accordance with Appendix H sections H25.4 and H25.5.
```
