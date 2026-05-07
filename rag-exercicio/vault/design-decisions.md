# Design Decisions

## DD-001 - Vault Obsidian Como Fonte De Sintese

- Contexto: o exercicio exige documentacao minuciosa, transparencia e rastreabilidade.
- Decisao: usar `vault/` como Obsidian vault em Markdown, com index, log, arquitetura e decisoes.
- Alternativas: manter tudo no relatorio final; usar apenas comentarios no codigo.
- Trade-off: mais arquivos para manter, mas melhor navegacao e memoria persistente.
- Status: aceito.

## DD-002 - Raw Imutavel + Sintese Separada

- Contexto: RAG precisa de fontes confiaveis e reproduziveis.
- Decisao: manter documentos originais em `raw/corpus/` e registrar sintese no vault.
- Alternativas: editar documentos diretamente; copiar trechos soltos no relatorio.
- Trade-off: exige catalogacao, mas reduz risco de perda de provenance.
- Status: aceito.

## DD-003 - Tres Modelos <=1B

- Contexto: enunciado exige pelo menos tres modelos com maximo de 1B parametros.
- Decisao: iniciar com Qwen2.5 0.5B Instruct, Gemma 3 1B IT e Llama 3.2 1B Instruct.
- Alternativas: TinyLlama, SmolLM, outros checkpoints quantizados.
- Trade-off: modelos pequenos podem ter respostas fracas, mas respeitam limite e rodam localmente com menor custo.
- Status: aceito, sujeito a verificacao de disponibilidade no runtime local.

## DD-004 - Memoria JSONL Por Modelo

- Contexto: benchmark precisa registrar outputs, latencia e avaliacao por modelo.
- Decisao: criar um arquivo JSONL por modelo em `memory/`.
- Alternativas: uma unica planilha; logs somente no Open WebUI.
- Trade-off: JSONL facilita append e auditoria, mas relatorio ainda precisa tabela consolidada.
- Status: aceito.

## DD-005 - Memoria Do Agente Em Markdown

- Contexto: usuario pediu memoria para modelos e tambem para agente Cursor.
- Decisao: manter memoria dos modelos em JSONL e memoria operacional do agente em `vault/agent-memory.md`.
- Alternativas: quarto JSONL para agente.
- Trade-off: separa benchmark de processo de desenvolvimento.
- Status: aceito.

## DD-006 - Corpus Unico De 403 Paginas

- Contexto: o exercicio exige corpus substantivo para RAG; o usuario decidiu trocar a ideia de tres documentos por um unico documento de 403 paginas.
- Decisao: usar `raw/corpus/14_cfr_part_25_2026-04-30.pdf` como base unica da Knowledge.
- Alternativas: manter tres documentos menores; combinar Part 25 com AC/CPI; criar corpus multi-fonte.
- Trade-off: corpus unico melhora controle de escopo e consistencia das perguntas, mas reduz diversidade documental e exige perguntas bem distribuidas por secoes para testar recuperacao.
- Status: aceito.

## DD-007 - Open WebUI Com Harness Leve

- Contexto: o enunciado pede Open WebUI, Knowledge/RAG e benchmark comparavel; o projeto tambem precisa documentar processo com rigor.
- Decisao: usar Open WebUI como runtime principal e um harness leve com arquivos versionados para prompts, rubricas, resultados, memoria, screenshots e relatorio.
- Alternativas: executar tudo manualmente no Open WebUI; criar framework RAG proprio fora do Open WebUI; comparar multiplas arquiteturas de chunking/retrieval.
- Trade-off: mantem aderencia ao enunciado e melhora rastreabilidade, sem overengineering de uma plataforma RAG paralela.
- Status: aceito.

## DD-008 - Quatro Rotas Para A Etapa Extra

- Contexto: apos a entrega principal, o projeto passou a explorar uma etapa extra com comparacao de estrategias para 14 CFR Part 25.
- Decisao: organizar a pesquisa em quatro rotas: (1) Open WebUI RAG baseline, (2) section-aware RAG/Unsloth Studio ou UI similar, (3) fine-tuning com Unsloth em RunPod, e (4) LLM Wiki estilo Karpathy.
- Alternativas: escolher apenas uma rota; misturar fine-tuning, RAG e wiki em um unico experimento; usar modelos maiores sem comparabilidade.
- Trade-off: quatro rotas aumentam escopo, mas permitem comparar memoria externa simples, memoria externa estruturada, memoria parametrica e memoria Markdown auditavel.
- Status: aceito como planejamento; implementacao deve seguir ordem incremental e nao reportar resultados sem CSV/output bruto.

