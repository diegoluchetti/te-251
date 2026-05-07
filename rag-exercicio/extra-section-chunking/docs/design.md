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

## KPIs Inspirados Em Neural Computer

O plano extra incorpora tres KPIs avancados para avaliar eficiencia, estabilidade e confiabilidade do RAG:

| KPI | Traducao para RAG | Como medir |
|---|---|---|
| Effective Memory Efficiency | Capacidade de combinar multiplas secoes recuperadas sem perder fatos | Perguntas que exigem fatos espalhados em 2-3 secoes |
| Context Isolation / Drift Rate | Fidelidade ao contexto recuperado, sem contaminar a resposta com conhecimento interno nao suportado | Marcar drift quando a resposta contradiz ou extrapola os trechos recuperados |
| Prompting Efficiency and System Adherence | Manutencao de regras instaladas no prompt ao longo de muitas perguntas | Medir aderencia a formato fixo de resposta e citacao |

Esses KPIs complementam a nota 1-3 do Benchmark B. A diferenca e que eles analisam nao apenas se a resposta parece correta, mas se o sistema se comporta como uma maquina de raciocinio estavel sobre memoria externa.

## Ferramenta PDF Candidata

Stirling PDF foi adicionado como opcao local/self-hosted para apoiar esta trilha futura. O uso mais promissor e:

- verificar se o PDF precisa de OCR antes da extracao;
- dividir paginas ou intervalos para depuracao manual;
- comprimir/copiar artefatos de entrega sem alterar o corpus fonte;
- comparar extracao de texto gerada pela ferramenta com o parser Python planejado.

Para preservar rastreabilidade, o PDF fonte em `raw/corpus/` deve continuar imutavel. Qualquer saida gerada pelo Stirling PDF deve ir para `extra-section-chunking/raw/` ou para uma pasta temporaria documentada.
