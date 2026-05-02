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
