# TE-251 — Experimentos locais de RAG e modelos sub-1B (14 CFR Part 25)

Monorepo mínimo para **reproduzir os experimentos**: baseline Open WebUI, RAG por secções no Unsloth Studio, fine-tuning (Rota 3), e wiki Markdown lexical (Rota 4). O **paper IEEE** não faz parte deste repositório (entrega separada, p.ex. Overleaf).

**Código e dados:** `rag-exercicio/`

## Visão geral do experimento

Objetivo: comparar **estratégias de memória externa** para perguntas sobre **14 CFR Part 25** usando **três famílias de modelos instrutivos ≤1B** (Qwen2.5 0.5B, Gemma 3 1B, Llama 3.2 1B), com registo de latência, evidência de retrieval e proxies automáticos de leitura (sobrepostos a rubricas humanas quando aplicável).

### Rotas de implementação

| Rota | Nome | O que testa |
|------|------|-------------|
| **R1** | Open WebUI + PDF completo | RAG default por *chunks* do PDF ingerido na Knowledge |
| **R2** | Unsloth Studio + secções | Injeção de corpo de secções regulatórias (lexical top-K) + chat API |
| **R3** | Fine-tuning Unsloth / RunPod | Memória **paramétrica** (mesmo conjunto de prompts de avaliação; sem retrieval de CFR na inferência da linha Studio usada no paper) |
| **R4** | LLM Wiki (Markdown) | Retrieval lexical sobre páginas wiki derivadas das secções |

Detalhes operacionais: `rag-exercicio/extra-section-chunking/README.md`, runbooks em `rag-exercicio/extra-section-chunking/main/routes/route-*/`.

## Benchmarks

- **Benchmark A** (opcional / entrega base): prompts sem Knowledge; foco em comportamento do modelo só.
- **Benchmark B** (núcleo da trilha extra): **N=10** perguntas em inglês (`benchmark_b_prompts_en.json`) com rubrica e mapeamento a secções; execução com RAG ou contexto injetado conforme a rota.

Métricas registadas nos logs incluem proxies de **alinhamento com contexto** (Jaccard lexical), **adesão a marcadores §25** (regex), **“memory efficiency”** (scores de retrieval distintos por rota — não comparáveis entre R1 e R2), e **latência** por chamada.

**Probe adicional (R1–R2):** mesma pergunta com contexto limpo vs. envenenado (*fake clause*) para stress de fidelidade ao payload; ver scripts na Rota 2.

## Pré-requisitos (resumo)

- **Docker** (Open WebUI), **Ollama** com tags `qwen2.5:0.5b`, `gemma3:1b`, `llama3.2:1b`.
- **Unsloth Studio** acessível (tipicamente WSL) para Rotas 2–4 e para avaliação alinhada ao Studio.
- **Python 3.10+** para harness de benchmark e agregação.
- **Rota 3:** GPU alugada (p.ex. RunPod) conforme runbook; variáveis de ambiente **não** são comitadas.

## Como reproduzir (alto nível)

1. Clonar o repositório; **não** commite `.env` — use `*.example` quando existirem.
2. Colocar o PDF do Part 25 em `rag-exercicio/raw/corpus/` (nome e versão documentados no vault).
3. **R1:** subir Open WebUI, criar Knowledge com o PDF, correr harness de Benchmark B que regista retrieval via API de `query/collection`.
4. **R2:** importar seed de secções no Studio, correr `studio_route2_eval.py` (ou batch) e agregadores LaTeX são opcionais fora do paper.
5. **R3 / R4:** seguir `harness/runbook.md` de cada rota em `main/routes/`.

Decisões e histórico: `rag-exercicio/vault/design-decisions.md`, `rag-exercicio/vault/log.md`.

## O que **não** está neste Git

- Pasta **`rag-exercicio/extra-section-chunking/paper/`** (manuscrito IEEE / Overleaf).
- PDFs soltos na raiz do monorepo (referência local).
- *Checkpoints* grandes, `wandb/`, caches `unsloth_compiled_cache/`, e artefactos `.pt` gerados no treino.

## Estrutura do repositório

```
te-251/
  README.md                 # este ficheiro
  rag-exercicio/
    README.md               # detalhe da trilha extra-section-chunking + links
    AGENTS.md                 # regras do harness para agentes
    raw/                      # corpus e saídas brutas de benchmark (imutável)
    src/benchmark/            # prompts, scripts Route 1, relatórios
    extra-section-chunking/
      main/routes/            # route-01 … route-04 (scripts, data, outputs)
      docs/                   # planos e desenho (sem paper/)
    vault/                    # arquitetura, decisões, log (Obsidian-friendly)
    memory/                   # JSONL por modelo (quando usado)
    tests/                    # testes de extração / validação
```

## Integridade e ética

Corpus regulamentar público; o protótipo **não** substitui parecer de certificação. Revisão humana obrigatória para qualquer uso fora de laboratório.

## Licença / uso académico

Material orientado ao trabalho académico TE-251; citar fontes regulatórias oficiais ao reproduzir citações.
