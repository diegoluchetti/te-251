# Knowledge Open WebUI

## Objetivo

Criar uma Knowledge no Open WebUI usando um unico documento aeronautico substantivo:

- `raw/corpus/14_cfr_part_25_2026-04-30.pdf`
- FAA 14 CFR Part 25, Airworthiness Standards: Transport Category Airplanes
- 403 paginas

## Configuracao Planejada

| Campo | Valor planejado | Motivo |
|---|---|---|
| Nome da Knowledge | `TE-251` | Nome real criado no Open WebUI |
| Documento | `14_cfr_part_25_2026-04-30.pdf` | Corpus unico escolhido |
| RAG no Benchmark A | Desligado | Exigencia do enunciado |
| RAG no Benchmark B | Ligado | Avaliar recuperacao no corpus |
| Chunk size | Default do Open WebUI, nao alterado | Enunciado pede discutir chunk/contexto |
| Overlap | Default do Open WebUI, nao alterado | Afeta recuperacao e redundancia |
| Embedding/retrieval | Default do Open WebUI, nao alterado | Rastreabilidade |

## Procedimento Manual

1. Subir Open WebUI e acessar `http://localhost:3000`.
2. Confirmar conexao com Ollama.
3. Criar Knowledge chamada `TE-251`.
4. Importar `raw/corpus/14_cfr_part_25_2026-04-30.pdf`.
5. Aguardar indexacao.
6. Tirar screenshot da Knowledge com arquivo importado em `raw/screenshots/`.
7. Registrar parametros visiveis em `vault/corpus-rag.md` e no relatorio.

## Execucao Registrada

Data: 2026-05-02.

- Knowledge criada com nome `TE-251`.
- Descricao visivel: `Knowledge base about 14 CFR Part 25`.
- Arquivo importado: `14_cfr_part_25_2026-04-30.pdf`.
- Screenshot salvo em `raw/screenshots/knowledge-base-openwebUI.png`.
- Versao Open WebUI via `/api/config`: `0.9.2`.
- Endpoints `/api/v1/knowledge/` e `/api/v1/files/` retornaram `401 Unauthorized` sem token de sessao; por isso os parametros internos de chunking/retrieval foram tratados como defaults da instalacao.
- Referencia de configuracao: Open WebUI documenta chunk size, chunk overlap, top-k, reranking e reindex em Admin Panel > Settings > Documents.

## Risco Tecnico

Documento de 403 paginas pode gerar recuperacao fraca se chunking for inadequado. Mitigacao:

- perguntas do Benchmark B distribuidas por secoes;
- registro de chunk citado/visivel quando Open WebUI mostrar fontes;
- analise de falhas: resposta correta sem evidencia, evidencia errada, alucinacao ou resposta parcial.
