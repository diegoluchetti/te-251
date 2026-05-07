# Route 2 Studio eval - B10 - unsloth/gemma-3-1b-it

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B10
- studio_active_model: `unsloth/gemma-3-1b-it`
- latency_seconds: 97.142
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1558 |
| context_isolation_jaccard | 0.1968 |
| citation_adherence | 0.0000 |

## Question

```text
At a high level, compare how a Part 25 structural section and a systems section address design safety.
```

## Rubric (Benchmark B)

```text
Must mention two areas/sections and the relationship between structural and systems requirements.
```

## Retrieved sections

- **25.609** (score=0.1734) pages 116-116 — Protection of structure
- **25.581** (score=0.1607) pages 114-115 — Lightning protection
- **25.1729** (score=0.1539) pages 275-275 — Instructions for Continued Airworthiness: EWIS
- **25.4** (score=0.1459) pages 23-23 — Definitions
- **25.1101** (score=0.1451) pages 206-207 — Carburetor air preheater design

## Model response

```text
Here’s a concise comparison of how Part 25 and Systems sections address design safety, based solely on the provided excerpts:

**Part 25 (Structural Safety):**

*   **Focus:** Directly addresses the structural integrity of the airplane – ensuring it can withstand repeated loads and potential failures.
*   **Key Requirements:** Requires “fatigue (safe-life) evaluation,” “Sonic fatigue strength,” and protection against “catastrophic failure caused by sonic cracks.”  It mandates bonding components properly and designing components to prevent endangerment.
*   **Emphasis:**  The core principle is that the structure must be able to withstand repeated loads and avoid catastrophic failure.  It emphasizes a “failure mode” analysis to determine if a structural failure is probable.

**Systems Section (Safety Systems):**

*   **Focus:**  Addresses the overall safety of the aircraft’s systems and components, including both structural and non-structural elements.
*   **Key Requirements:**  Requires protection against “lightning,” “uncontained fan blade impact,” “uncontained engine failure,” and “uncontained high energy rotating machinery failure.” It also mandates compliance with specific provisions related to “Bonding the components properly to the airframe” and “Designing the components so that a strike will not endanger the airplane.”
*   **Emphasis:**  It stresses the need to protect against catastrophic failures due to lightning, and to prevent endangering the aircraft through design features like fuel system pressure and flow requirements, low fuel alerts, and engine oil tank design.

**In essence:** Part 25 focuses on the *structure* itself, while Systems focuses on the *systems* that contribute to the overall safety of the aircraft.  Both sections aim to ensure the airplane’s structural integrity and to mitigate potential hazards.
```
