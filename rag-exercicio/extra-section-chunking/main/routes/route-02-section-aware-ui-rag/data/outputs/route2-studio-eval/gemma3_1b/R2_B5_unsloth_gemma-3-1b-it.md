# Route 2 Studio eval - B5 - unsloth/gemma-3-1b-it

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B5
- studio_active_model: `unsloth/gemma-3-1b-it`
- latency_seconds: 114.681
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2085 |
| context_isolation_jaccard | 0.1478 |
| citation_adherence | 0.0000 |

## Question

```text
How does Part 25 address structural loads for transport category airplane design?
```

## Rubric (Benchmark B)

```text
Must mention loads, structural design criteria, and limit/ultimate when evidenced.
```

## Retrieved sections

- **25.1435** (score=0.2287) pages 250-251 — Hydraulic systems
- **25.657** (score=0.2083) pages 122-122 — Hinges
- **25.303** (score=0.2052) pages 68-68 — Factor of safety
- **25.511** (score=0.2004) pages 101-101 — Ground load: unsymmetrical loads on multiple-wheel units
- **25.361** (score=0.1999) pages 83-84 — Engine and auxiliary power unit torque

## Model response

```text
Part 25 addresses structural loads for transport category airplanes through the following key aspects:

**The overarching principle:** Part 25 emphasizes that aircraft structures must withstand the “limit load” – the maximum load a structure is designed to handle – without permanent deformation. This is crucial for ensuring safe flight.

**Specific provisions:**

*   **Limit Load Requirements:** The regulations specify that elements of the hydraulic system (like tubes and fittings) must withstand a “limit load” – a maximum load that the design can handle without failure. This is defined as “the proof pressure without rupture” and “the ultimate pressure without rupture.”
*   **Design Considerations:**  The design of each element must ensure it can withstand this limit load. This includes:
    *   **Withstanding Deformation:**  Elements must be designed to withstand deformation without causing the failure of the intended function.  This is achieved through a factor of safety.
    *   **Ultimate Load Calculation:**  The design must withstand the “ultimate load” – the maximum load the structure is designed to handle. This is calculated using the design operating pressure (DOP) and a factor of safety.
*   **Factor of Safety:**  A factor of safety (typically 1.5) is applied to the prescribed limit load. This provides a margin of safety, ensuring that the structure can handle unexpected loads.
*   **Towing Loads:**  The regulations address towing loads, requiring the installation of tandem strut gear arrangements and considering the effects of unsymmetrical loads on the wheel arrangement.
*   **Ground Load Considerations:**  The regulations also address ground load conditions, including the requirement to consider the effects of unsymmetrical loads on the wheels and the potential for a “seesaw” motion.

**In essence, Part 25 mandates a rigorous design approach that prioritizes structural integrity and limits the maximum load an aircraft can handle, incorporating factors to ensure safe flight conditions.**
```
