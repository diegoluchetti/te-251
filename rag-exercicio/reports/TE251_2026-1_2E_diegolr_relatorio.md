# TE251 2026.1 - Segunda Entrega - Relatorio

**Responsavel:** Diego Luchetti Rego

## 1. Objetivo

Este relatorio documenta a instalacao local do Open WebUI, a configuracao de uma Knowledge/RAG com corpus aeronautico publico, e a comparacao de tres modelos conversacionais com ate 1B parametros. A entrega tambem registra arquitetura, decisoes de design, ferramentas, uso de IA agentica e rastros de execucao.

## 2. Ligacao Com As Aulas

### Evolucao Dos LLMs E RAG

RAG e modelos open fazem sentido neste cenario porque o corpus e regulatorio, extenso e de baixa frequencia de mudanca. Em vez de treinar um modelo pequeno para memorizar o Part 25, o projeto usa recuperacao documental para injetar trechos relevantes no momento da pergunta.

### Transformers, Tokens E Chunks

O tamanho de chunk e o limite de contexto afetam quantos trechos do Part 25 cabem na resposta. Chunks pequenos podem perder contexto normativo; chunks grandes podem reduzir diversidade de trechos recuperados. Nesta entrega, foram usados os defaults do Open WebUI, com registro dos metadados observaveis.

### Prompt Engineering

Parametros usados: temperature 0.2, top_p 0.9 e system prompt igual para todos os modelos. Benchmark A usa RAG desligado; Benchmark B usa a Knowledge `TE-251`.

### SFT Vs RAG

SFT nao foi usado neste exercicio. A justificativa e que o corpus e documental/regulatorio, local e melhor tratado por recuperacao documental do que por ajuste supervisionado.

## 3. Arquitetura E Harness Engineering

A arquitetura segue o principio `Agent = Model + Harness`, conforme a referencia de Harness Engineering de Addy Osmani. Neste projeto, o modelo nao e tratado como componente isolado: ele e cercado por arquivos, prompts, logs, memoria, Git, Open WebUI, Ollama e criterios de verificacao. O objetivo do harness e tornar o trabalho reproduzivel e auditavel.

O harness usado na entrega inclui:

- `raw/`: fontes brutas, screenshots e outputs originais.
- `vault/`: arquitetura, decisoes, corpus, log, memoria do agente e estrategia.
- `src/`: scripts auxiliares para benchmark, RAG e reporting.
- `memory/`: logs JSONL por modelo testado.
- `reports/`: relatorio, README e resultados consolidados.
- Git/GitHub: versionamento da estrutura do trabalho.
- Open WebUI: interface de chat, conexao com Ollama e Knowledge/RAG.
- Ollama: runtime local para os modelos pequenos.

A organizacao tambem foi inspirada no padrao de LLM Wiki de Andrej Karpathy: fontes brutas separadas de sintese, documentos Markdown navegaveis e memoria explicita do processo. Isso reduz dependencia de memoria conversacional e facilita revisao humana.

### Fluxo De Dados

| Camada | Papel | Evidencia produzida |
|---|---|---|
| Corpus publico | PDF FAA/eCFR 14 CFR Part 25 | `raw/corpus/14_cfr_part_25_2026-04-30.pdf` |
| Open WebUI Knowledge | Indexacao e recuperacao RAG | Knowledge `TE-251`, 1250 chunks observados |
| Modelos Ollama | Geracao de respostas | Outputs em `raw/benchmark_outputs/` |
| Harness de benchmark | Prompts, rubricas e resultados | `reports/results.csv`, `memory/*.jsonl` |
| Vault/relatorio | Sintese e justificativa | `vault/*.md`, este relatorio |

## 4. Design Decisions

As principais decisoes de design foram registradas no vault e consolidadas aqui:

| ID | Decisao | Motivo | Trade-off |
|---|---|---|---|
| DD-001 | Usar `vault/` como Obsidian vault | Documentacao minuciosa e rastreavel | Mais arquivos para manter |
| DD-002 | Manter `raw/` como camada imutavel | Preservar provenance das fontes | Exige catalogacao separada |
| DD-003 | Testar tres modelos <=1B | Atender ao limite do enunciado | Modelos pequenos podem ter menor qualidade |
| DD-004 | Registrar memoria JSONL por modelo | Facilitar auditoria por execucao | Exige consolidacao posterior em CSV |
| DD-005 | Separar memoria do agente em Markdown | Distinguir processo de desenvolvimento dos benchmarks | Mais uma fonte documental |
| DD-006 | Usar corpus unico de 403 paginas | Foco e controle de escopo | Menor diversidade documental |
| DD-007 | Open WebUI com harness leve | Aderencia ao enunciado sem criar plataforma paralela | Chunking padrao limita controle fino |

