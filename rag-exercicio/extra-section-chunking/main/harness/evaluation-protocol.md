# Common Evaluation Protocol

## Task Families

| Family | Purpose | KPI link |
|---|---|---|
| Single-section lookup | Tests direct retrieval and citation | Section Accuracy |
| Multi-section reasoning | Tests synthesis across sections | Effective Memory Efficiency |
| Modal language interpretation | Tests legal/technical precision | Evidence Score |
| Insufficient evidence | Tests abstention and hallucination resistance | Context Isolation / Drift Rate |
| Fixed response schema | Tests long-horizon prompt adherence | Prompting Efficiency / System Adherence |

## Required Output Schema

Each answer should be evaluated against this expected structure:

```text
Section:
Evidence:
Answer:
Caveat:
```

## Required CSV Fields

```csv
route_id,model,question_id,task_family,expected_sections,answer_path,latency_seconds,section_accuracy,evidence_score_1_3,drift_detected,format_adherence,cost_notes,audit_notes
```

## Scoring Rules

- `section_accuracy`: `1` if the expected section is cited or clearly used; otherwise `0`.
- `evidence_score_1_3`: `1` unsupported/incorrect, `2` partial, `3` supported and faithful.
- `drift_detected`: `true` when the answer adds unsupported pretrained/general knowledge.
- `format_adherence`: `1` if the required schema is followed; otherwise `0`.

## Evidence Rule

Every result row must point to a raw output file. Summary tables without raw outputs are not accepted as evidence.
