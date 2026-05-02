# Corpus RAG

## Politica De Corpus

- Dominio: setor aeronautico.
- Fonte: documentos publicos, abertos ou autorizados.
- Proibido: dados classificados do ITA, dados de empregadores, dados pessoais de terceiros sem base legal e anonimizacao.

## Fonte Escolhida

O corpus da Knowledge sera composto por um unico documento substantivo:

- `raw/corpus/14_cfr_part_25_2026-04-30.pdf`
- Titulo/conteudo: Title 14 - Aeronautics and Space, FAA, Part 25 Airworthiness Standards: Transport Category Airplanes.
- Tamanho informado para o exercicio: 403 paginas.
- Justificativa: documento unico, extenso e diretamente conectado ao setor aeronautico; bom para testar recuperacao em corpus longo sem diluir a avaliacao entre fontes heterogeneas.

## Registro De Fontes

| Arquivo | Origem | Licenca/uso | Paginas/texto aprox. | Usado na Knowledge | Observacoes |
|---|---|---|---:|---|---|
| `raw/corpus/14_cfr_part_25_2026-04-30.pdf` | FAA / eCFR, 14 CFR Part 25, atualizado em 2026-04-30 | Documento regulatorio publico dos EUA; confirmar citacao final no relatorio | 403 | Sim, planejado | Corpus unico para Knowledge do Open WebUI |

## Implicacoes Para Benchmark B

- As 10 perguntas devem cobrir secoes diferentes do Part 25 para evitar benchmark trivial.
- A rubrica deve exigir mencao a requisitos, definicoes ou criterios tecnicos presentes no documento.
- Quando o Open WebUI exibir fontes/chunks, registrar se o trecho recuperado corresponde a secao correta.

## Knowledge Open WebUI

- Nome criado: `TE-251`.
- Descricao: `Knowledge base about 14 CFR Part 25`.
- Arquivo importado: `14_cfr_part_25_2026-04-30.pdf`.
- Evidencia: `raw/screenshots/knowledge-base-openwebUI.png`.
- Parametros de chunking/retrieval: defaults do Open WebUI, nao alterados nesta entrega.
- Observacao: API local de Knowledge/files exige autenticacao; endpoints sem token retornaram `401 Unauthorized`, entao os parametros internos nao foram extraidos programaticamente.