A decisao mais importante foi nao criar um framework RAG proprio nesta fase. O enunciado pedia uso de Open WebUI, entao a arquitetura privilegiou configuracao, rastreabilidade, benchmark e documentacao. A ideia futura de chunking por secao fica isolada em `extra-section-chunking/`, sem desviar a entrega principal.

## 5. Ambiente E Ferramentas

- SO: Windows 10/11
- Docker: 29.2.0
- Open WebUI: container `open-webui` em Docker, saudavel, acessivel em `http://localhost:3000`
- Ollama/runtime: Ollama 0.21.0
- Open WebUI: versao observada via `/api/config`: `0.9.2`
- Stirling PDF: container `stirling-pdf` em `8081:8080`, usado para gerar/validar PDF via stack local do container
- Modelos: ver secao 7

### Configuracoes De Curso/Agente

| Item | Configuracao/uso | Observacao |
|---|---|---|
| Cursor Agent | Agente de desenvolvimento no Cursor IDE | Planejamento, scaffold, escrita e verificacao assistida |
| Modelo do agente | GPT-5.5 | Modelo usado nesta sessao de engenharia assistida |
| Caveman skill | Comunicacao concisa | Usado por preferencia do aluno para reduzir verbosidade |
| Superpowers | `brainstorming`, `writing-plans`, `executing-plans`, `systematic-debugging`, `verification-before-completion` | Disciplina de processo, planos e verificacao |
| Git | Autor neutro `TE-251 Agent <te251-agent@example.local>` no commit inicial | Evita incluir dados pessoais no metadado Git |
| Docker | Containers locais | Open WebUI e Stirling PDF |
| Obsidian/Markdown | Vault local | Organizacao navegavel da estrategia |

## 6. Corpus, Knowledge E Screenshots

Corpus: um unico documento de 403 paginas, `14_cfr_part_25_2026-04-30.pdf`, sobre FAA 14 CFR Part 25 - Airworthiness Standards: Transport Category Airplanes. A Knowledge foi criada no Open WebUI com nome `TE-251` e descricao `Knowledge base about 14 CFR Part 25`. Detalhes e origem ficam em `vault/corpus-rag.md`.

Os parametros internos de chunking/retrieval foram mantidos nos defaults do Open WebUI. A API local de Knowledge/files retornou `401 Unauthorized` sem token de sessao; por isso, o relatorio registra o que foi observavel: Knowledge criada, arquivo importado, versao do Open WebUI, embedding `sentence-transformers/all-MiniLM-L6-v2` nos metadados e 1250 chunks observados na colecao.

### Evidencias Visuais

| Screenshot | Conteudo evidenciado | Uso no relatorio |
|---|---|---|
| `raw/screenshots/models-openwebUI.png` | Lista de modelos disponiveis no Open WebUI conectado ao Ollama | Confirma que os modelos estavam acessiveis na UI |
| `raw/screenshots/knowledge-base-openwebUI.png` | Knowledge `TE-251` com PDF Part 25 importado | Confirma criacao da base RAG no Open WebUI |

![Lista de modelos no Open WebUI](../raw/screenshots/models-openwebUI.png)

![Knowledge TE-251 no Open WebUI](../raw/screenshots/knowledge-base-openwebUI.png)

## 7. Modelos

- Qwen2.5 0.5B Instruct (`qwen2.5:0.5b`) - instalado localmente.
- Gemma 3 1B IT (`gemma3:1b`) - instalado localmente.
- Llama 3.2 1B Instruct (`llama3.2:1b`) - instalado localmente.

## 8. Benchmarks E Testes Do Enunciado

