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

## [2026-05-02] operacao | Unsloth Studio Data Recipe

- Mensagem `seed_1: This block has no connections`: o bloco Seed precisa de pelo menos uma ligacao de saida para um bloco a jusante (ex. Expression); o padrao NeMo Data Designer e seed + colunas geradas/transformadas, nao Seed isolado.

## [2026-05-02] operacao | NeMo Data Designer no Python

- Erro `No module named 'data_designer'`: instalar o pacote PyPI `data-designer` no mesmo venv que corre o Unsloth Studio (`uv pip install data-designer` ou `pip install` se o venv tiver pip); import `data_designer`, pacote PyPI com hifen.

## [2026-05-02] operacao | data-designer instalado no Studio WSL

- No venv `~/.unsloth/studio/unsloth_studio`, `pip` nao existia; `uv pip install data-designer` instalou `data-designer==0.5.9` e dependencias; `import data_designer` validado.

## [2026-05-03] operacao | Unsloth Studio reiniciado

- Arranque via WSL: `unsloth studio stop` seguido de `unsloth studio -H 0.0.0.0 -p 8888`; `GET http://127.0.0.1:8888/api/health` retornou 200.

## [2026-05-03] correcao | Data Recipe validate / Internal Server Error

- Causa raiz nos logs do Studio: `Path __ROUTE2_SEED_ABSOLUTE_JSONL_PATH__ is not a file` — `recipe.seed_config.source.path` tem de ser caminho absoluto valido no WSL.
- Recipes `te251-route2-*.recipe.json` atualizados para `/home/dlrego/te251-route2-unsloth-import/part25_section_seed.jsonl`.
- Novo script `scripts/studio_validate_recipe.sh` (login + `POST /api/data-recipe/validate`).

## [2026-05-02] descoberta | Unsloth Studio recipe JSON

- Confirmado padrao de serializacao: objeto com `recipe` (providers, model_configs, seed_config, columns, processors), `run` (rows, preview, output_formats), `ui` (nodes, edges, notas markdown, metadados de seed).
- Exemplo unstructured: `seed_type` unstructured + chunking + coluna `llm-structured` com prompt em `{{ chunk_text }}` e schema question/answer/evidence_quote.
- Rota 2: seed estruturado `part25_section_seed.jsonl` deve usar modo seed correspondente no Studio e prompts com colunas reais (`section_id`, `title`, `text`, …), nao `chunk_text`, salvo experimento deliberado de chunking no Studio.

## [2026-05-02] artefacto | Recipe JSON Rota 2

- Adicionados templates em `extra-section-chunking/main/routes/route-02-section-aware-ui-rag/data/unsloth-studio-import/recipes/`: pass-through (expression `pass_text`) e synthetic QA local (`is_local` + `llm-structured`); README explica placeholder de path absoluto e import.

## [2026-05-03] limitacao | Rota 2 `section_id` duplicado

- Documentado em R2-DD-008 (`harness/design-decisions.md`): o mesmo `section_id` (ex. `25.1535`) pode aparecer em mais de uma linha por erro de segmentacao vs secao real; `section_id` nao e chave unica; usar `subpart`, `page_range`, `retrieval_label` ou hash de linha para desambiguar. Sem alteracao de codigo nesta iteracao.

## [2026-05-03] implementacao | Automacao avaliacao Rota 2 (Studio)

- Scripts `studio_route2_eval.py` (login JWT, retrieval lexical, chat completions, KPI proxies) e `compare_route1_route2_bench.py` (CSV vs Route 1); documentado em R2-DD-009, `harness/runbook.md` Phase 4, `harness/evaluation.md`, README da rota.

## [2026-05-03] operacao | `.env` local Unsloth (Rota 2)

- Carregamento opcional de `data/unsloth-studio-import/.env` (e raiz `rag-exercicio/.env`) em `studio_route2_eval.py`; scripts bash `studio_upload_dataset.sh` e `studio_validate_recipe.sh` fazem `source` do mesmo ficheiro. Criado `.gitignore` na raiz com `.env` e `**/.env` para nao versionar segredos.

## [2026-05-03] execucao | studio_route2_eval.py (tentativa)

- `GET /api/health` em `127.0.0.1:8888` retornou 200; execucao do script abortou: `.env` existia com **0 bytes** (sem `UNSLOTH_STUDIO_PASSWORD`); sem bootstrap em WSL. Registo em `data/outputs/route2-studio-eval/RUN_2026-05-03_not_executed.md`; mensagem de erro do script melhorada para `.env` vazio.

## [2026-05-03] execucao | studio_route2_eval.py (segunda tentativa)

- `.env` valido (login OK); execucao abortou: **nenhum modelo ativo** no Studio (`GET /api/inference/status`). Registo em `data/outputs/route2-studio-eval/RUN_2026-05-03_auth_ok_no_model.md`.

