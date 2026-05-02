# Design - Chunking Por Secao

## Ideia

Extrair o 14 CFR Part 25 em unidades regulatórias naturais:

- subpart;
- section id, como `25.571`;
- section title;
- texto da secao;
- referencias cruzadas;
- palavras modais, como `must`, `shall`, `may`, `unless`.

## Formato JSONL Planejado

```json
{"section_id":"25.571","subpart":"D","title":"Damage-tolerance and fatigue evaluation of structure","text":"...","cross_references":["25.613","25.619"],"modal_keywords":["must"],"source_file":"14_cfr_part_25_2026-04-30.pdf"}
```

## Comparacao Futura

Comparar:

1. Knowledge atual do Open WebUI com PDF inteiro.
2. Knowledge futura com secoes pre-processadas.

Metricas:

- top-k recupera secao correta;
- resposta cita secao correta;
- score 1-3 da rubrica;
- latencia.