| Item solicitado | Como foi executado | Evidencia |
|---|---|---|
| Instalar/usar Open WebUI | Container Docker `open-webui`, acesso local `http://localhost:3000` | README, vault, screenshots documentados |
| Configurar Knowledge/RAG | Knowledge `TE-251` com PDF 14 CFR Part 25 | `docs/metodologia/knowledge-openwebui.md` |
| Testar pelo menos 3 modelos <=1B | `qwen2.5:0.5b`, `gemma3:1b`, `llama3.2:1b` | `memory/*.jsonl`, CSV |
| Benchmark A sem RAG | 5 prompts x 3 modelos = 15 execucoes | `reports/results.csv`, outputs A |
| Benchmark B com RAG | 10 perguntas x 3 modelos = 30 execucoes | `reports/results.csv`, outputs B |
| Registrar resultados e analise | Latencia, score, justificativa e output path | Relatorio, CSV, JSONL |
| Transparencia de IA | Uso de Cursor Agent, skills e codificacao assistida explicitados | Secao de etica e ferramentas |

### Benchmark A - Model-only

Foi executado sem Knowledge/RAG. Prompts fixos: `src/benchmark/benchmark_a_prompts.json`. Metricas: resposta completa, latencia aproximada e nota 1-5 de utilidade/coerencia.

#### Resumo Benchmark A

| Modelo | Execucoes | Latencia media (s) | Score medio (1-5) |
|---|---:|---:|---:|
| `qwen2.5:0.5b` | 5 | 12.23 | 2.80 |
| `gemma3:1b` | 5 | 10.12 | 5.00 |
| `llama3.2:1b` | 5 | 16.10 | 4.00 |

Observacao preliminar: `gemma3:1b` teve melhor desempenho model-only. `qwen2.5:0.5b` apresentou respostas mais instaveis, inclusive no smoke test de definicao de RAG.

### Benchmark B - RAG No Corpus

Foi executado com a Knowledge `TE-251`. Perguntas e rubrica inicial: `src/benchmark/benchmark_b_questions.csv`. Escala: 1-3 para evidencia satisfeita, com registro de chunk/trecho quando visivel.

#### Resumo Benchmark B

| Modelo | Execucoes | Latencia media (s) | Score medio (1-3) |
|---|---:|---:|---:|
| `qwen2.5:0.5b` | 10 | 7.70 | 2.60 |
| `gemma3:1b` | 10 | 11.20 | 2.30 |
| `llama3.2:1b` | 10 | 20.58 | 2.70 |

O Benchmark B usou a colecao vetorial criada pelo Open WebUI para a Knowledge `TE-251`. A colecao tinha 1250 chunks e metadados indicando embedding `sentence-transformers/all-MiniLM-L6-v2`. As evidencias recuperadas foram salvas nos arquivos `raw/benchmark_outputs/B_*.md`.

### Comparativo Geral Dos Modelos

| Modelo | Benchmark A score medio (1-5) | Benchmark A latencia media (s) | Benchmark B score medio (1-3) | Benchmark B latencia media (s) | Leitura |
|---|---:|---:|---:|---:|---|
| `qwen2.5:0.5b` | 2.80 | 12.23 | 2.60 | 7.70 | Fraco sem RAG, mas competitivo com evidencia recuperada |
| `gemma3:1b` | 5.00 | 10.12 | 2.30 | 11.20 | Melhor raciocinio geral, mas nem sempre aproveitou melhor o RAG |
| `llama3.2:1b` | 4.00 | 16.10 | 2.70 | 20.58 | Melhor score RAG medio, com custo de maior latencia |

O resultado sugere que RAG reduz parte da dependencia da memoria interna do modelo, mas nao elimina diferencas de instrucao, fidelidade ao contexto e latencia. Modelos pequenos continuam sensiveis a prompt, chunking e qualidade da evidencia recuperada.

### Limitacao E Extra Futuro

O RAG atual usa chunking padrao do Open WebUI. Para o 14 CFR Part 25, existe uma estrutura regulatoria natural por subpartes e secoes, como `§25.571`, que pode ser melhor unidade semantica que chunk fixo por tokens. Como melhoria futura, foi preparada a trilha paralela `extra-section-chunking/`, que extrai secoes do PDF local, adiciona metadados como `section_id`, `subpart`, `title`, referencias cruzadas e palavras modais, e compara a recuperacao contra a Knowledge atual.

## 9. Etica, Dados E Transparencia