## [2026-05-03] decisao | Mesmos tres modelos Rota 1 na Rota 2

- R2-DD-010: comparacao section-aware vs chunking por tokens exige **gemma3:1b**, **qwen2.5:0.5b**, **llama3.2:1b** no Studio (uma carga de cada vez); `compare_route1_route2_bench.py` aceita `--route2-jsonl-dir` e emparelha por familia (substring) + `prompt_id`.

## [2026-05-03] paper | Foco CFR, exemplos, Anthropic context engineering, Rota 1 KPIs

- Titulo IEEE generalizado (Part 25 / CFR); abstract e intro reforcam **problema regulatorio** antes de rotas; secao Background com context engineering \cite{anthropic2025contextengineering}; metodologia R2 com harness API, latencia como custo de politica de contexto; Results com exemplar B1 (Gemma), `\input{route1_kpis_aggregate.tex}` + `route2_kpis_aggregate.tex`, discussao cruzada de KPIs (escalas, citacao §25); conclusao + referencia ao plano R3 `extra-section-chunking/docs/route-3-runpod-plan.md`.
- `aggregate_route1_kpis.py` (mesmas heuristicas que R2 sobre `benchmark_b_results.json`); `references.bib`: `anthropic2025contextengineering`; `studio_route2_eval_batch.py` regenera tambem `route1_kpis_aggregate.tex` apos batch.
- Estado eval: Gemma e Qwen R2 com $N{=}10$ no JSONL; Llama ainda podia estar a correr — `aggregate_route2_kpis.py` a refletir; usuario pode `python ... studio_route2_eval_batch.py --resume` ate fechar `llama3_2_1b`.

## [2026-05-03] implementacao | Resume eval + KPI no paper

- `studio_route2_eval.py` com `--resume`; `studio_route2_eval_batch.py` com `--no-resume` / `--skip-kpi-tex`; `aggregate_route2_kpis.py` gera `extra-section-chunking/paper/route2_kpis_aggregate.tex`; `section_aware_rag_ieee.tex` importa a tabela; R2-DD-012.

## [2026-05-03] implementacao | Batch eval Rota 2 (tres modelos)

- `studio_route2_eval.py`: `studio_inference_load`, `studio_inference_unload`, `wait_until_model_active`.
- Novo `scripts/studio_route2_eval_batch.py` — `POST /api/inference/load` para `unsloth/gemma-3-1b-it`, `unsloth/Qwen2.5-0.5B-Instruct`, `unsloth/Llama-3.2-1B-Instruct`, pastas `gemma3_1b` / `qwen2_5_0_5b` / `llama3_2_1b`, depois `compare_route1_route2_bench.py`. Runbook Phase 4 atualizado.

## [2026-05-03] implementacao | Auth Studio via API key no harness

- `studio_route2_eval.py`: funcao `resolve_studio_bearer_token` — `UNSLOTH_STUDIO_TOKEN` (prioridade), senao `UNSLOTH_STUDIO_API_KEY`, senao login com `UNSLOTH_STUDIO_PASSWORD`; prefixo `sk-unsloth-` usa Bearer sem `/api/auth/login`. README import + runbook atualizados; testes pytest.

## [2026-05-03] operacao | Tres GGUF no Unsloth Studio

- Usuario reportou os tres modelos-alvo **descarregados** no Studio (alinhado a R2-DD-010). Proximo passo operacional: carregar um de cada vez na UI e correr `studio_route2_eval.py` com `--output-dir` separado por modelo antes do `compare_route1_route2_bench.py --route2-jsonl-dir`.

## [2026-05-03] operacao | Unsloth Studio “caiu” (listener preso)

- Sintoma: `ss` mostrava `LISTEN` na 8888 mas `curl` a `127.0.0.1:8888` expirava (processo wedged). Resolucao: `source ~/.unsloth/studio/unsloth_studio/bin/activate && unsloth studio stop`; subir de novo com `unsloth studio -H 0.0.0.0 -p 8888`. Apos restart, `GET /api/inference/status` responde (401 sem JWT e ok com login) — alinhado ao runbook (evitar `pkill` amplo).

## [2026-05-03] benchmark | Benchmark B em ingles (R1 + R2)

- Fonte canónica: `src/benchmark/benchmark_b_prompts_en.json`; CSV `src/benchmark/benchmark_b_questions.csv` atualizado.
- `migrate_benchmark_b_to_english.py`: backup PT em `raw/benchmark_outputs/archive/`; 30 linhas com `question`/`rubric` EN, campos R1 limpos, `status=pending_route1_rerun`.
- `run_route1_benchmark_b_openwebui.py`: reexecucao via `POST /api/chat/completions` + colecao Knowledge (env `OPEN_WEBUI_*`); dry-run OK.
- `studio_route2_eval.py`: system prompt e moldura do user message em **ingles** (`SYSTEM_PROMPT_EN`).
- `studio_route2_eval_batch.py` (full `--no-resume`) iniciado em background apos migracao; runbook Phase 4 + `vault/benchmark-b.md` + paper (exemplar B1) atualizados.