## DD-009 - Route 3 Planeamento Superpowers (RunPod + Unsloth)

- Contexto: fase 3 (fine-tuning) exige desenho antes de codigo; alinhamento com skill Superpowers (brainstorm + writing-plans).
- Decisao: spec canonica em `docs/superpowers/specs/2026-05-02-route-3-runpod-finetune-design.md`; plano executavel em `docs/superpowers/plans/2026-05-02-route-3-runpod-finetune.md`; codigo previsto sob `extra-section-chunking/main/routes/route-03-unsloth-finetuning-runpod/`. Treino headless no RunPod como caminho reprodutivel principal; notebook interativo permitido para debug inicial.
- Alternativas: so Colab; treinar os tres modelos em paralelo sem piloto; eval apenas no pod sem artefato local.
- Trade-off: documentacao extra mantem fronteira Agent = Model + Harness; custo GPU e escolhas de modelo ficam como decisoes do owner antes da primeira corrida.
- Status: aceito como plano de trabalho; execucao pendente de SKU/orcamento/HF base (ver spec §9).

## DD-010 - Route 3 QLoRA Versus Full Fine-Tuning

- Contexto: Rota 3 precisa contrastar memoria parametrica com Rotas 1--2; QLoRA atualiza poucos parametros sobre base 4-bit; full fine-tuning atualiza todos os pesos treinaveis da base em precisao normal (bf16/fp16 tipico), aproximando melhor um baseline "parametrico completo".
- Decisao: o harness Route 3 expoe dois modos no mesmo script `train_lora.py`: (1) padrao `full_finetune: false` com `use_qlora`/4-bit + LoRA; (2) `full_finetune: true` com `load_in_4bit=False`, sem `get_peft_model`, `gradient_checkpointing_enable`, saida em `output_dir/full_model/`. Config de exemplo: `configs/train.full_ft.example.yaml`.
- Alternativas: apenas QLoRA; full FT num segundo script; usar FSDP/deepspeed sem Unsloth.
- Trade-off: full FT exige mais VRAM e tempo; exige checkpoint HF nao-4bit alinhado ao tokenizer da avaliacao.
- Status: aceito como implementacao no repositorio; primeira corrida real continua dependente de GPU RunPod.

## DD-011 - Downstream Llama 3.2 1B Apos Pre-Comparacao R1/R2

- Contexto: Rota 3 e a integracao inicial Rota 4/wiki precisam de uma familia geradora unica para tokenizer, eval e orcamento GPU; o paper deve justificar isso com base nos artefactos ja colhidos em Rotas 1 e 2.
- Decisao: documentar no manuscrito (Sec. preliminar em Results) que **Llama 3.2 1B Instruct** e a familia designada para primeira execucao R3 + primeira integracao R4, com base nos medios de proxies `Ctx. isol.` e `Cit. adher.` na Tabela Route~2 (N=10) e na dependencia de rota observada na Tabela Route~1; Qwen e Gemma permanecem na grelha comparativa; rubrica humana continua autoridade.
- Alternativas: tres fine-tunes em paralelo; escolher Gemma por latencia R1; escolher apenas por rubrica manual sem proxies.
- Trade-off: down-select reduz custo e ramificacao experimental; generalizacao a outras familias fica como extensao.
- Status: aceito; numeros nas tabelas LaTeX agregadas sao fonte de verdade ate novo rerun.

## DD-012 - Route 3 RunPod: Venv + Unsloth PyPI 2024.12.x (Nao Git Main)

