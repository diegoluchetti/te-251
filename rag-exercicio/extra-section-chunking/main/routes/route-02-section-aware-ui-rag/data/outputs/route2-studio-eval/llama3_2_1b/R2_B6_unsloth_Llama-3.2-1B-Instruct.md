# Route 2 Studio eval - B6 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B6
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 27.838
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1682 |
| context_isolation_jaccard | 0.2159 |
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
Part 25 of the Federal Aviation Regulations (FARs) establishes requirements for aircraft control systems, including:

1. **Dual control system**: Part 25.399 sets requirements for dual control systems, which are used in aircraft that require pilots to operate in opposition to each other.
2. **Limiting pilot forces and torques**: Part 25.399 requires pilots to use individual pilot forces not less than 0.75 times those obtained under a single pilot forces and torques rule.
3. **Identification of control system components**: Part 25.1711 requires identification of control system components, including the identification of the component part number, function, and separation requirement for bundles.
4. **Physical separation**: Part 25.1711 requires adequate physical separation between the control system and other aircraft components and structure to prevent interference or damage.
5. **Labeling and identification**: Part 25.1711 requires labeling and identification of control system components using a consistent method to facilitate maintenance, repair, or alteration.

These requirements are designed to ensure safe and reliable operation of aircraft control systems, particularly in situations where pilots must operate in opposition to each other.
```