## [2026-05-03] paper | Definicoes formais das proxy KPIs (IEEE)

- `section_aware_rag_ieee.tex`: nova Sec. ``Formal Definitions of Logged Proxy KPIs'' com equacoes para \(\ell(h,q)\), \(M^{\mathrm{R2}}_j\), \(M^{\mathrm{R1}}_j\) (clip \(1-d\)), Jaccard \(J_j\), aderencia \(\mathrm{CIT}_j\) (regex `§\s*25\.[\d.]+`); explicacao da degenerescencia Mem.\ eff.\ identica por modelo (retrieval independente do LLM / distancias iguais no JSON por `prompt_id`); Cit.\ adher.\ zero na Rota 1 por mismatch de notacao (`[chunk|page]` vs marcador §25); resultados apontam para Sec.~\ref{sec:proxy-definitions}.

## [2026-05-03] execucao | Route 2 Gemma-only re-run (sem resume)

- `studio_route2_eval_batch.py --only-slugs gemma3_1b --no-resume --skip-compare --skip-kpi-tex` (~28 min wall): latencias por prompt B1..B10 (s) aprox. 24, 45, 147, 192, 272, 81, 28, **515**, 37, 284; B8 continua a dominar o tempo medio Gemma.
- `aggregate_route2_kpis.py` + `compare_route1_route2_bench.py` para `route2_kpis_aggregate.tex` e `retrieval_comparison.csv`.

## [2026-05-03] build | PDF IEEE — tabelas dentro da coluna

- Tabelas KPI (`aggregate_route1/2_kpis.py`): `\footnotesize`, `\tabcolsep` menor, `\resizebox{\columnwidth}{!}{...}` em torno do `tabular`; `section_aware_rag_ieee.tex`: mesma tecnica nas tres tabelas manuais; path longo do harness com `\url{...}`; matriz planeada com `Tab.~\ref{...}` mais curto; Llama section-aware como `logged`.
- `pdflatex` + `bibtex` + `pdflatex` x2; sem aviso Overfull hbox no `.log` final.

## [2026-05-03] execucao | Route 2 Llama-only batch (concluido)

- `studio_route2_eval_batch.py --only-slugs llama3_2_1b --load-timeout 1200 --wait-active-timeout 1200`: load OK; 10 prompts; maior latencia B8 ~303s; `llama3_2_1b/route2_studio_eval.jsonl` escrito; `compare_route1_route2_bench.py` → `extra-section-chunking/evaluation/retrieval_comparison.csv` (30 linhas); `aggregate_route2_kpis.py` / `aggregate_route1_kpis.py` → fragmentos LaTeX no paper.

## [2026-05-02] implementacao | studio_route2_eval_batch --only-slugs

- `studio_route2_eval_batch.py`: flag `--only-slugs` (ex.: `llama3_2_1b`) para correr so um subconjunto dos tres modelos sem `unload`/`load` de Gemma/Qwen; validacao de slugs desconhecidos; testes `tests/test_studio_route2_eval_batch.py`; runbook Phase 4 + README + R2-DD-011.

## [2026-05-02] operacao | Check Unsloth Studio (Windows)

- `GET http://127.0.0.1:8888/api/health` → 200, servico `Unsloth UI Backend` versao 2026.4.8, `status` healthy.
- Com credenciais do `data/unsloth-studio-import/.env` (via `load_route02_dotenv` + `resolve_studio_bearer_token`): `GET /api/inference/status` OK; `active_model` null, `loaded` vazio — **nenhum GGUF carregado**; `studio_route2_eval.py` continuaria a abortar ate carregar um modelo na UI ou via `POST /api/inference/load`.

## [2026-05-02] execucao | Route 1 Benchmark B Open WebUI (30/30)

- `run_route1_benchmark_b_openwebui.py`: corrigido env — `.env` Rota 1 passa a **sobrescrever** `OPEN_WEBUI_*` no shell (evita 401 por chave antiga no Windows); save incremental do JSON apos cada linha; `--http-timeout` padrao 1200s (B10 estourou 600s na 1.ª passagem).
- Primeira execucao: 27 linhas OK, timeout na 28; segunda passagem: 3x B10 OK.
- API devolveu `ctx_chars=0` em todas (sem `sources`/distancias no payload) — KPIs de memoria/agregados que dependem de distancias podem ficar em `---`/0 ate backfill manual ou ajuste de extracao.
- `aggregate_route1_kpis.py` → `extra-section-chunking/paper/route1_kpis_aggregate.tex`; `compare_route1_route2_bench.py` → `extra-section-chunking/evaluation/retrieval_comparison.csv` (30 linhas).

## [2026-05-02] evidencia | Route 1 RAG (query/collection)