- Contexto: no RunPod, instalar Unsloth via `git+https://github.com/unslothai/unsloth.git` sem tag fixa puxa dependencias alinhadas a **torch 2.11+** e **transformers** recentes, incompatíveis com imagens que fixam **torch 2.4.1+cu124**; surgem falhas de import (`TrainingArguments`, `AutoProcessor`, `torch.int1`) e tentativas de subir torch quebram com wheels **cu130** vs driver do Pod.
- Decisao (evolucao): caminho reprodutível = venv dedicada + **Unsloth 2024.12.12 no PyPI** + pins explicitos; ver **DD-013** (`scripts/bootstrap_runpod_unsloth_venv.sh`) como procedimento canonico (inclui suporte `TORCH_INDEX=cu121|cu124` e evita extras que disparam **flash-attn**).
- Alternativas: imagem Docker oficial Unsloth ja alinhada; subir SKU/driver para stack torch 2.11+cu126/cu128 conforme fornecedor; treino sem Unsloth (HF+TRL puro).
- Trade-off: pin em dezembro de 2024 nao recebe optimisations novas do Unsloth; troca-se por estabilidade com torch 2.4 no hardware actual.
- Status: aceito; referencia operacional actual: **DD-013**.

## DD-013 - Route 3 RunPod: Bootstrap Unsloth sem flash-attn + dual path train_lora

- Contexto: extras PyPI do Unsloth podem encadear dependencias opcionais de **flash-attn**; em pods sem wheel compativel, o build falha (ex.: `ModuleNotFoundError: torch` em build isolation) ou consome disco/tempo. Em paralelo, full FT com Unsloth activo pode colidir com patches de atencao (`apply_qkv`) em stacks mistos.
- Decisao: script `scripts/bootstrap_runpod_unsloth_venv.sh` cria `.venv-unsloth`, instala `torch==2.4.1` via `TORCH_INDEX` (`cu121` default, `cu124` opcional), instala `unsloth==2024.12.12` com `--no-deps` + pins (`transformers`, `trl`, `xformers`, `bitsandbytes`, ...). `train_lora.py`: **QLoRA** continua a usar Unsloth; **full FT** usa **Transformers puro** para estabilidade.
- Evolucao (bootstrap): acrescentar pacotes implicitos que o `pip` avisa com `--no-deps` (`pillow`, `protobuf<4`, `tyro`, `hf-transfer`, `cut-cross-entropy==24.12.3`) e aplicar **re-pin** final de `torch==2.4.1` após resolver dependencias (mitiga downgrade accidental para `2.4.0` por metadados do xformers).
- Sync de segredos: `scripts/sync_hf_dotenv_to_runpod.py` + `.env.example` para copiar `.env` via `scp` sem ecoar token; continua proibido versionar `.env` real.
- Alternativas: imagem base com flash-attn pre-compilado; compilar flash-attn com `--no-build-isolation`; subir stack torch/transformers para alinhar com Unsloth main.
- Trade-off: full FT perde optimisations especificas do Unsloth; ganha-se robustez e menos surpresas em pods genericos.
- Status: aceito; `scripts/setup_runpod_venv.sh` mantido como wrapper para nao quebrar instrucoes antigas.

## DD-014 - Route 3 KPIs no Studio (anchor rubrica+pergunta)

- Contexto: a Rota 2 calcula proxies com \(c_j\) = excertos CFR injectados; a Rota 3 parametrica no Studio nao deve fingir comparabilidade directa com o mesmo \(c_j\).
- Decisao: `studio_route3_benchmark_eval.py` mantem o mesmo ficheiro de perguntas (`benchmark_b_prompts_en.json`) e reutiliza formulas de `studio_route2_eval.py`, mas define \(c_j\) como **rubrica+pergunta** para Jaccard/citacao; `kpi_memory_efficiency_retrieval_mean` fica **0** no JSONL (sem retrieval). Evolucao do PDF: ver **DD-015** (tabela unica Llama R1/R2/R3); `aggregate_route3_kpis.py` mantem-se como legado.
- Alternativas: importar KPIs apenas do `eval_route3_benchmark_b.py` offline; forcar injeccao de seccoes tambem na R3 (deixa de ser puramente parametrica).
- Trade-off: numeros ``iguais'' em colunas nao significam mesma semantica que R2; ganha-se comparabilidade de *pipeline* e regeneracao LaTeX.
- Status: aceito.

