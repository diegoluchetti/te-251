# Extra Section Chunking

Backlog futuro para avaliar chunking por secao do 14 CFR Part 25.

Esta trilha nao substitui a entrega principal TE-251. Ela deve ser executada apenas depois de concluir Benchmark A, Benchmark B, relatorio e screenshots obrigatorios.

## Objetivo

Comparar a Knowledge atual do Open WebUI, criada com ingestao padrao do PDF inteiro, contra uma Knowledge futura baseada em secoes regulatórias.

## Escopo Atual

Esta etapa extra agora segue um plano pratico:

1. extrair secoes do PDF local do 14 CFR Part 25;
2. validar os chunks por secao;
3. preparar seed data para Unsloth Studio Data Recipes na Rota 2;
4. comparar a Knowledge original `TE-251` da Rota 1 contra a Rota 2 executada no Unsloth Studio;
5. documentar o metodo e os resultados em um paper IEEE em ingles.

O plano usa tambem KPIs inspirados em Neural Computer theory:

- Effective Memory Efficiency;
- Context Isolation / Drift Rate;
- Prompting Efficiency and System Adherence.

## Rotas De Implementacao

O planejamento agora compara quatro rotas:

1. **Open WebUI baseline:** Knowledge `TE-251` com PDF inteiro e defaults.
2. **Section-aware RAG/UI:** Unsloth Studio obrigatorio usando chunks por secao.
3. **Unsloth fine-tuning:** melhor modelo da rota 1 adaptado com LoRA/QLoRA em RunPod.
4. **LLM Wiki:** wiki Markdown estilo Karpathy para memoria humana + agentica.

Detalhes ficam em `docs/routes-roadmap.md` e `docs/route-brainstorm-summary.md`.

## Arvore De Implementacao

A implementacao pratica fica organizada em `main/`:

```text
main/
  harness/                         # arquitetura, decisoes e protocolo comuns
  shared/                          # schemas, prompts, corpus e avaliacao comum
  routes/
    route-01-openwebui-baseline/
    route-02-section-aware-ui-rag/
    route-03-unsloth-finetuning-runpod/
    route-04-llm-wiki/
```

Cada rota tem seu proprio `harness/`, `data/`, `logs/` e scripts/notebooks quando aplicavel. A Rota 2 deve ser implementada em `main/routes/route-02-section-aware-ui-rag/`, com Unsloth Studio como UI/workflow obrigatorio, sem misturar outputs com a entrega principal nem com a Rota 1.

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
- `docs/architecture.md`: arquitetura detalhada.
- `docs/implementation-plan.md`: plano de implementacao pratico.
- `docs/routes-roadmap.md`: roadmap das quatro rotas.
- `docs/route-brainstorm-summary.md`: sintese dos brainstorms por rota.
- `docs/limitations.md`: riscos e limitacoes.
- `paper/section_aware_rag_ieee.tex`: paper IEEE (principal no Overleaf).
- `paper/references.bib`: BibTeX.
- `paper/route1_kpis_aggregate.tex`, `route2_kpis_aggregate.tex`, `route12_rag_poison_probe.tex`, `route_llama_r1234_aggregate.tex`, `route4_kpis_aggregate.tex`: fragmentos incluidos pelo manuscript principal via `\\input{...}` (regenerados pelos scripts de agregacao das rotas).- `main/`: arvore organizada de harness e implementacao por rota.