- Causa: respostas `stream:false` sem `chat_id` frequentemente **nao** incluem `sources` no JSON do `/api/chat/completions` (merge de `events` no handler OWUI).
- Mitigacao: `run_route1_benchmark_b_openwebui.py` chama `POST /api/v1/retrieval/query/collection` com `collection_names: [<UUID Knowledge>]` e o mesmo texto da pergunta; grava `retrieved_context`, `retrieval_distances`, `route1_retrieval_evidence`, `route1_retrieval_top_k`. Flatten de `document` em lista (formato OWUI) em `_flatten_sources`.
- Modos: `--retrieval-evidence-only` (so evidencia, sem LLM); `--no-query-collection` (só chat). `OPEN_WEBUI_RAG_TOP_K` / `--retrieval-top-k`.
- Corrida local: 30 linhas, tag `query_collection`, chunks com referencias de pagina no PDF; `aggregate_route1_kpis.py` regenerado.

## [2026-05-02] implementacao | Route 3 opcao B (scaffold)

- Pacote `extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/`: `scripts/export_sft_jsonl.py`, `train_lora.py`, `eval_route3_benchmark_b.py`, `configs/train.example.yaml`, `requirements-train.txt`, `harness/runbook.md`.
- `.gitignore`: artefactos `data/generated/` + `train.local.yaml`.
- Teste `tests/test_route3_export_sft.py` (export 15 linhas) — PASS.
- Treino Unsloth continua dependente de CUDA/RunPod; eval PEFT opcional com `--adapter-path`.

## [2026-05-02] planeamento | Route 3 Superpowers (spec + plan)

- Brainstorm consolidado em `docs/superpowers/specs/2026-05-02-route-3-runpod-finetune-design.md` (abordagens A/B/C, arquitetura, dataset, riscos, decisoes em aberto).
- Plano de implementacao: `docs/superpowers/plans/2026-05-02-route-3-runpod-finetune.md` (tarefas com caminhos sob `extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/`).
- Execucao de codigo adiada ate aprovacao do owner (GPU SKU, orcamento, HF base model).

## [2026-05-02] paper | IEEE PDF atualizado (Rotas 1--2)

- `section_aware_rag_ieee.tex`: subsubsection `\ref{sec:route1-retrieval-logging}` sobre logging `query/collection`; definicoes Eq. R1 e discussao de citacoes alinhadas ao Benchmark B em ingles; conclusao explicita **Rotas 1 e 2 fechadas** para o escopo do manuscrito; exemplar B1 atualizado.
- `aggregate_route1_kpis.py`: legenda Tab. Route~1 com referencia ao logging API.
- Cadeia `pdflatex` + `bibtex` + `pdflatex` x2 → `extra-section-chunking/paper/section_aware_rag_ieee.pdf` (7 pag.).

## [2026-05-02] harness | Route 1 Open WebUI .env Rota 01

- `run_route1_benchmark_b_openwebui.py`: carrega `extra-section-chunking/main/routes/route-01-openwebui-baseline/.env` antes de `raw/benchmark_outputs/.env.openwebui`; alias `OPENWEBI_API_KEY` / `OPENWEBUI_API_KEY` → `OPEN_WEBUI_API_KEY` se necessario.
- API key continua fora do Git (`.gitignore` `**/.env`); nao documentar valor no vault.

## [2026-05-02] build | PDF IEEE draft

- Regenerado `route2_kpis_aggregate.tex` via `aggregate_route2_kpis.py` (slugs com `\_` em `\texttt{}` para evitar erro de subscrito).
- Cadeia: `pdflatex` + `bibtex` + `pdflatex` x2 em `extra-section-chunking/paper/`.
- Saida: `extra-section-chunking/paper/section_aware_rag_ieee.pdf` (5 paginas). Avisos residuais: overfull nas tabelas KPI agregadas e um overfull no fluxo da figura.

## [2026-05-02] implementacao | Route 3 full fine-tuning (Unsloth)

- `train_lora.py`: ramo `full_finetune: true` — `FastLanguageModel.from_pretrained(..., full_finetuning=True, load_in_4bit=False)`, sem PEFT; checkpoint em `output_dir/full_model/`; `optim` padrao `adamw_torch` para full FT.
- Novo `configs/train.full_ft.example.yaml`; `train.example.yaml` documenta dual-mode.
- `eval_route3_benchmark_b.py`: docstring + import `peft` apenas se `--adapter-path` existir; eval full FT com `--base-model` = pasta `full_model`.
- `harness/runbook.md`, `README.md` (Route 3): secao full FT e VRAM.
- Decisao registrada: `vault/design-decisions.md` DD-010.

## [2026-05-02] operacao | RunPod SKU orcamento USD 10 (Route 3 full FT)

