# Modelos <=1B

## Criterio

O enunciado exige pelo menos tres modelos de inferencia, cada um com no maximo 1 bilhao de parametros. A selecao prioriza modelos disponiveis no Ollama, conversacionais/instruction-tuned e leves para execucao local.

## Modelos Selecionados

| Modelo academico | ID Ollama | Parametros | Status local | Comando |
|---|---|---:|---|---|
| Qwen2.5 0.5B Instruct | `qwen2.5:0.5b` | 0.5B | Baixado localmente | `ollama run qwen2.5:0.5b` |
| Gemma 3 1B IT | `gemma3:1b` | 1B | Baixado localmente | `ollama run gemma3:1b` |
| Llama 3.2 1B Instruct | `llama3.2:1b` | 1B | Baixado localmente | `ollama run llama3.2:1b` |

## Evidencia Local

Comando executado:

```powershell
ollama list
```

Resultado relevante verificado:

- `qwen2.5:0.5b` presente localmente, ID `a8b0c5157701`, tamanho aproximado 397 MB.
- `gemma3:1b` presente localmente, tamanho aproximado 815 MB.
- `llama3.2:1b` presente localmente, ID `baf6a787fdff`, tamanho aproximado 1.3 GB.

## Politica De Substituicao

Se algum modelo alvo nao rodar no hardware local:

1. Registrar erro completo em `raw/benchmark_outputs/`.
2. Registrar tentativa em `memory/<modelo>.jsonl`.
3. Escolher substituto <=1B somente apos verificar ID, parametros e disponibilidade.
4. Atualizar `vault/design-decisions.md`, `vault/ferramentas-modelos-skills.md` e relatorio.

## Referencias

- Qwen2.5 0.5B no Ollama: https://ollama.com/library/qwen2.5:0.5b
- Gemma 3 1B no Ollama: https://ollama.com/library/gemma3:1b
- Llama 3.2 no Ollama: https://ollama.com/library/llama3.2
