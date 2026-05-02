# Benchmark Outputs

Guardar respostas brutas dos modelos, exportadas ou copiadas do Open WebUI.

Formato recomendado por execucao:

- Modelo
- Benchmark (`A` ou `B`)
- Prompt/pergunta
- Resposta completa
- Latencia aproximada
- Observacao de qualidade

Use `src/benchmark/output_template.md` como base para cada arquivo.

Padrao de nome:

- `A_<prompt_id>_<model_id>.md`
- `B_<prompt_id>_<model_id>.md`

Exemplo:

- `A_A1_gemma3_1b.md`
- `B_B1_qwen2_5_0_5b.md`