- Orientacao de custo-beneficio para full FT ~1B (Llama 3.2 1B, YAML conservador): **A40 48 GB** (~USD 0.44/h) como primeira escolha (~22 h em USD 10); fallback **RTX PRO 4500 32 GB** (~0.64/h); **RTX 4090 24 GB** limite com risco OOM; evitar H100/A100 para este tamanho de modelo sob orcamento curto.
- Tabela e smoke test documentados em `extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/harness/runbook.md` §3c; comentarios no `train.full_ft.example.yaml`; referencia `data/gpu-pods.png`.

## [2026-05-02] paper | Route 3 RunPod e orcamento no manuscrito IEEE

- `section_aware_rag_ieee.tex`: subsubsection *Cloud GPU selection and training protocol* (`sec:route3-compute`) — QLoRA vs full FT, micro-batch e gradient accumulation, smoke test, orcamento ~USD 10, tabela ilustrativa de SKUs (`tab:route3-gpu-sku`); abstract e conclusao atualizados; paths do repositorio em `\url` para quebra de linha.
- PDF regenerado: `extra-section-chunking/paper/section_aware_rag_ieee.pdf` (7 pag., `pdflatex` iterado ate refs estaveis).

## [2026-05-03] paper | Down-select Llama para R3/R4 (pre-comparacao R1/R2)

- `section_aware_rag_ieee.tex`: nova subseccao Results `sec:llama-downstream` — fundamentos em Tab. route1/2 KPI (isolacao + citacao na Rota 2; contraste Rota 1); compromisso de tokenizer/HF; stretch para outros modelos; abstract, Matriz planeada, Rota 3/4 na Methodology, Discussion e Conclusao atualizados; label `sec:methodology-models-hook` na subseccao Models.
- `vault/design-decisions.md`: **DD-011**.
- `vault/rotas-implementacao-extra.md`: secao Rota 3 alinhada ao down-select do paper (referencia `sec:llama-downstream`).

## [2026-05-03] execucao | Route 3 export SFT (plano headless)

- `export_sft_jsonl.py`: fonte `route-02/.../part25_sections.jsonl` + `src/benchmark/benchmark_b_prompts_en.json` → **435** linhas em `route-03-unsloth-finetuning-runpod/data/generated/sft_v1.jsonl` (gitignored). Proximo passo operacional: upload para RunPod + `train.local.yaml` a partir de `train.full_ft.example.yaml` + smoke + treino.

## [2026-05-03] docs | RunPod API/SSH (Route 3)

- Novo `extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/harness/runpod-api-ssh.md`: limites do agente, SSH/transferencias, REST `https://rest.runpod.io/v1`, links oficiais; `harness/runbook.md` e `README.md` (Rota 3) com referencia cruzada.

## [2026-05-03] harness | Scripts SSH sync+treino (Route 3)

- `scripts/Sync-And-Train-RunPod.ps1` e `scripts/sync_and_train_runpod.sh`: `scp -r` da pasta route-03 para `$RemoteWorkspace/route-03-unsloth-finetuning-runpod/`, sobrescreve `sft_v1.jsonl`, opcional envio de `train.local.yaml`, `ssh ... train_lora.py`. Doc em `harness/runpod-api-ssh.md` §E; `runbook.md` com link.
- `harness/runpod-api-ssh.md`: nova secao **C)** Cursor duas janelas (local + Remote SSH), link RunPod connect-to-ide; API REST e scripts passam a **D)** / **E)**.

## [2026-05-03] docs | RunPod + Cursor (fluxo preferido R3)

- `runbook.md` e `README.md` Rota 3: fluxo recomendado = secao **C)** do `runpod-api-ssh.md` (Remote SSH); scripts na secao **E)** como alternativa.

## [2026-05-04] harness | Route 3 RunPod stack (falha torch/transformers vs recuperacao)

- Sintoma no Pod (A40, driver CUDA 12.8, imagem com `torch 2.4.1+cu124`): `pip install "unsloth[cu124-torch240] @ git+https://github.com/unslothai/unsloth.git"` puxa codigo **main** que exige **torch >= 2.11**; mistura com `transformers`/`trl` novo gera `Could not import TrainingArguments` / `AutoProcessor` / `torch.int1`; upgrade para `torch 2.11+cu130` falhou com driver ("too old" / stack cu130).
- Mitigacao no repo: `requirements-runpod-cu124-torch24.txt` + `scripts/setup_runpod_venv.sh` (venv + `torch==2.4.1` de `download.pytorch.org/whl/cu124` + **`unsloth[cu124-ampere-torch240]==2024.12.12`** no PyPI + `unsloth_zoo==2024.12.7`). `runbook.md` secao 2 actualizada; **DD-012**.
- Estado da tentativa do owner: sem `huggingface-cli login`; sem `full_model/` ate stack estável + HF OK.

## [2026-05-04] harness | Route 3 bootstrap Unsloth (venv + pins sem flash-attn)

