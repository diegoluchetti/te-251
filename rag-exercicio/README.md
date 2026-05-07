# RAG Exercício — TE-251 (trilha experimental)

Ambiente **local-first** para comparar **quatro rotas** de acesso a conhecimento sobre **14 CFR Part 25** com modelos conversacionais **≤1B**. Este documento descreve apenas a **camada de experimentação**; o manuscrito IEEE vive noutro fluxo (p.ex. Overleaf) e está **excluído do Git** (ver `.gitignore` no repositório pai).

## Rotas em `extra-section-chunking/main/routes/`

| Pasta | Rota | Superfície técnica |
|------|------|---------------------|
| `route-01-openwebui-baseline` | R1 | Open WebUI Knowledge + PDF completo + Ollama |
| `route-02-section-aware-ui-rag` | R2 | Unsloth Studio + registos por secção + retrieval lexical + API |
| `route-03-unsloth-finetuning-runpod` | R3 | Treino supervisionado (LoRA/full FT) em GPU alugada + eval Studio |
| `route-04-llm-wiki` | R4 | Wiki Markdown gerada a partir das secções + retrieval lexical |

Cada rota mantém, quando aplicável: `README.md`, `harness/runbook.md`, `harness/log.md`, `scripts/`, `data/`.

## Benchmarks

### Benchmark A (sem RAG)

Avalia o modelo isolado (prompts em `src/benchmark/`). Útil como linha de base comportamental.

### Benchmark B (com RAG / contexto estruturado)

- **Prompts EN:** `src/benchmark/benchmark_b_prompts_en.json` (alinhados às perguntas da grelha).
- **Saída R1 (exemplo):** `raw/benchmark_outputs/benchmark_b_results.json` — inclui contexto recuperado e distâncias quando o harness de query/collection é usado.
- **Saídas R2/R4:** JSONL por modelo sob `main/routes/.../data/outputs/`.
- **R3:** mesmos `prompt_id`; colunas de “memória” de retrieval não aplicam da mesma forma (ver decisões no vault).

### Probe de cláusula falsa (R1–R2)

Script na Rota 2: compara resposta com contexto limpo vs. injecção de cláusula sintética errada (`§25.9999`, marcador de poison) para observar se o modelo **segue** o payload (útil como stress test, não como prova de robustez total).

## Modelos (Ollama tags / Studio HF)

- `qwen2.5:0.5b`
- `gemma3:1b`
- `llama3.2:1b`

No Studio, usar IDs Hugging Face alinhados (ver runbooks).

## Proxies KPI (automáticos)

Calculados a partir de strings registadas (ver implementação nos scripts `studio_route2_eval.py` e pós-processamento R1):

- **Mem. eff.** — média de scores do retrieval (R1: distâncias vetoriais mapeadas para [0,1]; R2/R4: overlap lexical nas entradas seleccionadas). **Não comparar** R1 vs. R2 numericamente entre si.
- **Ctx. isol.** — Jaccard lexical entre resposta e contexto registado (R3: âncora rubrica+pergunta, não texto CFR injectado).
- **Cit. adher.** — presença de substrings §25 na resposta que também aparecem no contexto (ou na âncora, na R3).
- **Lat.** — tempo de parede da chamada de inferência.

Estes valores **não** substituem rubrica humana nem juízo regulatório.

## Documentação vivo do projecto

- `vault/arquitetura.md` — visão geral e diagramas.
- `vault/design-decisions.md` — decisões (DD-xxx).
- `vault/log.md` — histórico append-only.
- `vault/ferramentas-modelos-skills.md` — stack e scripts relevantes.
- `AGENTS.md` — contrato para agentes (harness = `modelo + ferramentas + verificação`).

## Corpus

- PDF canónico: `raw/corpus/` (Part 25, data da versão documentada no vault).
- Secções extraídas e validadas alimentam R2, R3 (supervisão) e R4 (wiki).

## Testes automáticos

- `tests/` — validação de extract/validate de secções e utilitários ligados ao pipeline.

## Requisitos rápidos

1. Python 3.10+, dependências por script (sem `requirements.txt` único obrigatório no root; cada rota documenta o ambiente).
2. Docker + Ollama para R1.
3. Unsloth Studio (frequentemente via WSL) para R2–R4 na configuração usada no projeto.

Para lista detalhada e hiperligações ao monorepo, ver também **`../README.md`** (raiz `te-251`).
