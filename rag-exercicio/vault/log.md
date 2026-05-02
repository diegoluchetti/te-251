# Log

## [2026-05-02] scaffold | Estrutura inicial

- Criada estrutura base do projeto TE-251.
- Registradas referencias de harness engineering e LLM Wiki.
- Definidos tres modelos iniciais <=1B: Qwen2.5 0.5B Instruct, Gemma 3 1B IT, Llama 3.2 1B Instruct.
- Definida memoria dos modelos em `memory/*.jsonl` e memoria do agente em `vault/agent-memory.md`.

## [2026-05-02] verificacao | Git layout

- Verificado que `C:\Users\Administrator\Documents\te-251` ainda nao e repositorio Git.
- Verificado que `C:\Users\Administrator\Documents\te-251\rag-exercicio` ainda nao e repositorio Git.
- Recomendacao registrada: inicializar Git no diretorio pai `te-251` para versionar `rag-exercicio/` como subpasta.

## [2026-05-02] decisao | Corpus unico

- Usuario decidiu usar um unico documento de 403 paginas como base da Knowledge em vez de tres documentos.
- Documento copiado para `raw/corpus/14_cfr_part_25_2026-04-30.pdf`.
- Vault atualizado para refletir corpus unico, impacto no Benchmark B e decisao DD-006.

## [2026-05-02] arquitetura | Plano RAG implementado

- Escolhida arquitetura Open WebUI + harness leve.
- Docker verificado: 29.2.0.
- Ollama verificado: 0.21.0.
- Modelos confirmados no Ollama library: `qwen2.5:0.5b`, `gemma3:1b`, `llama3.2:1b`.
- Modelo `gemma3:1b` ja baixado localmente; `qwen2.5:0.5b` e `llama3.2:1b` ainda precisam ser baixados.
- Criados documentos operacionais em `docs/metodologia/` para runtime, modelos, Knowledge, benchmark e reporting.

## [2026-05-02] verificacao | Modelos locais

- Verificado com `ollama list` que os tres modelos alvo estao instalados localmente.
- `qwen2.5:0.5b`: ID `a8b0c5157701`, tamanho aproximado 397 MB.
- `gemma3:1b`: ID `8648f39daa8f`, tamanho aproximado 815 MB.
- `llama3.2:1b`: ID `baf6a787fdff`, tamanho aproximado 1.3 GB.

## [2026-05-02] execucao | Open WebUI

- Docker Desktop estava instalado, mas o daemon nao estava ativo; daemon foi iniciado.
- Container `open-webui` ja existia, foi iniciado sem criar duplicado.
- Healthcheck do container chegou a `healthy`.
- `http://localhost:3000` respondeu HTTP 200.
- Host Ollama listou 24 modelos via `http://localhost:11434/api/tags`.
- Container Open WebUI acessou `http://host.docker.internal:11434/api/tags` e tambem enxergou 24 modelos.

## [2026-05-02] evidencia | Screenshot de modelos

- Screenshot da lista de modelos no Open WebUI salvo em `raw/screenshots/models-openwebUI.png`.
- Evidencia mostra Open WebUI acessivel em `http://localhost:3000` e modelos locais disponiveis, incluindo `llama3.2:1b` e `qwen2.5:0.5b`.

## [2026-05-02] evidencia | Knowledge base

- Screenshot da Knowledge salvo em `raw/screenshots/knowledge-base-openwebUI.png`.
- Knowledge criada no Open WebUI com nome `TE-251`.
- Descricao visivel: `Knowledge base about 14 CFR Part 25`.
- Arquivo `14_cfr_part_25_2026-04-30.pdf` importado na Knowledge.

## [2026-05-02] verificacao | Parametros RAG Open WebUI

- `/api/config` respondeu com Open WebUI `0.9.2`.
- `/api/v1/knowledge/` e `/api/v1/files/` retornaram `401 Unauthorized` sem token de sessao.
- Chunk size, overlap e embedding/retrieval foram registrados como defaults do Open WebUI nao alterados nesta entrega.
- Melhoria futura registrada: chunking por secao do Part 25 em trilha paralela.

## [2026-05-02] verificacao | Smoke tests modelos

- Smoke tests executados via Ollama API para `qwen2.5:0.5b`, `gemma3:1b` e `llama3.2:1b`.
- Outputs salvos em `raw/benchmark_outputs/SMOKE_*.md`.
- `gemma3:1b` respondeu corretamente a definicao de RAG.
- `qwen2.5:0.5b` e `llama3.2:1b` expandiram a sigla RAG incorretamente, alerta inicial de qualidade para Benchmark A.

## [2026-05-02] execucao | Benchmark A

- Benchmark A executado via Ollama local, sem RAG.
- 15 execucoes geradas: 5 prompts x 3 modelos.
- Outputs salvos em `raw/benchmark_outputs/A_*.md`.
- Latencias e scores preliminares 1-5 preenchidos em `reports/results.csv`.
- Eventos adicionados aos arquivos `memory/*.jsonl`.

## [2026-05-02] execucao | Benchmark B

- Benchmark B executado com recuperacao na colecao vetorial Chroma da Knowledge `TE-251` criada pelo Open WebUI.
- Colecao `bc5ba0cb-5f96-48d1-8b79-8c5c4e75ab4f` possui 1250 chunks.
- Embedding registrado nos metadados: `sentence-transformers/all-MiniLM-L6-v2`.
- 30 execucoes geradas: 10 perguntas x 3 modelos.
- Outputs salvos em `raw/benchmark_outputs/B_*.md` e bruto consolidado em `raw/benchmark_outputs/benchmark_b_results.json`.
- Latencias, scores 1-3 e evidencias recuperadas preenchidos em `reports/results.csv`.
- Eventos adicionados aos arquivos `memory/*.jsonl`.

## [2026-05-02] backlog | Extra section chunking

- Criada estrutura `extra-section-chunking/` como backlog futuro.
- Escopo: chunking por secao do 14 CFR Part 25 usando o PDF local como fonte canonica.
- Restricao: nao substituir a entrega principal nem usar modelos fora dos tres ja configurados.
