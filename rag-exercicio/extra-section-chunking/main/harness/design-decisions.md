# Common Design Decisions

## CDD-001 - Separate Harness Per Route

- Context: the project now compares four implementation routes for the same problem.
- Decision: each route gets its own `harness/`, `data/`, `logs/`, and route-specific documentation.
- Reason: prevents mixing baseline artifacts with experimental outputs.
- Status: accepted.

## CDD-002 - Shared Evaluation Protocol

- Context: route comparison only makes sense if all routes answer the same task.
- Decision: common task families and metrics live in `main/harness/` and `main/shared/`.
- Reason: keeps comparisons fair across RAG, fine-tuning, and wiki approaches.
- Status: accepted.

## CDD-003 - Route 2 Starts From Section Extraction

- Context: Route 2, Route 3, and Route 4 all depend on validated section records.
- Decision: implement section extraction and validation before fine-tuning or wiki generation.
- Reason: avoids encoding extraction errors into downstream systems.
- Status: accepted.
