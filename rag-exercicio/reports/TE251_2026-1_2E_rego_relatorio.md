# TE251 2026.1 - Segunda Entrega - Relatorio

**Responsavel:** Diego Luchetti Rego

## 1. Objetivo

Este relatorio documenta a instalacao local do Open WebUI, a configuracao de RAG com Knowledge, e a comparacao de tres modelos conversacionais com ate 1B parametros.

## 2. Ligacao Com As Aulas

### Evolucao Dos LLMs E RAG

RAG e modelos open fazem sentido neste cenario porque o corpus e regulatorio, extenso e de baixa frequencia de mudanca. Em vez de treinar um modelo pequeno para memorizar o Part 25, o projeto usa recuperacao documental para injetar trechos relevantes no momento da pergunta.

### Transformers, Tokens E Chunks

O tamanho de chunk e o limite de contexto afetam quantos trechos do Part 25 cabem na resposta. Chunks pequenos podem perder contexto normativo; chunks grandes podem reduzir diversidade de trechos recuperados. Os valores finais do Open WebUI serao registrados apos criacao da Knowledge.

### Prompt Engineering

Parametros planejados: temperature 0.2, top_p 0.9 e system prompt igual para todos os modelos. Benchmark A usa RAG desligado; Benchmark B usa a Knowledge `TE-251`.

### SFT Vs RAG

SFT nao sera usado neste exercicio. A justificativa planejada e que o corpus e documental/regulatorio, local e melhor tratado por recuperacao documental do que por ajuste supervisionado.

## 3. Ambiente

- SO: Windows 10/11
- Docker: 29.2.0
- Open WebUI: container `open-webui` em Docker, saudavel, acessivel em `http://localhost:3000`
- Ollama/runtime: Ollama 0.21.0
- Modelos: ver secao 5

## 4. Corpus E RAG

Corpus: um unico documento de 403 paginas, `14_cfr_part_25_2026-04-30.pdf`, sobre FAA 14 CFR Part 25 - Airworthiness Standards: Transport Category Airplanes. A Knowledge foi criada no Open WebUI com nome `TE-251` e descricao `Knowledge base about 14 CFR Part 25`. Detalhes e origem ficam em `vault/corpus-rag.md`.

## 5. Modelos

- Qwen2.5 0.5B Instruct (`qwen2.5:0.5b`) - instalado localmente.
- Gemma 3 1B IT (`gemma3:1b`) - instalado localmente.
- Llama 3.2 1B Instruct (`llama3.2:1b`) - instalado localmente.

## 6. Benchmark A - Model-only

Sera executado sem Knowledge/RAG. Prompts fixos: `src/benchmark/benchmark_a_prompts.json`. Metricas: resposta completa, latencia aproximada e nota 1-5 de utilidade/coerencia.

### Resumo Benchmark A

| Modelo | Execucoes | Latencia media (s) | Score medio (1-5) |
|---|---:|---:|---:|
| `qwen2.5:0.5b` | 5 | 12.23 | 2.80 |
| `gemma3:1b` | 5 | 10.12 | 5.00 |
| `llama3.2:1b` | 5 | 16.10 | 4.00 |

Observacao preliminar: `gemma3:1b` teve melhor desempenho model-only. `qwen2.5:0.5b` apresentou respostas mais instaveis, inclusive no smoke test de definicao de RAG.

## 7. Benchmark B - RAG No Corpus

Sera executado com a Knowledge `TE-251`. Perguntas e rubrica inicial: `src/benchmark/benchmark_b_questions.csv`. Escala: 1-3 para evidencia satisfeita, com registro de chunk/trecho quando visivel.

### Resumo Benchmark B

| Modelo | Execucoes | Latencia media (s) | Score medio (1-3) |
|---|---:|---:|---:|
| `qwen2.5:0.5b` | 10 | 7.70 | 2.60 |
| `gemma3:1b` | 10 | 11.20 | 2.30 |
| `llama3.2:1b` | 10 | 20.58 | 2.70 |

O Benchmark B usou a colecao vetorial criada pelo Open WebUI para a Knowledge `TE-251`. A colecao tinha 1250 chunks e metadados indicando embedding `sentence-transformers/all-MiniLM-L6-v2`. As evidencias recuperadas foram salvas nos arquivos `raw/benchmark_outputs/B_*.md`.

### Limitacao E Extra Futuro

O RAG atual usa chunking padrao do Open WebUI. Para o 14 CFR Part 25, existe uma estrutura regulatoria natural por subpartes e secoes, como `§25.571`, que pode ser melhor unidade semantica que chunk fixo por tokens. Como melhoria futura, sera planejada uma trilha paralela `extra-section-chunking/`, que extrai secoes do PDF local, adiciona metadados como `section_id`, `subpart`, `title`, referencias cruzadas e palavras modais, e compara a recuperacao contra a Knowledge atual.

## 8. Etica E Dados

Usar apenas fontes publicas, permitidas e sem dados pessoais sensiveis.

## 9. Ferramentas De IA E Transparencia

| Ferramenta | Fornecedor aproximado | Uso | Nao terceirizado |
|---|---|---|---|
| Cursor Agent | Cursor | Scaffolding, documentacao, planejamento e apoio tecnico | Execucao local dos modelos, screenshots finais e validacao humana |
| Superpowers skills | Cursor/plugin local | Brainstorming, plano e execucao disciplinada | Decisao final de avaliacao dos resultados |
| Web search | Cursor/tooling | Verificar documentacao Open WebUI/Ollama e IDs de modelos | Execucao local e medicao de latencia |

## 10. Conclusao

A preencher apos benchmarks.

