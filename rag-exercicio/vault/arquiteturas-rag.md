# Arquiteturas RAG

## Arquitetura Escolhida: Open WebUI + Harness Leve

Esta e a arquitetura principal do projeto porque segue o enunciado: Open WebUI e a ferramenta de Knowledge/RAG; o harness externo existe para rastreabilidade, memoria e avaliacao.

```mermaid
flowchart TD
  sourcePdf["Part 25 PDF"] --> knowledge["Open WebUI Knowledge"]
  modelRuntime["Ollama modelos <=1B"] --> chat["Open WebUI Chat"]
  knowledge --> chat
  prompts["Benchmark A e B"] --> chat
  chat --> outputs["Outputs brutos"]
  outputs --> scoring["CSV scores"]
  outputs --> modelMemory["JSONL por modelo"]
  scoring --> report["Relatorio final"]
```

## Subarquitetura A: Model-only

Uso: Benchmark A.

- Knowledge/RAG desligado.
- Mesmo system prompt e parametros para todos os modelos.
- Mede capacidade geral do modelo pequeno sem suporte documental.

## Subarquitetura B: RAG No Corpus

Uso: Benchmark B.

- Knowledge `TE-251` ligada.
- Um unico PDF de 403 paginas.
- Perguntas distribuidas por secoes do documento.
- Avaliacao mede resposta e recuperacao quando chunks ficam visiveis.

## Alternativas Rejeitadas Por Escopo

### RAG Proprio Em Python

Rejeitado porque desviaria do foco do enunciado, que pede Open WebUI Knowledge. Poderia aumentar controle de chunking e retrieval, mas criaria uma segunda plataforma para explicar e manter.

### Comparativo De Chunking

Rejeitado para a primeira entrega implementavel. Pode virar bonus se houver tempo: duplicar Knowledge com chunk sizes diferentes e comparar subset de perguntas.

### Chunking Por Secao Como Extra Futuro

Registrado em `extra-section-chunking/` como backlog futuro. A ideia e extrair chunks por unidade regulatoria do Part 25, preservando `section_id`, subpart, titulo, referencias cruzadas e palavras modais. Esta trilha nao substitui o benchmark principal exigido pelo enunciado.

### Multi-corpus

Rejeitado porque o usuario escolheu corpus unico. O documento de 403 paginas ja e suficiente para RAG nao trivial.

## Ponto De Observabilidade

A arquitetura sera considerada bem documentada quando cada resposta de benchmark tiver:

- modelo;
- prompt;
- RAG ligado/desligado;
- latencia;
- score;
- output bruto;
- evidencia recuperada, quando visivel;
- link para linha em `reports/results.csv`.
