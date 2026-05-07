# Result Row Schema

Canonical CSV columns:

```csv
route_id,model,question_id,task_family,expected_sections,answer_path,latency_seconds,section_accuracy,evidence_score_1_3,drift_detected,format_adherence,cost_notes,audit_notes
```

## Field Definitions

| Field | Definition |
|---|---|
| `route_id` | `route-01`, `route-02`, `route-03`, or `route-04` |
| `model` | Model ID used for response generation |
| `question_id` | Stable question ID shared across routes |
| `task_family` | Common evaluation family |
| `expected_sections` | Pipe-separated expected section IDs |
| `answer_path` | Path to raw answer output |
| `latency_seconds` | Approximate complete-response latency |
| `section_accuracy` | `0` or `1` |
| `evidence_score_1_3` | Evidence score using common rubric |
| `drift_detected` | `true` or `false` |
| `format_adherence` | `0` or `1` |
| `cost_notes` | Compute/setup cost notes |
| `audit_notes` | Human verification notes |
