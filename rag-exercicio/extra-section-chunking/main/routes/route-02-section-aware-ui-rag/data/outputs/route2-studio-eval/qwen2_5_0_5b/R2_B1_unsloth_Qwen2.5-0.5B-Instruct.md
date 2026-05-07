# Route 2 Studio eval - B1 - unsloth/Qwen2.5-0.5B-Instruct

## Metadata

- route: route-02-section-aware-ui-rag
- prompt_id: B1
- studio_active_model: `unsloth/Qwen2.5-0.5B-Instruct`
- latency_seconds: 174.143
- temperature: 0.2
- top_p: 0.9
- retrieval: lexical top-5 over `part25_sections.jsonl`

## KPI proxies (Neural Computer framing — see `extra-section-chunking/main/harness/metrics.md`)

| Proxy | Value |
|---|---:|
| memory_efficiency_retrieval_mean | 0.2865 |
| context_isolation_jaccard | 0.0286 |
| citation_adherence | 0.0000 |

## Question

```text
Under 14 CFR Part 25, which aircraft do these airworthiness requirements apply to?
```

## Rubric (Benchmark B)

```text
Must mention transport category airplanes and applicability of Part 25.
```

## Retrieved sections

- **25.1360** (score=0.3068) pages 271-271 — Precautions against injury
- **25.399** (score=0.3027) pages 89-89 — Dual control system
- **25.781** (score=0.2866) pages 140-141 — Cockpit control knob shape
- **25.497** (score=0.2772) pages 98-98 — Tail-wheel yawing
- **25.1415** (score=0.2591) pages 245-246 — must be near an exit available during an unplanned ditching

## Model response

