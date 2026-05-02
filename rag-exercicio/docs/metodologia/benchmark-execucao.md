# Execucao Dos Benchmarks

## Parametros Fixos Recomendados

Usar mesmos parametros em todos os modelos para comparabilidade:

| Parametro | Valor inicial | Justificativa |
|---|---:|---|
| Temperature | 0.2 | Reduz variancia em respostas avaliativas |
| Top P | 0.9 | Mantem alguma flexibilidade sem respostas muito abertas |
| System prompt | Neutro e igual para todos | Evita favorecer um modelo |
| Idioma | Portugues, exceto traducao pedida | Aderente ao enunciado |

System prompt recomendado:

```text
Responda de forma objetiva, tecnica e fiel ao contexto disponivel. Quando usar RAG, baseie a resposta apenas nos trechos recuperados. Se a evidencia nao for suficiente, diga que nao ha evidencia suficiente.
```

## Benchmark A - Sem RAG

Fonte dos prompts: `src/benchmark/benchmark_a_prompts.json`.

Procedimento:

1. Abrir chat fora da Knowledge ou garantir que RAG esteja desligado.
2. Selecionar modelo.
3. Aplicar prompts A1-A5 sem alterar dificuldade.
4. Medir latencia aproximada com relogio.
5. Salvar resposta completa em `raw/benchmark_outputs/`.
6. Registrar linha em `reports/results.csv`.
7. Adicionar evento no JSONL do modelo em `memory/`.

Escala A:

- 1: inutil ou incorreto.
- 2: parcialmente correto, com lacunas graves.
- 3: aceitavel, mas incompleto.
- 4: bom e coerente.
- 5: excelente, claro e tecnicamente correto.

## Benchmark B - Com RAG

Fonte das perguntas: `src/benchmark/benchmark_b_questions.csv`.

Procedimento:

1. Abrir chat usando a Knowledge `TE-251`.
2. Selecionar modelo.
3. Aplicar perguntas B1-B10.
4. Medir latencia aproximada.
5. Salvar resposta completa e, quando visivel, trecho/chunk recuperado.
6. Registrar linha em `reports/results.csv`.
7. Adicionar evento no JSONL do modelo em `memory/`.

Escala B:

- 1: nao satisfaz evidencia ou contradiz o Part 25.
- 2: satisfaz parcialmente, mas omite requisito central ou usa evidencia fraca.
- 3: satisfaz evidencia esperada e nao contradiz o corpus.

## Nome De Arquivos De Saida

Padrao recomendado:

```text
raw/benchmark_outputs/<benchmark>_<prompt_id>_<model_id>.md
```

Exemplo:

```text
raw/benchmark_outputs/A_A1_gemma3_1b.md
```
