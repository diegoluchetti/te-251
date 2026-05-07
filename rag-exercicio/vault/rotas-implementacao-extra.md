# Rotas De Implementacao Extra

## Visao Geral

Esta nota consolida quatro rotas praticas para evoluir a entrega TE-251 em uma analise comparativa mais rica sobre 14 CFR Part 25, modelos sub-1B e eficiencia de RAG/fine-tuning/wiki.

As rotas devem ser tratadas como experimentos comparaveis, nao como substitutos diretos entre si. A Rota 1 permanece o baseline; as Rotas 2, 3 e 4 investigam alternativas para melhorar confiabilidade, latencia, auditabilidade e eficiencia de contexto.

## Problema Comum

Todas as rotas precisam resolver o mesmo problema:

> Construir um assistente regulatorio aeronautico local, confiavel, explicavel e acessivel, capaz de responder perguntas sobre o 14 CFR Part 25 usando modelos de ate 1B parametros.

O cenario de uso e o mesmo em todas as rotas: um engenheiro de aeronavegabilidade precisa verificar rapidamente se uma decisao de projeto esta alinhada com requisitos do Part 25, recebendo resposta fundamentada, citacao de secao e caveat quando a evidencia nao for suficiente.

Portanto, a variavel experimental nao e o problema. O que muda entre rotas e a forma de representar e acessar conhecimento:

- memoria vetorial padrao;
- chunks por secao;
- memoria parametrica via fine-tuning;
- memoria Markdown/wiki navegavel.

## Hipotese Comparativa

Se todas as rotas recebem o mesmo corpus, modelos equivalentes e perguntas equivalentes, entao a comparacao mede eficiencia da abordagem em resolver o problema regulatorio. Eficiencia aqui nao significa apenas velocidade; inclui tambem fidelidade ao contexto, estabilidade, custo, auditabilidade e capacidade de citar a secao correta.

## Categorias

| Rota | Categoria | Pergunta central | Status |
|---|---|---|---|
| Rota 1 | Baseline RAG | O que o Open WebUI padrao entrega com PDF inteiro? | Executada na entrega principal |
| Rota 2 | RAG section-aware / UI alternativa | Chunking por secao melhora recuperacao e citacao? | Planejada |
| Rota 3 | Fine-tuning / memoria parametrica | O melhor modelo pequeno melhora apos SFT LoRA/QLoRA? | Planejada |
| Rota 4 | LLM Wiki / memoria externa estruturada | Uma wiki Markdown melhora busca, auditoria e navegacao agentica? | Planejada |

## Rota 1 - RAG Simples Com Open WebUI

### Objetivo

Manter a Knowledge `TE-251` como baseline: PDF completo do 14 CFR Part 25 ingerido no Open WebUI com defaults.

### Arquitetura

- Open WebUI em Docker.
- Ollama no host.
- Knowledge `TE-251`.
- Modelos: `qwen2.5:0.5b`, `gemma3:1b`, `llama3.2:1b`.
- Evidencias em `reports/`, `raw/benchmark_outputs/`, `memory/` e `vault/`.

### Metricas

- Benchmark A: score 1-5, latencia, qualidade geral.
- Benchmark B: score 1-3, evidencia satisfeita, latencia.
- Observavel: chunks/metadados quando disponiveis.

### Papel Na Pesquisa

E o controle experimental. Todas as demais rotas devem comparar contra ela.

## Rota 2 - Unsloth Studio Ou UI Similar Com Chunking Por Secao

### Objetivo

Criar uma alternativa de workflow UI-driven, parecida em usabilidade com Open WebUI, mas alimentada por chunks semanticos por secao regulatoria em vez de chunking fixo por token.

### Arquitetura

- Fonte canonica: `raw/corpus/14_cfr_part_25_2026-04-30.pdf`.
- Preprocessamento: `extra-section-chunking/sections/part25_sections.jsonl`.
- Knowledge/UI: Unsloth Studio se suportar bem o fluxo desejado; se nao, usar uma UI RAG similar preservando os mesmos chunks.
- Knowledge esperada: `TE-251 Section Chunks`.

### Metricas

- Section Accuracy.
- Retrieval precision@k.
- Section recall.
- Context Isolation / Drift Rate.
- Evidence Score 1-3.
- Latencia.

### Riscos

- Unsloth Studio pode ser mais forte para fine-tuning/dataset do que para RAG direto.
- UI pode esconder parametros de retrieval.
- Extracao por secao pode falhar em tabelas, cabecalhos e secoes longas.

### Artefatos

- `extra-section-chunking/sections/part25_sections.jsonl`.
- `extra-section-chunking/sections/part25_sections_index.csv`.
- `extra-section-chunking/evaluation/retrieval_comparison.csv`.
- screenshots da UI, configuracao e respostas.

## Rota 3 - Fine-Tuning Com Unsloth Em RunPod

### Objetivo

Selecionar o melhor modelo da Rota 1 considerando qualidade e latencia, aplicar SFT com Unsloth em GPU alugada via RunPod e comparar memoria parametrica contra memoria externa via RAG.

### Escolha Inicial De Modelo

Pelos resultados atuais:

- `gemma3:1b`: melhor Benchmark A e boa latencia.
- `llama3.2:1b`: melhor score medio no Benchmark B, mas maior latencia.

Decisao sugerida historicamente: iniciar com `gemma3:1b` se a prioridade for latencia/qualidade geral; considerar `llama3.2:1b` se a prioridade for score RAG regulatorio.

