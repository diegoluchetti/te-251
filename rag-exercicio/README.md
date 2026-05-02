# RAG Exercicio TE-251

Projeto para a segunda entrega da disciplina TE-251 (2026.1): Open WebUI, RAG local e benchmark de modelos conversacionais com ate 1B parametros.

## Objetivo

Construir e documentar um ambiente local para:

1. Executar Open WebUI na maquina local.
2. Configurar uma Knowledge/RAG com um corpus aeronautico aberto e permitido.
3. Comparar tres modelos <=1B parametros.
4. Executar Benchmark A (model-only) e Benchmark B (RAG no corpus).
5. Produzir relatorio Markdown/PDF com rastreabilidade, transparencia de IA e resultados.

## Estrutura

- `docs/`: enunciado, metodologia e documentacao auxiliar.
- `raw/`: fontes brutas, screenshots e saidas brutas de benchmark.
- `src/`: scripts auxiliares para benchmark, RAG e reporting.
- `reports/`: relatorio final e tabelas de resultados.
- `memory/`: logs JSONL por modelo testado.
- `vault/`: vault Obsidian com arquitetura, decisoes, estrategia, memoria do agente e log.

## Estado Atual

Scaffold inicial criado. Proxima fase: configurar Open WebUI/Ollama, selecionar corpus, ingerir Knowledge e executar benchmarks.

## Reproducao Planejada

1. Conferir runtime em `docs/metodologia/runtime-local.md`.
2. Baixar modelos definidos em `docs/metodologia/modelos.md`.
3. Subir Open WebUI localmente via Docker.
4. Criar Knowledge com o documento unico em `raw/corpus/14_cfr_part_25_2026-04-30.pdf`.
5. Rodar prompts de `src/benchmark/benchmark_a_prompts.json` sem RAG.
6. Rodar perguntas de `src/benchmark/benchmark_b_questions.csv` com RAG.
7. Consolidar resultados em `reports/results.csv`, `memory/*.jsonl` e no relatorio.

## Arquitetura Escolhida

Open WebUI + harness leve:

- Open WebUI executa chat e Knowledge.
- Ollama serve modelos locais <=1B.
- `vault/` registra arquitetura, decisoes, corpus e log.
- `memory/` registra execucoes por modelo em JSONL.
- `reports/` consolida entrega academica.

Sem secrets neste repositorio. Variaveis de ambiente devem ser documentadas por nome, nunca com valores sensiveis.
