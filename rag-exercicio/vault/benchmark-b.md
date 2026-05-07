# Benchmark B - RAG No Corpus

## Condicao

Executar com Knowledge/RAG acoplado ao corpus unico `raw/corpus/14_cfr_part_25_2026-04-30.pdf`.

## Perguntas

Criar no minimo 10 perguntas cujas respostas estejam suportadas pelo documento de 403 paginas. Distribuir perguntas por secoes diferentes do Part 25 para avaliar recuperacao alem de busca superficial.

**Idioma (2026-05):** texto canónico em **ingles** em `src/benchmark/benchmark_b_prompts_en.json` e `benchmark_b_questions.csv`; `benchmark_b_results.json` alinhado apos `migrate_benchmark_b_to_english.py`. Rota 1: `run_route1_benchmark_b_openwebui.py`; Rota 2: reexecutar `studio_route2_eval_batch.py`.

## Rubrica Recomendada

Escala 1-3 por pergunta/modelo:

- 1: nao responde ou contradiz evidencia central.
- 2: responde parcialmente, mas omite evidencia importante ou cita trecho fraco.
- 3: responde corretamente e satisfaz evidencia esperada.

## Evidencia

Sempre que possivel, registrar se o chunk citado/visivel corresponde ao trecho correto do corpus.

## Template

Usar `src/benchmark/benchmark_b_questions.csv` para preparar perguntas e gabarito/rubrica.

## Parametros De Execucao

- Knowledge: `TE-251`.
- RAG: ligado.
- Temperature: 0.2.
- Top P: 0.9.
- System prompt: igual para todos os modelos, instruindo fidelidade aos trechos recuperados.
- Ordem: executar B1-B10 para cada modelo.

## Registro

Para cada resposta:

1. salvar output bruto em `raw/benchmark_outputs/B_<prompt_id>_<model_id>.md`;
2. copiar trecho/chunk citado quando visivel;
3. preencher `reports/results.csv`;
4. anexar evento no JSONL do modelo em `memory/`;
5. registrar falhas de recuperacao no `vault/log.md`.

## Falhas A Classificar

- Recuperacao ausente: modelo responde sem evidencia.
- Recuperacao errada: chunk visivel nao suporta resposta.
- Resposta parcial: evidencia certa, resposta incompleta.
- Alucinacao: resposta contradiz o Part 25.
- Boa resposta: resposta correta com evidencia adequada.
