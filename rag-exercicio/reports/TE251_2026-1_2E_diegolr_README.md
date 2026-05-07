# README De Reproducao - TE251 2026.1 Segunda Entrega

**Responsavel:** Diego Luchetti Rego

## Ambiente

- SO: Windows 10/11.
- Docker: 29.2.0.
- Ollama: 0.21.0.
- Open WebUI: executar via Docker e registrar versao final apos subida.

## Comandos Principais

Testar modelos locais:

```powershell
ollama run qwen2.5:0.5b
ollama run gemma3:1b
ollama run llama3.2:1b
```

Subir Open WebUI conectado ao Ollama local, caso o container ainda nao exista:

```powershell
docker run -d -p 3000:8080 `
  --add-host=host.docker.internal:host-gateway `
  -v open-webui:/app/backend/data `
  --name open-webui `
  --restart always `
  ghcr.io/open-webui/open-webui:main
```

Se o container ja existir:

```powershell
docker start open-webui
```

Acessar:

```text
http://localhost:3000
```

Validacao executada:

- Container `open-webui` saudavel.
- `http://localhost:3000` respondeu HTTP 200.
- Container acessou Ollama via `host.docker.internal:11434` e enxergou 24 modelos.
- Screenshot da lista de modelos salvo em `raw/screenshots/models-openwebUI.png`.

## Knowledge

Knowledge criada no Open WebUI:

- Nome: `TE-251`
- Descricao: `Knowledge base about 14 CFR Part 25`
- Screenshot: `raw/screenshots/knowledge-base-openwebUI.png`

```text
raw/corpus/14_cfr_part_25_2026-04-30.pdf
```

## Benchmarks

- Benchmark A: usar `src/benchmark/benchmark_a_prompts.json`, sem RAG.
- Benchmark B: usar `src/benchmark/benchmark_b_questions.csv`, com RAG.
- Consolidar resultados em `reports/results.csv`.
- Salvar respostas em `raw/benchmark_outputs/`.
- Salvar screenshots em `raw/screenshots/`.

## Secrets

Nao ha chaves ou secrets neste projeto. Se alguma API key for usada no futuro, registrar apenas o nome da variavel de ambiente, nunca o valor.

