# Benchmark B - B1 - llama3.2:1b

## Metadata

- benchmark: B
- prompt_id: B1
- model: `llama3.2:1b`
- rag_enabled: true
- knowledge: `TE-251`
- latency_seconds: 11.389
- retrieved_pages: 357, 399, 303, 381, 335
- temperature: 0.2
- top_p: 0.9

## Question

```text
Segundo o 14 CFR Part 25, a quais aeronaves esses requisitos de aeronavegabilidade se aplicam?
```

## Rubric

```text
Deve mencionar transport category airplanes e aplicabilidade do Part 25.
```

## Retrieved Evidence

```text
[chunk 1 | page 357]
Airworthiness Standards: Transport Category Airplanes 14 CFR Appendix-F-to-Part-25(c)(3)(v)
14 CFR Appendix-F-to-Part-25(e)(1) (enhanced display) page 357 of 403

---

[chunk 2 | page 399]
Airworthiness Standards: Transport Category Airplanes 14 CFR Appendix-O-to-Part-25(a)
14 CFR Appendix-O-to-Part-25(a)(1) (enhanced display) page 399 of 403

---

[chunk 3 | page 303]
Airworthiness Standards: Transport Category Airplanes 14 CFR Appendix-F-to-Part-25(a)(3)
14 CFR Appendix-F-to-Part-25(d)(1)1. (enhanced display) page 303 of 403

---

[chunk 4 | page 381]
Airworthiness Standards: Transport Category Airplanes 14 CFR Appendix-L-to-Part-25(e)(4)
14 CFR Appendix-L-to-Part-25(e)(4) (enhanced display) page 381 of 403

---

[chunk 5 | page 335]
Airworthiness Standards: Transport Category Airplanes 14 CFR Appendix-F-to-Part-25(b)(2)(i)
14 CFR Appendix-F-to-Part-25(b)(3) (enhanced display) page 335 of 403
```

## Response

```text
Com base no contexto recuperado, os requisitos de aeronavegabilidade aplicados àquelas aeronaves específicas são:

- Transport Category Airplanes (ATCA)
- Aeronaves que operam em categorias de transporte de passageiros e carga.

Essa informação está disponível nas seções 14 CFR Appendix-F-to-Part-25(c)(3)(v) e 14 CFR Appendix-O-to-Part-25(a), que são partes específicas do Regulamento de Segurança Aeronáutica (RSA) nos Estados Unidos.
```

## Score

- score: 3
- scale: 1-3
- justification: Resposta satisfaz evidencias principais da rubrica.