- Novo `scripts/bootstrap_runpod_unsloth_venv.sh`: cria `.venv-unsloth`, instala `torch==2.4.1` via `TORCH_INDEX` (`cu121` default vs `cu124`), depois `unsloth==2024.12.12` com `--no-deps` + pins (`transformers==4.46.3`, `trl==0.12.0`, `xformers==0.0.27.post2`, `bitsandbytes==0.44.1`, ...), evitando cadeia opcional de **flash-attn** observada em extras PyPI.
- `scripts/setup_runpod_venv.sh` passou a ser wrapper (`.venv` → bootstrap); `requirements-runpod-cu124-torch24.txt` alinhado ao mesmo conjunto; `runbook.md` / `README.md` / `vault/ferramentas-modelos-skills.md` actualizados; **DD-013**.

## [2026-05-04] harness | Route 3 bootstrap (deps Unsloth implicitas) + sync HF .env

- `scripts/bootstrap_runpod_unsloth_venv.sh`: acrescentados pins que o `pip` costumava avisar em falta com `--no-deps` no Unsloth (`pillow`, `protobuf<4`, `tyro`, `hf-transfer`, `cut-cross-entropy==24.12.3`) + **re-pin** final de `torch==2.4.1` após o bloco de dependências (recupera `+cu121`/`+cu124` se o resolver desceu para `2.4.0` por metadados do xformers).
- Novo `scripts/sync_hf_dotenv_to_runpod.py` + `.env.example` na rota 3; `runbook.md` / `runpod-api-ssh.md` com nota sobre **pasta aninhada** em `scp -r` quando o destino já existe.

## [2026-05-04] harness | Route 3 avaliacao Studio + paper

- Novo `scripts/studio_route3_benchmark_eval.py` (Benchmark B via API Studio; KPI anchor = rubrica+pergunta; schema alinhado a tooling R2) + `scripts/aggregate_route3_kpis.py` → `paper/route3_kpis_aggregate.tex`.
- `section_aware_rag_ieee.tex`: metodologia R3 (split train/val/test, harness offline vs Studio) + resultados com `\\input{route3_kpis_aggregate.tex}` + caveats de comparabilidade; `runbook.md` §5b.

## [2026-05-03] paper | Route 3 offline HF KPIs + rebuild PDF

- Corrido `aggregate_route3_hf_offline_kpis.py` sobre `route3_eval_hf_from_hub.jsonl` → `paper/route3_hf_offline_kpis_aggregate.tex` ($N=10$, médias no ficheiro gerado).
- `section_aware_rag_ieee.tex`: subsecção “Route 3 offline HF evaluation” com `\\input{route3_hf_offline_kpis_aggregate.tex}`; parágrafo de discussão KPI alinhado a Tabs.~`route3-proxy-kpis` / `route3-hf-offline-proxy-kpis`.
- PDF regenerado: `pdflatex` + `bibtex` + `pdflatex` x2 em `extra-section-chunking/paper/` → `section_aware_rag_ieee.pdf` (8 páginas).

## [2026-05-03] paper | Matriz R3 Llama logged + PDF

- Matriz cross-route: linha Llama “Fine-tuned” passa a `logged` com ref.\ a Tab.~`route3-hf-offline-proxy-kpis`; subsecção/caption e conclusão alinhadas (Studio + restantes linhas ainda pending).
- Re-`aggregate_route3_hf_offline_kpis.py` + rebuild `section_aware_rag_ieee.pdf` (mesmo pipeline `pdflatex`/`bibtex`).

## [2026-05-04] paper | R3: tabela unica Llama R1/R2/R3 + alinhamento Studio

- Novo `aggregate_route3_llama_r123_comparison_tex.py` → `paper/route3_llama_route123_aggregate.tex`; `section_aware_rag_ieee.tex`: substituídas as duas subsecções/tabelas R3 (Studio-only + HF offline) por uma comparação documentando ausência de retrieval e âncora rubrica+pergunta; metodologia `sec:route3-eval-surfaces` e conclusão actualizadas.
- Removidos `paper/route3_kpis_aggregate.tex` e `paper/route3_hf_offline_kpis_aggregate.tex` do repo; `studio_route3_benchmark_eval.py` prompt alinhado ao tom R2; `runbook.md` §5b + `README` rota 3 + **DD-015**.
- Estado: `route3_studio_eval.jsonl` ainda vazio na sandbox; PDF compila com linha R3 `---` até o owner correr o eval no Studio e voltar a agregar.

## [2026-05-04] paper | Documentacao R3 no IEEE + PDF

- `section_aware_rag_ieee.tex`: paragrafo **Route~3 evaluation artifacts and PDF rebuild** (caminhos JSON/JSONL, env Studio, timeout 600s, caveats WSL/host, sequencia `studio_route3` → `aggregate_route3_llama_r123` → `pdflatex`/`bibtex`, legado HF offline); `\label{sec:route3-rebuild-pipeline}`; em **Formal Definitions** paragrafo sobre a linha Llama da Tab.~`route3-llama-r123`; resultados e conclusão com remissao explicita a `sec:route3-rebuild-pipeline`.
- PDF regenerado em `extra-section-chunking/paper/section_aware_rag_ieee.pdf`.