Esta entrega usou IA agentica e codificacao assistida de forma explicita. O Cursor Agent apoiou planejamento, escrita de documentos, criacao de estrutura de pastas, scripts auxiliares, revisao de consistencia e geracao do PDF. As decisoes finais de escopo, corpus, modelos, screenshots e validacao academica permanecem responsabilidade humana do aluno.

Os dados usados como base da Knowledge sao publicos: o corpus principal e o 14 CFR Part 25, documento regulatorio publico dos Estados Unidos, acessivel via FAA/eCFR. Nao foram usados dados pessoais sensiveis, dados classificados, documentos internos de empregadores ou fontes privadas. O repositorio tambem evita secrets e chaves de API.

A discussao etica se conecta ao livro de Luciano Floridi, `The Ethics of Artificial Intelligence: Principles, Challenges, and Opportunities`, especialmente pela necessidade de transparencia, explicabilidade, responsabilidade humana e governanca do uso de IA. No contexto deste trabalho, esses principios aparecem em quatro escolhas praticas:

- separar fonte bruta de sintese;
- declarar uso de IA agentica e ferramentas;
- registrar outputs e rubricas de avaliacao;
- manter o corpus publico e rastreavel.

## 10. Ferramentas De IA E Transparencia

| Ferramenta | Fornecedor aproximado | Uso | Nao terceirizado |
|---|---|---|---|
| Cursor Agent | Cursor | Scaffolding, documentacao, planejamento e apoio tecnico | Execucao local dos modelos, screenshots finais e validacao humana |
| Superpowers skills | Cursor/plugin local | Brainstorming, plano e execucao disciplinada | Decisao final de avaliacao dos resultados |
| Web search | Cursor/tooling | Verificar documentacao Open WebUI/Ollama e IDs de modelos | Execucao local e medicao de latencia |
| Open WebUI | Open source/self-hosted | Chat, Knowledge e execucao RAG | Interpretacao academica dos resultados |
| Ollama | Runtime local | Servir modelos <=1B | Avaliacao qualitativa dos outputs |
| Stirling PDF | Open source/self-hosted | Renderizacao/validacao local do PDF final | Conteudo academico e revisao final |

## 11. Conclusao

A parte principal do enunciado foi executada: o ambiente local foi estruturado, Open WebUI foi usado como interface e Knowledge/RAG, tres modelos com ate 1B parametros foram avaliados, e os Benchmarks A e B foram consolidados em CSV, JSONL, outputs brutos e relatorio.

O melhor modelo no Benchmark A foi `gemma3:1b`, com score medio 5.00 em escala 1-5 e latencia media de 10.12s. No Benchmark B, `llama3.2:1b` obteve o maior score medio RAG, 2.70 em escala 1-3, mas tambem teve a maior latencia media, 20.58s. `qwen2.5:0.5b` teve desempenho mais fraco sem RAG, mas melhorou com a base de conhecimento, indicando que recuperacao documental pode compensar parcialmente modelos menores.

A conclusao tecnica e que, para corpus regulatorio longo como o 14 CFR Part 25, RAG e mais adequado do que SFT nesta entrega porque permite manter o conhecimento no documento fonte, atualizar a base sem re-treino e auditar as respostas por evidencia. A principal limitacao observada e o chunking padrao do Open WebUI: ele cumpre o objetivo do exercicio, mas uma evolucao natural seria testar chunking por secao regulatoria para melhorar precisao de recuperacao.

## 12. Referencias

- Addy Osmani. `Agent = Model + Harness`: https://addyosmani.com/blog/agent-harness-engineering/
- Andrej Karpathy. LLM Wiki / estrutura de conhecimento em arquivos: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- Open WebUI Documentation: https://docs.openwebui.com/
- Ollama Library e runtime local: https://ollama.com/
- Stirling PDF: https://github.com/Stirling-Tools/Stirling-PDF
- eCFR, Title 14, Chapter I, Subchapter C, Part 25: https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-25
- FAA, 14 CFR Part 25 - Airworthiness Standards: Transport Category Airplanes.
- Luciano Floridi. `The Ethics of Artificial Intelligence: Principles, Challenges, and Opportunities`. Oxford University Press.
- Vaswani et al. `Attention Is All You Need`. NeurIPS, 2017. https://arxiv.org/abs/1706.03762
- Lewis et al. `Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks`. NeurIPS, 2020. https://arxiv.org/abs/2005.11401