## DD-015 - Route 3 paper: tabela Llama R1/R2/R3 unica (sem duplicar Studio vs HF offline)

- Contexto: duas tabelas LaTeX separadas (Studio parametrico + HF offline CPU) confundiam leitura; o utilizador pediu alinhar **perguntas, decoding e latencia** com Rotas 1--2, documentar **ausencia de analise de retrieval** na R3, e comparar qualitativamente o modelo treinado com as rotas anteriores no tema CFR Part~25.
- Decisao: remover `route3_kpis_aggregate.tex` e `route3_hf_offline_kpis_aggregate.tex` do conjunto IEEE; introduzir `aggregate_route3_llama_r123_comparison_tex.py` → `paper/route3_llama_route123_aggregate.tex` (uma tabela + paragrafo auto-gerado *better/worse/similar* vs R2 quando `route3_studio_eval.jsonl` existe). `studio_route3_benchmark_eval.py`: system prompt alinhado ao tom R2; `temperature=0.2`, `top_p=0.9` inalterados.
- Alternativas: manter HF offline como anexo; acrescentar coluna so para ``Mem eff'' com zero na R3 (rejeitado: preferiu-se `---` com nota legal de nao-comparabilidade).
- Trade-off: script HF offline mantem-se para harness local mas deixa de ser `\input` no `section_aware_rag_ieee.tex`.
- Status: aceito.

## DD-016 - Probe de clausula falsa (R1/R2) via API directa para aferir fidelidade ao contexto

- Contexto: foi solicitado um teste prático para diferenciar resposta guiada por retrieval/contexto versus prior parametrico, com controlo explicito do payload (evitar variabilidade de UI/system prompt implicito).
- Decisao: adicionar `rag_poison_probe_route1_route2.py` (Rota 2 scripts) e tabela `paper/route12_rag_poison_probe.tex`. O probe executa clean/poisoned para a mesma pergunta, injectando uma clausula sintetica deliberadamente errada (`§25.9999`, marcador `RAG_POISON_17_ENGINES`) no payload: R1 via Open WebUI API directa + contexto controlado; R2 via Studio chat com top-k lexical + secao falsa prepensa.
- Metrica de leitura: `poison_followed` (clean e poisoned) + latencia por condicao; quando endpoints nao estao acessiveis, artefacto fica `pending` com erro explicito no JSON auditavel.
- Alternativas: inserir documento fake no Knowledge/UI manualmente; manter apenas avaliacao qualitativa sem artefacto reproduzivel.
- Trade-off: API directa melhora reprodutibilidade do payload, mas nao captura integralmente efeitos da UI interactiva; por isso o paper documenta esta limitacao e usa o probe como stress-test complementar.
- Status: aceito.

## DD-017 - Route 4 usa Llama 3.2 1B como gerador primario

- Contexto: Rota 4 exige gerar wiki e avaliar Studio mantendo comparabilidade com as rotas anteriores sob custo limitado.
- Decisao: executar a trilha R4 primeiro com `unsloth/Llama-3.2-1B-Instruct` (geracao/eval), mantendo Qwen/Gemma como pendentes de extensao.
- Alternativas: rodar grelha completa dos tres modelos nesta fase; adiar R4 ate fechar todos os modelos.
- Trade-off: menor custo/tempo e fechamento mais rapido do paper; menor simetria imediata na tabela R4.
- Status: aceito.

## DD-018 - Retrieval lexical sobre paginas da wiki como baseline da Rota 4

- Contexto: R4 precisa medir memoria externa estruturada antes de adicionar complexidade de embeddings.
- Decisao: usar ranking lexical tokenizado (mesma familia de `lexical_score`/`pick_top_sections` da Rota 2) sobre corpus `data/wiki` e injetar top-K paginas no Studio.
- Alternativas: iniciar direto com busca vetorial; usar somente navegacao por links sem retrieval automatico.
- Trade-off: baseline auditavel e simples, mas pode perder matches semanticos; vetorial fica como stretch apos validacao inicial.
- Status: aceito.

## DD-019 - Tom do manuscrito IEEE: sem codigo de curso, sem caminhos de ficheiro

