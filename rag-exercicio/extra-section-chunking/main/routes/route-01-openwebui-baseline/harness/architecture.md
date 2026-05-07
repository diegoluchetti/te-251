# Route 01 Architecture

## Strategy

Default vector RAG using Open WebUI Knowledge over the whole PDF.

## Components

- Open WebUI container.
- Ollama local runtime.
- Knowledge: `TE-251`.
- Corpus: full 14 CFR Part 25 PDF.
- Models: `qwen2.5:0.5b`, `gemma3:1b`, `llama3.2:1b`.

## Output

Baseline scores and raw outputs used as control for all other routes.
