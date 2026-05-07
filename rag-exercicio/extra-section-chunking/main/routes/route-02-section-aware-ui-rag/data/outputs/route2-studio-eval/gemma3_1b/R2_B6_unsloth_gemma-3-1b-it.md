# Route 2 Studio eval - B6 - unsloth/gemma-3-1b-it

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B6
- studio_active_model: `unsloth/gemma-3-1b-it`
- latency_seconds: 58.878
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1682 |
| context_isolation_jaccard | 0.2275 |
| citation_adherence | 0.0000 |

## Question

```text
What concerns does Part 25 establish for aircraft control systems?
```

## Rubric (Benchmark B)

```text
Must mention control systems and operability/safety.
```

## Retrieved sections

- **25.609** (score=0.2097) pages 116-116 — Protection of structure
- **25.1157** (score=0.1601) pages 212-212 — Carburetor air temperature controls
- **25.1513** (score=0.1601) pages 260-260 — Minimum control speed
- **25.1711** (score=0.1575) pages 273-273 — Component identification: EWIS
- **25.399** (score=0.1538) pages 89-89 — Dual control system

## Model response

```text
Part 25 establishes the following concerns for aircraft control systems:

*   **Structure Protection:** Each part of the structure must be protected from damage.
*   **EWIS Component Isolation:** EWIS components must be isolated to prevent hazardous conditions.
*   **Physical Separation:** EWIS components must be designed and installed with adequate physical separation from heated equipment, hot air ducts, and lines. This separation must be designed to prevent abrasion, chafing, vibration damage, and other mechanical damage.
*   **Redundancy Requirements:** For systems requiring redundancy, EWIS components must be designed and installed with adequate physical separation and be specifically identified.
*   **Hazardous Failure Conditions:** EWIS components must be labeled or otherwise identified using a consistent method to facilitate identification of the component, its function, and its design limitations.
*   **Maintenance and Repair:** Components must be marked or identified with a consistent method to facilitate maintenance and repair.
```
