# Route 04 Design Decisions

## R4-DD-001 - Source Text Remains Primary

- Decision: wiki summaries are secondary; exact source text remains authoritative.
- Reason: summaries can distort regulatory meaning.
- Status: accepted.

## R4-DD-002 - Graph Before Embeddings

- Decision: build section and cross-reference graph before optional vector search.
- Reason: Part 25 has explicit structural links that should not be hidden inside embeddings.
- Status: accepted.
