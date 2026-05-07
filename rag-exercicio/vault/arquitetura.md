# Arquitetura

## Visao Geral

O projeto usa uma arquitetura local-first para executar RAG e benchmark com rastreabilidade completa.

```mermaid
flowchart TD
  rawSources["Raw sources"] --> openWebUI["Open WebUI Knowledge"]
  openWebUI --> ragChat["RAG chat"]
  models["Modelos <=1B via Ollama"] --> openWebUI
  prompts["Benchmark prompts"] --> openWebUI
  openWebUI --> outputs["Raw benchmark outputs"]
  outputs --> reports["Relatorio e CSV"]
  decisions["Vault Obsidian"] --> reports
  outputs --> memory["Memory JSONL por modelo"]
```

## Camadas

1. `raw/`: fontes brutas e evidencias. Esta camada nao deve ser reescrita sem criar nova versao.
2. `vault/`: sintese, arquitetura, decisoes, estrategia e memoria operacional.
3. `src/`: scripts auxiliares para benchmark, RAG e reporting.
4. `reports/`: artefatos finais para submissao.
5. `memory/`: logs JSONL por modelo testado.

## Harness

O harness inclui Cursor, AGENTS.md, vault Obsidian, arquivos JSONL, prompts versionados, logs, Open WebUI, Ollama, Git e verificacoes manuais/automatizadas. A decisao central e tratar documentacao e memoria como parte executavel do sistema, nao como pos-escrita. Trabalho recente em IHC sobre Obsidian como base de conhecimento pessoal (``second brain'') reforca que estrategias de organizacao orientadas a recuperacao influenciam a manutencao do corpus---argumento alinhado a usar Markdown ligado como memoria externa auditavel para humanos e agentes (Ferreira et al., arXiv:2509.20187 / INTERACT 2025).

## Fluxo De Benchmark

1. Benchmark A: usar chat sem Knowledge/RAG, aplicar cinco prompts fixos e registrar resposta, latencia e nota 1-5.
2. Benchmark B: usar Knowledge/RAG com corpus proprio, aplicar no minimo dez perguntas e registrar evidencia satisfeita em escala 1-3.
3. Consolidar respostas brutas em `raw/benchmark_outputs/` e resultados em `reports/results.csv`.

## Runtime Local

Decisao: usar Ollama no host e Open WebUI em Docker.

- Docker verificado: 29.2.0.
- Ollama verificado: 0.21.0.
- Open WebUI recomendado: imagem `ghcr.io/open-webui/open-webui:main`, porta local `3000`.
- Persistencia: volume Docker `open-webui:/app/backend/data`.

## Modelos

| Modelo | ID Ollama | Status |
|---|---|---|
| Qwen2.5 0.5B Instruct | `qwen2.5:0.5b` | Disponivel no Ollama library; precisa baixar |
| Gemma 3 1B IT | `gemma3:1b` | Ja baixado localmente |
| Llama 3.2 1B Instruct | `llama3.2:1b` | Disponivel no Ollama library; precisa baixar |

## Knowledge

Knowledge criada: `TE-251`.

Fonte unica:

- `raw/corpus/14_cfr_part_25_2026-04-30.pdf`
- 403 paginas
- FAA 14 CFR Part 25

Parametros de RAG a registrar durante configuracao:

- chunk size;
- overlap;
- embedding/retrieval visivel no Open WebUI;
- top-k ou parametro equivalente, se exposto;
- screenshot da Knowledge com arquivo importado.

## Harness De Evidencia

Cada execucao de benchmark deve produzir quatro rastros:

1. resposta bruta em `raw/benchmark_outputs/`;
2. linha preenchida em `reports/results.csv`;
3. evento append-only no JSONL do modelo em `memory/`;
4. marco de processo em `vault/log.md`.

## Rota 4 (LLM Wiki)

- Entrada: `route-02 ... part25_sections.jsonl`.
- Transformacao: paginas Markdown por secao/subparte/conceito + grafo (`nodes.json`/`edges.json`) + indices CSV.
- Execucao: retrieval lexical top-K sobre wiki + inferencia Studio.
- Saidas: `route4_studio_eval.jsonl`, `route4_kpis_aggregate.tex`, `route_llama_r1234_aggregate.tex`.