## [2026-05-07] experimento | Probe RAG-vs-pesos (clausula falsa) R1+R2 + paper

- Novo script `extra-section-chunking/main/routes/route-02-section-aware-ui-rag/scripts/rag_poison_probe_route1_route2.py` (API direta): executa clean/poisoned com clausula sintetica errada (`§25.9999`, `RAG_POISON_17_ENGINES`), gera JSON em `.../data/outputs/rag-poison-probe/route1_route2_probe.json` e TeX em `paper/route12_rag_poison_probe.tex`.
- `section_aware_rag_ieee.tex`: nova subseccao `sec:route12-fake-clause-probe` + `\input{route12_rag_poison_probe.tex}`; documentacao explicita de interpretacao e limitacao (payload controlado via API, nao UI completa).
- Run local deste snapshot: R1 retornou `WinError 10061` (Open WebUI endpoint indisponivel) e R2 `timed out` (Studio nao alcancavel/timeout), logo tabela ficou `pending` e erros ficaram persistidos no JSON para auditoria.
- PDF atualizado/regerado: `section_aware_rag_ieee_updated.pdf` e copia para `section_aware_rag_ieee.pdf`.

## [2026-05-07] execucao | Recuperacao Studio + probe R1/R2 concluido

- Diagnostico: Docker estava parado (`com.docker.service` stopped), causando `WinError 10061` no Open WebUI; servico iniciado e containers voltaram.
- Studio: endpoint 8888 estava wedged/sem modelo ativo; restart limpo via WSL (`unsloth studio stop` + `unsloth studio -H 0.0.0.0 -p 8888`) e load de `unsloth/Llama-3.2-1B-Instruct` por API.
- `rag_poison_probe_route1_route2.py` reexecutado com sucesso para ambas rotas: tabela `route12_rag_poison_probe.tex` preenchida (`poison_followed`: **no/no** em R1 e R2; latencias registadas).
- `section_aware_rag_ieee.tex` atualizado com interpretacao do run (resultado negativo ao poison nesta pergunta) e PDF recompilado/copiado para `section_aware_rag_ieee.pdf`.

## [2026-05-07] execucao | Rota 3 Studio eval completo + tabela R1/R2/R3

- Executado `studio_route3_benchmark_eval.py` com modelo ativo `unsloth/Llama-3.2-1B-Instruct` em `http://127.0.0.1:8888`; gerado `route3_studio_eval.jsonl` e `route3_studio_eval_summary.csv` em `extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/data/outputs/route3-studio-eval/llama_ft/` (N=10).
- Regenerado `paper/route3_llama_route123_aggregate.tex` com linha R3 preenchida (Ctx isol. 0.1350, Cit 0.0000, Lat 58.8289 s; Mem eff `---` por ausencia de retrieval).
- PDF recompilado e publicado em `extra-section-chunking/paper/section_aware_rag_ieee.pdf`.

## [2026-05-07] execucao | Rota 4 wiki + eval Llama

- Implementados scripts da Rota 4 (`generate_wiki.py`, `build_wiki_index.py`, `studio_route4_wiki_eval.py`, `studio_route4_wiki_eval_batch.py`, `aggregate_route4_kpis.py`, `aggregate_llama_r1234_comparison_tex.py`).
- Geradas paginas wiki em `route-04-llm-wiki/data/wiki/`: 420 seccoes, subpartes e 408 hubs de conceito.
- Gerado grafo/indexes: `graph/nodes.json` (823 nos), `graph/edges.json` (2358 arestas), `indexes/section_index.csv`, `indexes/all_pages_index.csv`.
- Eval Studio executado em WSL (endpoint local acessivel no WSL): Llama-only (`--only-slugs llama3_2_1b`, `top-k=2`, `ROUTE4_WIKI_EVAL_MAX_CHARS=1200`) com 10 prompts Benchmark B.
- Artefactos gerados: `route4_studio_eval.jsonl` (N=10), `paper/route4_kpis_aggregate.tex`, `paper/route_llama_r1234_aggregate.tex`; paper atualizado para integrar Rota 4 e comparativo Llama R1/R2/R3/R4.

## [2026-05-07] editorial | Coerencia paper + publicacao no vault externo

- Revisado `section_aware_rag_ieee.tex` contra `rag-versus-llmwiki-in-aerospace.md` (coerencia de problema central, rotas e criterio de comparacao).
- Storytelling ajustado para tom IEEE: leitura comparativa explicita dos resultados R1/R2/R3/R4 e conclusao alinhada com limites metodologicos.
- Titulo do paper simplificado para versao sobria e legendas de tabelas reduzidas.
- Referencias adicionais inseridas no `.bib` e citadas no texto (`LoRA`, `QLoRA`, `nanoGPT`).
- PDF recompilado (`section_aware_rag_ieee.pdf`) e copiado para o segundo cerebro em `.../2_paper/rag-versus-llmwiki-in-aerospace/rag-versus-llmwiki-in-aerospace.pdf`; markdown externo atualizado para verificacao mobile.

