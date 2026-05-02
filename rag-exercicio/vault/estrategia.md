# Estrategia

## Objetivo Operacional

Cumprir tarefas tecnicas e documentais do enunciado TE-251 com foco em RAG local aplicado ao setor aeronautico.

## Etapas

1. Scaffold e documentacao inicial.
2. Preparacao do ambiente local: Ollama + Open WebUI.
3. Usar corpus aeronautico unico: `14_cfr_part_25_2026-04-30.pdf`, com 403 paginas.
4. Ingestao do documento unico em Open WebUI Knowledge.
5. Execucao do Benchmark A sem RAG.
6. Criacao e execucao do Benchmark B com RAG.
7. Consolidacao de resultados, analise e relatorio final.
8. Revisao de reproducibilidade e transparencia de IA.

## Criterios De Sucesso

- Open WebUI acessivel localmente.
- Knowledge criada com documento unico substantivo de 403 paginas.
- Tres modelos <=1B executados.
- Benchmark A completo: 5 prompts x 3 modelos.
- Benchmark B completo: 10 perguntas x 3 modelos.
- Relatorio contem versoes, prompts, parametros, resultados, etica, transparencia e ligacao com aulas.
