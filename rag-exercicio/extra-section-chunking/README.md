# Extra Section Chunking

Backlog futuro para avaliar chunking por secao do 14 CFR Part 25.

Esta trilha nao substitui a entrega principal TE-251. Ela deve ser executada apenas depois de concluir Benchmark A, Benchmark B, relatorio e screenshots obrigatorios.

## Objetivo

Comparar a Knowledge atual do Open WebUI, criada com ingestao padrao do PDF inteiro, contra uma Knowledge futura baseada em secoes regulatórias.

## Modelos

Usar os mesmos modelos ja configurados:

- `qwen2.5:0.5b`
- `gemma3:1b`
- `llama3.2:1b`

## Estrutura

- `raw/source-notes.md`: notas sobre fonte e limitacoes.
- `sections/part25_sections.jsonl`: chunks por secao, futuro.
- `sections/part25_sections_index.csv`: indice das secoes, futuro.
- `scripts/extract_sections.py`: extrator futuro.
- `scripts/validate_sections.py`: validador futuro.
- `evaluation/section_questions.csv`: perguntas futuras para comparacao.
- `evaluation/retrieval_comparison.csv`: resultados futuros.
- `docs/design.md`: design da trilha.
- `docs/limitations.md`: riscos e limitacoes.
