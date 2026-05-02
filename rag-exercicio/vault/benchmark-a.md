# Benchmark A - Model-only

## Condicao

Executar sem RAG/Knowledge. Usar mesmo modo e parametros para todos os modelos.

## Prompts Fixos

1. Em uma frase, o que e attention no contexto de Transformers?
2. Se o contexto efetivo tem 4096 tokens e cada chunk do RAG tem 512 tokens sem overlap, qual o numero maximo de chunks completos no contexto, assumindo que ~500 tokens sao system e instrucoes? Justifique o raciocinio em ate 4 frases.
3. Traduza para ingles: "A avaliacao de sistemas RAG exige referencias e metricas alinhadas ao caso de uso." Depois, enumere 3 topicos a verificar num relatorio cientifico.
4. Cite 3 diferencas praticas entre fine-tuning supervisionado e RAG, sem usar tabelas.
5. Explique, em 5-7 linhas, por que a codificacao de tokens afeta o custo e o contexto, para um API pago baseado em tokens.

## Metricas

- Resposta completa.
- Latencia aproximada ate resposta completa.
- Nota subjetiva 1-5 para utilidade/coerencia.
- Justificativa curta opcional por celula.

## Parametros De Execucao

- RAG/Knowledge: desligado.
- Temperature: 0.2.
- Top P: 0.9.
- System prompt: igual para todos os modelos.
- Ordem: executar A1-A5 para cada modelo, mantendo a mesma configuracao.

## Registro

Para cada resposta:

1. salvar output bruto em `raw/benchmark_outputs/A_<prompt_id>_<model_id>.md`;
2. preencher `reports/results.csv`;
3. anexar evento no JSONL do modelo em `memory/`;
4. registrar problemas no `vault/log.md`.

## Criterio 1-5

- 1: incorreto ou inutil.
- 2: parcialmente correto com falhas graves.
- 3: aceitavel, mas incompleto.
- 4: bom, coerente e util.
- 5: excelente, claro e tecnicamente correto.
