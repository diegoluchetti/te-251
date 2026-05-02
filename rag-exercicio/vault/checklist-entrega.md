# Checklist De Entrega

## Ambiente

- [x] Docker version registrado.
- [x] Ollama version registrado.
- [x] Open WebUI subido e acessivel em `http://localhost:3000`.
- [x] Screenshot de modelos salvo em `raw/screenshots/models-openwebUI.png`.

## Modelos

- [x] `qwen2.5:0.5b` baixado.
- [x] `gemma3:1b` baixado.
- [x] `llama3.2:1b` baixado.
- [x] Tres modelos testados via prompt curto antes do benchmark.
- [ ] IDs e quantizacao registrados no relatorio.

## Knowledge

- [x] Knowledge `TE-251` criada.
- [x] `14_cfr_part_25_2026-04-30.pdf` importado.
- [x] Screenshot da Knowledge salvo em `raw/screenshots/knowledge-base-openwebUI.png`.
- [x] Chunk size, overlap e parametros registrados como defaults do Open WebUI, nao alterados; API sem token retornou `401 Unauthorized`.

## Benchmark A

- [x] 15 execucoes feitas: 5 prompts x 3 modelos.
- [x] RAG desligado.
- [x] Outputs salvos em `raw/benchmark_outputs/`.
- [x] `reports/results.csv` preenchido.
- [x] `memory/*.jsonl` atualizado.

## Benchmark B

- [x] 30 execucoes feitas: 10 perguntas x 3 modelos.
- [x] RAG ligado com Knowledge correta.
- [x] Evidencia/chunk registrado quando visivel.
- [x] Score 1-3 preenchido.
- [x] Falhas classificadas quando ocorrerem.

## Relatorio

- [x] Relatorio Markdown completo com resumo dos benchmarks e limitacao/extra futuro.
- [ ] PDF exportado.
- [x] README de reproducao finalizado.
- [x] Ferramentas de IA e transparencia preenchidas.
- [x] Etica/dados revisados.

## Extra Futuro

- [x] Estrutura `extra-section-chunking/` criada como backlog para chunking por secao.

## Git

- [ ] Git inicializado no diretorio pai `te-251`.
- [ ] Remote `https://github.com/diegoluchetti/te-251.git` configurado.
- [ ] Pasta `rag-exercicio/` commitada.