```text
Under 14 CFR Part 25, these airworthiness requirements apply to:

- Transport Category Airplanes
- Transport Category Airplanes with an airworthiness number of 25.001 or higher
- Transport Category Airplanes with an airworthiness number of 25.002 or higher
- Transport Category Airplanes with an airworthiness number of 25.003 or higher
- Transport Category Airplanes with an airworthiness number of 25.004 or higher
- Transport Category Airplanes with an airworthiness number of 25.005 or higher
- Transport Category Airplanes with an airworthiness number of 25.006 or higher
- Transport Category Airplanes with an airworthiness number of 25.007 or higher
- Transport Category Airplanes with an airworthiness number of 25.008 or higher
- Transport Category Airplanes with an airworthiness number of 25.009 or higher
- Transport Category Airplanes with an airworthiness number of 25.010 or higher
- Transport Category Airplanes with an airworthiness number of 25.011 or higher
- Transport Category Airplanes with an airworthiness number of 25.012 or higher
- Transport Category Airplanes with an airworthiness number of 25.013 or higher
- Transport Category Airplanes with an airworthiness number of 25.014 or higher
- Transport Category Airplanes with an airworthiness number of 25.015 or higher
- Transport Category Airplanes with an airworthiness number of 25.016 or higher
- Transport Category Airplanes with an airworthiness number of 25.017 or higher
- Transport Category Airplanes with an airworthiness number of 25.018 or higher
- Transport Category Airplanes with an airworthiness number of 25.019 or higher
- Transport Category Airplanes with an airworthiness number of 25.020 or higher
- Transport Category Airplanes with an airworthiness number of 25.021 or higher
- Transport Category Airplanes with an airworthiness number of 25.022 or higher
- Transport Category Airplanes with an airworthiness number of 25.023 or higher
- Transport Category Airplanes with an airworthiness number of 25.024 or higher
- Transport Category Airplanes with an airworthiness number of 25.025 or higher
- Transport Category Airplanes with an airworthiness number of 25.026 or higher
- Transport Category Airplanes with an airworthiness number of 25.027 or higher
- Transport Category Airplanes with an airworthiness number of 25.028 or higher
- Transport Category Airplanes with an airworthiness number of 25.029 or higher
- Transport Category Airplanes with an airworthiness number of 25.030 or higher
- Transport Category Airplanes with an airworthiness number of 25.031 or higher
- Transport Category Airplanes with an airworthiness number of 25.032 or higher
- Transport Category Airplanes with an airworthiness number of 25.033 or higher
- Transport Category Airplanes with an airworthiness number of 25.034 or higher
- Transport Category Airplanes with an airworthiness number of 25.035 or higher
- Transport Category Airplanes with an airworthiness number of 25.036 or higher
- Transport Category Airplanes with an airworthiness number of 25.037 or higher
- Transport Category Airplanes with an airworthiness number of 25.038 or higher
- Transport Category Airplanes with an airworthiness number of 25.039 or higher
- Transport Category Airplanes with an airworthiness number of 25.040 or higher
- Transport Category Airplanes with an airworthiness number of 25.041 or higher
- Transport Category Airplanes with an airworthiness number of 25.042 or higher
- Transport Category Airplanes with an airworthiness number of 25.043 or higher
- Transport Category Airplanes with an airworthiness number of 25.044 or higher
- Transport Category Airplanes with an airworthiness number of 25.045 or higher
- Transport Category Airplanes with an airworthiness number of 25.046 or higher
- Transport Category Airplanes with an airworthiness number of 25.047 or higher
- Transport Category Airplanes with an airworthiness number of 25.048 or higher
- Transport Category Airplanes with an airworthiness number of 25.049 or higher
- Transport Category Airplanes with an airworthiness number of 25.050 or higher
- Transport Category Airplanes with an airworthiness number of 25.051 or higher
- Transport Category Airplanes with an airworthiness number of 25.052 or higher
- Transport Category Airplanes with an airworthiness number of 25.053 or higher
- Transport Category Airplanes with an airworthiness number of 25.054 or higher
- Transport Category Airplanes with an airworthiness number of 25.055 or higher
- Transport Category Airplanes with an airworthiness number of 25.056 or higher
- Transport Category Airplanes with an airworthiness number of 25.057 or higher
- Transport Category Airplanes with an airworthiness number of 25.058 or higher
- Transport Category Airplanes with an airworthiness number of 25.059 or higher
- Transport Category Airplanes with an airworthiness number of 25.060 or higher
- Transport Category Airplanes with an airworthiness number of 25.061 or higher
- Transport Category Airplanes with an airworthiness number of 25.062 or higher
- Transport Category Airplanes with an airworthiness number of 25.063 or higher
- Transport Category Airplanes with an airworthiness number of 25.064 or higher
- Transport Category Airplanes with an airworthiness number of 25.065 or higher
- Transport Category Airplanes with an airworthiness number of 25.066 or higher
- Transport Category Airplanes with an airworthiness number of 25.067 or higher
- Transport Category Airplanes with an airworthiness number of 25.068 or higher
- Transport Category Airplanes with an airworthiness number of 25.069 or higher
- Transport Category Airplanes with an airworthiness number of 25.070 or higher
- Transport Category Airplanes with an airworthiness number of 25.071 or higher
- Transport Category Airplanes with an airworthiness number of 25.072 or higher
- Transport Category Airplanes with an airworthiness number of 25.073 or higher
- Transport Category Airplanes with an airworthiness number of 25.074 or higher
- Transport Category Airplanes with an airworthiness number of 25.075 or higher
- Transport Category Airplanes with an airworthiness number of 25.076 or higher
- Transport Category Airplanes with an airworthiness number of 25.077 or higher
- Transport Category Airplanes with an airworthiness number of 25.078 or higher
- Transport Category Airplanes with an airworthiness number of 25.079 or higher
- Transport Category Airplanes with an airworthiness number of 25.080 or higher
- Transport Category Airplanes with an airworthiness number of 25.081 or higher
- Transport Category Airplanes with an airworthiness number of 25.082 or higher
- Transport Category Airplanes with an airworthiness number of 25.083 or higher
- Transport Category Airplanes with an airworthiness number of 25.084 or higher
- Transport Category Airplanes with an airworthiness number of 25.085 or higher
- Transport Category Airplanes with an airworthiness number of 25.086 or higher
- Transport Category Airplanes with an airworthiness number of 25.087 or higher
- Transport Category Airplanes with an airworthiness number of 25.088 or higher
- Transport Category Airplanes with an airworthiness number of 25.089 or higher
- Transport Category Airplanes with an airworthiness number of 25.090 or higher
- Transport Category Airplanes with an airworthiness number of 25.091 or higher
- Transport Category Airplanes with an airworthiness number of 25.092 or higher
```
