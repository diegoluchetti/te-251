# Route 2 Studio eval - B5 - unsloth/Llama-3.2-1B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B5
- studio_active_model: `unsloth/Llama-3.2-1B-Instruct`
- latency_seconds: 59.336
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2085 |
| context_isolation_jaccard | 0.1033 |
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
Part 25 of the Federal Aviation Regulations (FARs) addresses the design and testing of structural loads for transport category airplanes. Here's a concise overview of the key aspects:

**Design Requirements**

1. **Limit loads**: Part 25 defines the limit loads that must be applied to the structure, including:
	* Takeoff power/thrust
	* Maximum continuous power/thrust
	* Maximum propeller speed
	* Maximum speed
2. **Design criteria**: Part 25 establishes design criteria for the structure, including:
	* The maximum allowable stress in the structure
	* The maximum allowable deflection
	* The maximum allowable temperature
3. **Material selection**: Part 25 requires the selection of materials that meet the design requirements.

**Testing and Inspection**

1. **Design load tests**: Part 25 requires the performance of design load tests to determine the limit loads.
2. **Load testing**: Part 25 specifies the requirements for load testing, including the type and duration of the test.
3. **Inspection**: Part 25 requires the inspection of the structure to verify that it meets the design requirements.

**Special Considerations**

1. **Unsymmetrical loads**: Part 25 requires the consideration of unsymmetrical loads, including the effects of differentials in tire diameters.
2. **Towing loads**: Part 25 specifies the requirements for towing loads, including the maximum allowable loads.
3. **Engine and auxiliary power unit (EAPU) loads**: Part 25 requires the consideration of EAPU loads, including the maximum allowable loads.

**Enhanced Display**

Part 25 requires the use of enhanced display, which includes:

1. **Limit loads**: The display of limit loads, including the maximum allowable loads.
2. **Design criteria**: The display of design criteria, including the maximum allowable stress and deflection.
3. **Material selection**: The display of material selection criteria.

Overall, Part 25 provides a comprehensive framework for the design and testing of structural loads for transport category airplanes, ensuring that the aircraft is safe and reliable for flight.
```
