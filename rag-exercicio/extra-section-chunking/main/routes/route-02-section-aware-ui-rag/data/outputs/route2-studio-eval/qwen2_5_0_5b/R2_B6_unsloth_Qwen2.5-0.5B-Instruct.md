# Route 2 Studio eval - B6 - unsloth/Qwen2.5-0.5B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B6
- studio_active_model: `unsloth/Qwen2.5-0.5B-Instruct`
- latency_seconds: 28.498
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1682 |
| context_isolation_jaccard | 0.3190 |
| citation_adherence | 1.0000 |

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
Part 25 establishes several concerns for aircraft control systems, including:

1. **Safety**: The system must be designed and installed with adequate physical separation between EWIS components and heated equipment, hot air ducts, and lines, so that an EWIS component failure will not create a hazardous condition. This ensures the safety of the aircraft and crew.

2. **Reliability**: Each EWIS must be designed and installed so there is adequate physical separation between it and other aircraft components and aircraft structure, and so that the EWIS is protected from sharp edges and corners, to minimize potential for abrasion/chafing, vibration damage, and other types of mechanical damage.

3. **Performance**: The system must be designed for the pilots operating in opposition, using individual pilot forces not less than 0.75 times those obtained under § 25.395, and the control system must be designed for pilot forces applied in the same direction, using individual pilot forces not less than 0.75 times those obtained under § 25.395.

4. **Safety**: The system must be designed and installed with adequate physical separation between EWIS components and heated equipment, hot air ducts, and lines, so that an EWIS component failure will not create a hazardous condition. This ensures the safety of the aircraft and crew.

5. **Reliability**: The system must be designed and installed with adequate physical separation between EWIS components and other aircraft components and aircraft structure, and so that the EWIS is protected from sharp edges and corners, to minimize potential for abrasion/chafing, vibration damage, and other types of mechanical damage.

6. **Performance**: The system must be designed and installed with adequate physical separation between EWIS components and heated equipment, hot air ducts, and lines, so that an EWIS component failure will not create a hazardous condition. This ensures the safety of the aircraft and crew.
```