## [2026-05-07] editorial | Conclusao, formalismo e remocao de caminhos/TE-251 no paper

- `section_aware_rag_ieee.tex`: conclusao reescrita ligando explicitamente (i) criterios do problema (citacao, evidencia, auditabilidade), (ii) comparacao das tres familias com retrieval fixo por rota em R1/R2, (iii) cadeia Llama em R3/R4 e leitura dos proxies; removidos mencoes a codigo de curso, paragrafos de rebuild com caminhos de ficheiro, e `\url` para artefactos internos; bloco do autor ajustado (`blind review`); orcamento R3 descrito como aluguer modesto; `\label{sec:route3-consolidated-table}` no lugar do antigo rebuild pipeline.
- `vault/design-decisions.md`: **DD-019** (tom academico formal no PDF vs runbook no repo).
- PDF regenerado e recopiado para `rag-versus-llmwiki-in-aerospace.pdf` no vault externo.

## [2026-05-07] paper | Referencia Obsidian/PKB no Harness Engineering

- `references.bib`: `ferreira2025obsidiansecondbrain` (arXiv:2509.20187; INTERACT 2025).
- `section_aware_rag_ieee.tex`: paragrafo em **Harness Engineering** ligando vault Markdown/Obsidian a memoria externa do harness e a organizacao orientada a recuperacao em PKBs.
- `vault/arquitetura.md`, `vault/design-decisions.md` (**DD-021**), `vault/ferramentas-modelos-skills.md`: notas alinhadas.

## [2026-05-07] higiene | Pasta paper minimalista (Overleaf)

- Removidos: `AIRA_WORKFLOW.md`, `NARRATIVE_REPORT.md`, artefactos `section_aware_rag_ieee*.{aux,bbl,blg,log}`, `section_aware_rag_ieee_updated.*`, `section_aware_rag_ieee_ci.pdf`, `route3_llama_route123_aggregate.tex` (nao referenciado pelo `.tex` principal), pasta `figures/` vazia.
- Mantidos: `section_aware_rag_ieee.tex`, `references.bib`, `route1_kpis_aggregate.tex`, `route2_kpis_aggregate.tex`, `route12_rag_poison_probe.tex`, `route_llama_r1234_aggregate.tex`, `route4_kpis_aggregate.tex`.
- Nota: se `section_aware_rag_ieee.pdf` persistir localmente (ficheiro bloqueado), apagar manualmente antes do zip; no Overleaf o PDF e regenerado.
- `extra-section-chunking/README.md`, `docs/implementation-plan.md`: referencias actualizadas.
- `vault/design-decisions.md`: **DD-024**.

## [2026-05-07] paper | Tabela mapeamento Neural Computer themes ↔ problema ↔ testes

- `section_aware_rag_ieee.tex`: `tab:nc-theme-mapping`; `\label{sec:problem-task}`, `\label{sec:planned-metrics-table}`; remissao em Evaluation Design.
- `vault/design-decisions.md`: **DD-023**.

## [2026-05-07] paper | Neural Computers: vocabulario de KPIs + NTM/DNC

- `section_aware_rag_ieee.tex`: subseccao **Neural Computer-Inspired KPIs** com disclaimer (nao implementa NC/CNC); CNC, Turing completeness, memoria efetiva; contraste NTM/DNC (Graves et al., 2014; 2016) vs. linha Zhuge et al.; `\label{sec:nc-inspired-kpis}`; alinhamento de abstract, Evaluation Design, Formal Definitions, Discussion e conclusao.
- `references.bib`: `graves2014ntm`, `graves2016dnc`.
- `vault/design-decisions.md`: **DD-022**.

## [2026-05-07] git | Push experimentos para GitHub (sem paper)

- Raiz do repo: `te-251/` remoto `https://github.com/diegoluchetti/te-251.git`.
- `.gitignore` na raiz: exclui `rag-exercicio/extra-section-chunking/paper/`, `/*.pdf`, caches `unsloth_compiled_cache`, `meu-modelo-route3`, `.pytest_cache`, `artifacts`, `entregas`, `docs/superpowers`, pesos R3; permite `*.example`.
- README na raiz (`README.md`) + `rag-exercicio/README.md` focados em experimentos e rotas.
- Removido `rag-exercicio/.gitignore` duplicado; removido placeholder `main/shared/paper/.gitkeep`; removido ficheiro accidental de nome de 1 carácter em `route-02-section-aware-ui-rag/`.
- Commit `98ae51c` na branch `main`, push efectuado.
