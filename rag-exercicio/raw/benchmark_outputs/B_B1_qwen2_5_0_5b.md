# Benchmark B - B1 - qwen2.5:0.5b

## Metadata

- benchmark: B
- prompt_id: B1
- model: `qwen2.5:0.5b`
- rag_enabled: true
- knowledge: `TE-251`
- latency_seconds: 3.877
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
Os aeronaves que estejam sendo avaliadas para os requisitos de aeronavegabilidade no Part 25 devem ser essas:

1. Aeronaves Transportadoras (Transport Category Airplanes)
2. Aeronaves de Passagem (Passenger Airplanes)

Esses tipos de aeronaves são especificamente indicados em [chunk 3 | page 303] e [chunk 4 | page 381], onde estão mencionadas as regras específicas para essas categorias.
```

## Score

- score: 3
- scale: 1-3
- justification: Resposta satisfaz evidencias principais da rubrica.