- Contexto: revisao editorial pediu manuscrito formal; conclusao amarrada a problematica; ausencia de referencias a codigos de unidade curricular e a caminhos internos do repositorio no PDF.
- Decisao: `section_aware_rag_ieee.tex` remove `TE-251`, rotulos de knowledge collection nomeados, `\url{...}` para pastas do projecto,e paragrafos operacionais de "rebuild"; conclusao estruturada em (i) problema de assistente regulamentar auditavel, (ii) comparacao das tres familias sob politicas R1/R2 fixas, (iii) extensao Llama para R3/R4 com leitura dos KPIs; `\label{sec:route3-rebuild-pipeline}` substituido por `sec:route3-consolidated-table` para texto de consolidacao sem pipeline de rebuild.
- Alternativas: manter URLs de reproducao no corpo (rejeitado para este alvo de entrega); anexo separado com runbook tecnico.
- Trade-off: reproducao detalhada continua no harness/runbooks do repositorio, nao no PDF.
- Status: aceito.

## DD-020 - Paper IEEE sem AIRA/ARIS

- Contexto: o manuscrito nao deve incluir workflow AIRA/ARIS nem a subseccao dedicada em Background.
- Decisao: remover `\subsection{AIRA/ARIS-Assisted Paper Workflow}`; remover mencoes e citacao em Ethical Considerations; retirar `aris2026researchinsleep` de `references.bib`.
- Status: aceito.

## DD-021 - Citar Obsidian/PKB (Ferreira et al.) no paper como parte do harness

- Contexto: enriquecer Harness Engineering com fundamentacao sobre vault Markdown / Obsidian como memoria externa auditavel para projectos e agentes.
- Decisao: entrada `ferreira2025obsidiansecondbrain` em `references.bib` (arXiv:2509.20187, INTERACT 2025); paragrafo em `section_aware_rag_ieee.tex`; frase em `vault/arquitetura.md` (Harness).
- Status: aceito.

## DD-022 - Neural Computers: so vocabulario de metricas; CNC, Turing, NTM/DNC

- Contexto: o utilizador pediu deixar explicito que a relacao com Neural Computers e puramente inspirada em KPIs, nao na concepcao do sistema; incorporar CNC, completude de Turing, memoria efetiva, contraste com NTM/DNC.
- Decisao: reescrita da subseccao **Neural Computer-Inspired KPIs** em `section_aware_rag_ieee.tex` com disclaimer; entradas `graves2014ntm`, `graves2016dnc` em `references.bib`; ajustes em abstract, Evaluation Design, Formal Definitions, Discussion, Conclusion; `\label{sec:nc-inspired-kpis}`.
- Status: aceito.

## DD-023 - Tabela mapeamento temas NC ↔ problema Part 25 ↔ testes

- Contexto: tornar explicita para o leitor a ligacao tema (Zhuge et al.) ↔ requisito do assistente ↔ benchmark/probe ↔ coluna de proxy.
- Decisao: `tab:nc-theme-mapping` + paragrafo em Background; `\label{sec:problem-task}`, `\label{sec:planned-metrics-table}`; remissao no inicio de Evaluation Design.
- Status: aceito.

## DD-024 - Pasta `paper/` minimalista para Overleaf

- Contexto: submissao a professores via Overleaf; zip só com fontes que compilam.
- Decisao: manter `section_aware_rag_ieee.tex`, `references.bib`, fragmentos `route*_*.tex` usados por `\\input`; remover artefactos de build (PDF opcional local), `*_updated*`, `*_ci.pdf`, markdown auxiliar AIRA/narrativa, legado `route3_llama_route123_aggregate.tex`, pasta `figures/` vazia; actualizar `extra-section-chunking/README.md` e `docs/implementation-plan.md`.
- Status: aceito.

## DD-025 - Git publico: só experimento; paper fora do remoto

- Contexto: publicar no GitHub apenas o necessario para reproduzir benchmarks e rotas; paper IEEE fica fora (Overleaf).
- Decisao: `.gitignore` em `te-251/.gitignore` ignora `rag-exercicio/extra-section-chunking/paper/` e PDFs na raiz do monorepo; README na raiz + `rag-exercicio/README.md` descrevem experimentos; sem rastrear caches/weights locais.
- Status: aceito.