**Atualizacao (paper + DD-011):** com Rotas 1 e 2 fechadas e proxies agregados nas tabelas KPI do IEEE draft, o manuscrito **designa Llama 3.2 1B** para a **primeira** execucao Rota 3 e a **primeira** integracao Rota 4/wiki (ver `sec:llama-downstream` em `section_aware_rag_ieee.tex`), com base em isolamento de contexto e citacao (proxy) na Rota 2; Qwen e Gemma permanecem na grelha comparativa. Antes de pagar RunPod, confirmar checkpoint Hugging Face compativel com Unsloth.

### Dataset

Gerar exemplos a partir de secoes extraidas:

- pergunta-resposta direta por secao;
- perguntas multi-secao;
- perguntas sobre modais `must`, `may`, `shall`, `unless`;
- respostas com citacao obrigatoria;
- exemplos de abstencao quando o texto nao suporta resposta.

Split recomendado: por secao, nao aleatorio por linha, para evitar vazamento de validacao.

### Metricas

- qualidade 1-5;
- evidencia regulatoria 1-3;
- citation accuracy;
- hallucination rate;
- abstention quality;
- p50/p95 latency;
- forgetting check com prompts genericos do Benchmark A;
- custo RunPod: GPU, horas, preco/hora, total.

### Riscos

- catastrophic forgetting;
- modelo mais confiante e mais alucinatorio;
- incompatibilidade entre tag Ollama e checkpoint Hugging Face;
- custo de setup maior que custo de treino.

## Rota 4 - LLM Wiki Estilo Karpathy

### Objetivo

Construir uma wiki Markdown do 14 CFR Part 25 para servir como memoria externa duravel, auditavel e navegavel por humanos e agentes.

### Arquitetura

- `wiki/sections/`: uma pagina por secao.
- `wiki/subparts/`: paginas de subparte.
- `wiki/concepts/`: conceitos aeronauticos/regulatorios.
- `wiki/graph/`: grafo de referencias cruzadas.
- `wiki/indexes/`: CSV/JSONL para busca.
- `evaluation/`: comparacao wiki vs RAG vs fine-tuning.

### Pagina De Secao

Cada pagina deve conter:

- texto fonte normalizado;
- resumo curto;
- requisitos principais;
- modais detectados;
- referencias de saida;
- referencias de entrada;
- conceitos relacionados;
- perguntas de compliance.

### Metricas

- retrieval precision@k;
- cross-ref coverage;
- citation accuracy;
- context efficiency;
- human audit time;
- agent navigation success;
- hallucination rate.

### Papel Na Pesquisa

A wiki nao substitui RAG nem fine-tuning. Ela pode alimentar ambos:

- melhora corpus para RAG;
- gera exemplos para fine-tuning;
- ajuda auditoria humana;
- sustenta paper e reproducibilidade.

## Ordem Recomendada

1. **Rota 1**: manter como baseline congelado.
2. **Rota 2**: implementar chunking por secao e comparar contra baseline.
3. **Rota 4**: gerar wiki a partir dos mesmos registros por secao.
4. **Rota 3**: so iniciar fine-tuning depois que o dataset por secao estiver validado.

Justificativa: Rotas 2 e 4 criam os dados estruturados que tambem reduzem risco da Rota 3.

## Eixo De Comparacao Final

| Dimensao | Rota 1 | Rota 2 | Rota 3 | Rota 4 |
|---|---|---|---|---|
| Setup | Baixo | Medio | Alto | Medio |
| Custo computacional | Baixo | Baixo/medio | Alto | Baixo |
| Auditabilidade | Media | Alta | Baixa/media | Muito alta |
| Latencia esperada | Media | Media | Baixa | Depende do buscador |
| Atualizacao do corpus | Facil | Facil | Dificil | Facil |
| Risco de hallucination | Medio | Menor se retrieval melhorar | Alto se FT memorizar mal | Menor com citacoes fortes |
| Valor para paper | Baseline | Contribuicao principal | Comparacao forte | Infraestrutura e explicabilidade |

## Protocolo Comum De Avaliacao

Cada rota deve responder ao mesmo conjunto de tarefas regulatórias:

1. perguntas diretas por secao;
2. perguntas multi-secao com referencias cruzadas;
3. perguntas sobre linguagem modal (`must`, `may`, `shall`, `unless`);
4. perguntas com evidencia insuficiente, exigindo abstencao;
5. perguntas com formato fixo: secao, evidencia, resposta e caveat.

Campos minimos por execucao:

| Campo | Motivo |
|---|---|
| `route_id` | Identifica abordagem |
| `model` | Mantem comparabilidade entre modelos |
| `question_id` | Vincula a tarefa comum |
| `expected_sections` | Base para section accuracy |
| `answer` | Saida bruta |
| `latency_seconds` | Eficiencia operacional |
| `section_accuracy` | Citacao/uso da secao correta |
| `evidence_score_1_3` | Qualidade da fundamentacao |
| `drift_detected` | Context Isolation / Drift Rate |
| `format_adherence` | Prompting Efficiency / System Adherence |
| `cost_notes` | Custo computacional ou operacional |

## Leitura Dos Resultados

Uma rota sera melhor se resolver o mesmo problema com:

- menor latencia;
- menor custo;
- maior taxa de secao correta;
- menor drift/hallucination;
- maior aderencia a formato;
- melhor auditabilidade;
- menor esforco de atualizacao quando o corpus muda.

## Regra De Transparencia

Nenhuma rota deve reportar melhora sem evidencia em CSV, outputs brutos e notas de validacao. AIRA/ARIS pode apoiar escrita e revisao, mas os resultados precisam vir dos experimentos locais.
