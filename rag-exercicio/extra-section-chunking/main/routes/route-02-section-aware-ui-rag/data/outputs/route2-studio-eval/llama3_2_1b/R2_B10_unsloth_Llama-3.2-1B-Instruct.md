# Route 2 Studio eval - B10 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B10
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 43.999
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.1558 |
| context_isolation_jaccard | 0.1593 |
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
**Part 25 Structural Section:**

* **Fatigue (safe-life) evaluation**: The applicant must demonstrate that the structure can withstand repeated loads without detectable cracks.
* **Sonic fatigue strength**: The structure must be designed to prevent catastrophic failure due to sonic cracks.
* **Damage-tolerance (discrete source) evaluation**: The structure must be capable of withstanding various sources of damage, such as impact, fan blade impact, engine failure, and high energy rotating machinery failure.

**Part 25 Systems Section:**

* **Lightning protection**: The structure must be protected against lightning strikes.
* **Bonding and design**: The structure must be properly bonded and designed to prevent electrical currents from damaging the aircraft.
* **Diverting electrical current**: The structure must be designed to divert electrical currents in case of a fault.

**Comparison:**

* Both sections address design safety, but the Part 25 structural section focuses on the structural integrity of the aircraft, while the Part 25 systems section focuses on electrical safety.
* The Part 25 structural section requires a more detailed evaluation of the structure's ability to withstand various sources of damage, whereas the Part 25 systems section focuses on preventing electrical currents from damaging the aircraft.
* The Part 25 systems section requires a more detailed design and testing of the electrical systems, whereas the Part 25 structural section does not.
* The Part 25 systems section requires a more comprehensive understanding of the aircraft's electrical systems and their interaction with the structure, whereas the Part 25 structural section focuses on the structure's overall integrity.

In summary, the Part 25 structural section and the Part 25 systems section address design safety in different ways, with the structural section focusing on the structural integrity of the aircraft and the systems section focusing on electrical safety.
```
