# Desenvolvimento De Software Aplicado

## 1. Requisitos

Fonte primaria: `docs/enunciado/enunciado.pdf`.

Requisitos principais:

- Ambiente local com Open WebUI.
- RAG/Knowledge com documentos permitidos.
- Tres modelos <=1B parametros.
- Dois benchmarks: model-only e RAG no corpus.
- Relatorio Markdown/PDF e README reprodutivel.
- Transparencia de IA.

## 2. Analise

O problema combina engenharia de ambiente, curadoria de corpus, avaliacao subjetiva e documentacao academica. A abordagem separa fonte bruta, memoria, execucao e relatorio.

## 3. Arquitetura

Descrita em [[arquitetura]].

## 4. Design

Decisoes registradas em [[design-decisions]].

## 5. Implementacao

A implementacao sera incremental:

1. Scaffold.
2. Ambiente Open WebUI/Ollama.
3. Corpus e Knowledge.
4. Benchmark A.
5. Benchmark B.
6. Consolidacao e relatorio.

## 6. Validacao

- Verificar arquivos e estrutura.
- Verificar que modelos respeitam <=1B.
- Verificar que Benchmark A esta sem RAG.
- Verificar que Benchmark B usa corpus correto.
- Verificar que outputs brutos e scores sao rastreaveis.

## 7. Entrega

Artefatos finais esperados em `reports/`, `raw/screenshots/` e documentacao auxiliar versionada.
