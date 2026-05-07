# Ferramentas, Modelos E Skills

## Agente De Desenvolvimento

| Item | Descricao | Uso neste projeto |
|---|---|---|
| Cursor Agent | Ambiente agentico no Cursor IDE | Planejamento, scaffold, documentacao e apoio tecnico |
| Modelo do agente | GPT-5.5 | Execucao deste prompt e organizacao do projeto |
| Caveman skill | Comunicacao ultra-concisa | Respostas curtas ao usuario durante desenvolvimento |
| Superpowers: using-superpowers | Roteamento de skills | Disciplina de processo |
| Superpowers: brainstorming | Exploracao e desenho antes de implementar | Definicao do scaffold e abordagem |
| Superpowers: writing-plans | Plano estruturado | Criacao do plano aprovado |
| Superpowers: executing-plans | Execucao do plano | Implementacao do scaffold |
| AIRA/ARIS | Workflow Markdown-first para pesquisa, escrita de paper, revisao e auditoria | Apoio metodologico para o paper IEEE da trilha extra |

## Stack Tecnica Planejada

| Ferramenta | Papel | Status |
|---|---|---|
| Open WebUI | UI local, chat, Knowledge/RAG | A instalar/configurar |
| Docker | Container runtime para Open WebUI | Verificado: 29.2.0 |
| Ollama | Runtime local de modelos | Verificado: 0.21.0 |
| Stirling PDF | Ferramentas locais para manipular, validar, comprimir, dividir, unir e aplicar OCR em PDFs | Adicionado como apoio para entrega/futuro backlog |
| Unsloth Studio (Rota 2) | `studio_route2_eval.py` + `compare_route1_route2_bench.py` | Chat API + retrieval lexical por secao; comparar com `benchmark_b_results.json` |
| Obsidian | Vault Markdown ligado (ePKB); estudo IHC (Ferreira et al., INTERACT 2025; arXiv:2509.20187) sobre ``second brains'' em Obsidian apoia o vault como memoria externa auditavel do harness | Leitura humana; superficie de contexto para agentes quando exposta por politicas de ferramenta |
| Git/GitHub | Versionamento e entrega | A inicializar/configurar |

## Modelos De Benchmark

| Modelo | Limite | Funcao | Status |
|---|---:|---|---|
| Qwen2.5 0.5B Instruct (`qwen2.5:0.5b`) | <=1B | Baseline leve | Disponivel e baixado localmente |
| Gemma 3 1B IT (`gemma3:1b`) | <=1B | Modelo no teto permitido | Disponivel e baixado localmente |
| Llama 3.2 1B Instruct (`llama3.2:1b`) | <=1B | Baseline popular 1B | Disponivel e baixado localmente |

## Comandos De Execucao

```powershell
ollama run qwen2.5:0.5b
ollama run gemma3:1b
ollama run llama3.2:1b
```

Open WebUI recomendado via Docker com Ollama no host:

```powershell
docker run -d -p 3000:8080 `
  --add-host=host.docker.internal:host-gateway `
  -v open-webui:/app/backend/data `
  --name open-webui `
  --restart always `
  ghcr.io/open-webui/open-webui:main
```

Stirling PDF local, em porta separada porque `8080` ja estava ocupada no ambiente:

```powershell
docker run -d -p 8081:8080 `
  --name stirling-pdf `
  --restart unless-stopped `
  docker.stirlingpdf.com/stirlingtools/stirling-pdf
```

Uso previsto: conferir PDF final, comprimir artefatos gerados, dividir/unir anexos e avaliar OCR/extracao em uma trilha futura sem enviar documentos a servicos externos.

## Route 3 (RunPod / Unsloth headless)

- Stack reprodutível no Pod: `scripts/bootstrap_runpod_unsloth_venv.sh` (venv `.venv-unsloth`, Torch 2.4.1, Unsloth **2024.12.12** PyPI com `--no-deps` + pins explícitos); `requirements-runpod-cu124-torch24.txt` como referência; wrapper legado `scripts/setup_runpod_venv.sh`. **Não** instalar Unsloth de `git+https://github.com/unslothai/unsloth.git` sem tag (main → torch ≥ 2.11).
- Sync opcional de token HF: `scripts/sync_hf_dotenv_to_runpod.py` + `.env.example` na rota 3 (nunca commitar `.env` real).
- `train_lora.py`: **QLoRA** via Unsloth; **full FT** via Transformers puro (evita patches de atenção incompatíveis em alguns stacks).
- Entrada de treino: `train_lora.py` + `train.local.yaml`; HF: `huggingface-cli login`.

## Transparencia

A execucao local dos modelos, screenshots e avaliacao final devem ser validadas pelo aluno. O agente apoia scaffolding, documentacao, organizacao e sugestoes tecnicas.

## Route 4 (LLM Wiki)

- `generate_wiki.py`: gera wiki Markdown de Part 25.
- `build_wiki_index.py`: constroi grafo e indices da wiki.
- `studio_route4_wiki_eval.py` / `studio_route4_wiki_eval_batch.py`: benchmark B com retrieval lexical sobre wiki no Unsloth Studio.
- `aggregate_route4_kpis.py` e `aggregate_llama_r1234_comparison_tex.py`: fragmentos LaTeX para o paper.
