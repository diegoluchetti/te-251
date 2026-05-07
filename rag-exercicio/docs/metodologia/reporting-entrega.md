# Reporting E Entrega

## Artefatos Finais

| Artefato | Caminho planejado | Fonte |
|---|---|---|
| Relatorio Markdown | `reports/TE251_2026-1_2E_diegolr_relatorio.md` | Vault, CSV, outputs |
| Relatorio PDF | `reports/TE251_2026-1_2E_diegolr_relatorio.pdf` | Export do Markdown |
| README curto | `reports/TE251_2026-1_2E_diegolr_README.md` | Ambiente e reproducao |
| Tabela CSV | `reports/results.csv` | Benchmarks A/B |
| Screenshots | `raw/screenshots/` | Open WebUI Connections e Knowledge |
| Outputs brutos | `raw/benchmark_outputs/` | Respostas por modelo/prompt |

## Checklist Do Relatorio

- Objetivo e contexto do exercicio.
- Ligacao com aulas: LLMs, tokens/contexto, prompt engineering, SFT vs RAG, Open WebUI.
- Ambiente: SO, Docker, Ollama, Open WebUI, modelos e quantizacao.
- Corpus: origem, licenca/uso, motivo do Part 25, 403 paginas.
- Metodologia Benchmark A e B.
- Tabelas de resultados.
- Analise comparativa dos modelos.
- Etica e dados.
- Ferramentas de IA e transparencia.
- Limitacoes e proximos passos.

## Consistencia Entre Arquivos

Antes de finalizar, verificar que:

- `reports/results.csv` tem 45 linhas esperadas: 15 do Benchmark A e 30 do Benchmark B.
- Cada linha do CSV aponta para um output bruto quando ja executada.
- Cada modelo tem eventos no respectivo `memory/*.jsonl`.
- `vault/log.md` registra marcos de ambiente, Knowledge, Benchmark A, Benchmark B e relatorio.
- Screenshots minimos existem em `raw/screenshots/`.

