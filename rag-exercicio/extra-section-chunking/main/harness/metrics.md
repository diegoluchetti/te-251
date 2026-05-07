# Common Metrics

## Efficiency Dimensions

Efficiency is not only speed. A route is more efficient when it solves the same regulatory task with:

- higher section accuracy;
- stronger evidence grounding;
- lower drift/hallucination;
- better schema adherence;
- lower latency;
- lower setup or compute cost;
- easier human audit;
- easier corpus update.

## Neural Computer-Inspired KPIs

| KPI | Operational metric |
|---|---|
| Effective Memory Efficiency | Multi-section questions answered without losing required facts |
| Context Isolation / Drift Rate | Frequency of unsupported claims from parametric priors |
| Prompting Efficiency / System Adherence | Consistency of required schema and citation routine |

## Route-Level Summary

Each route should report:

```csv
route_id,mean_latency,mean_section_accuracy,mean_evidence_score,drift_rate,format_adherence_rate,auditability_notes,cost_notes
```
