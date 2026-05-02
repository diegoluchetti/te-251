# Benchmark B - B5 - gemma3:1b

## Metadata

- benchmark: B
- prompt_id: B5
- model: `gemma3:1b`
- rag_enabled: true
- knowledge: `TE-251`
- latency_seconds: 14.075
- retrieved_pages: 357, 219, 381, 235, 335
- temperature: 0.2
- top_p: 0.9

## Question

```text
Como o Part 25 aborda cargas estruturais para projeto de aeronaves de transporte?
```

## Rubric

```text
Deve mencionar loads, structural design criteria, limit/ultimate quando recuperado.
```

## Retrieved Evidence

```text
[chunk 1 | page 357]
Airworthiness Standards: Transport Category Airplanes 14 CFR Appendix-F-to-Part-25(c)(3)(v)
14 CFR Appendix-F-to-Part-25(e)(1) (enhanced display) page 357 of 403

---

[chunk 2 | page 219]
(c) Service experience of aircraft with similar powerplant configurations;
(d) Analysis.
(a) Be of a kind and design appropriate to its intended function;
14 CFR Part 25 (up to date as of 4/30/2026)
Airworthiness Standards: Transport Category Airplanes 14 CFR 25.1203(b)(3)
14 CFR 25.1301(a) (enhanced display) page 219 of 403

---

[chunk 3 | page 381]
Airworthiness Standards: Transport Category Airplanes 14 CFR Appendix-L-to-Part-25(e)(4)
14 CFR Appendix-L-to-Part-25(e)(4) (enhanced display) page 381 of 403

---

[chunk 4 | page 235]
independently connected to the carburetor inlet pressure to avoid erroneous readings.
(a) Electrical system capacity. The required generating capacity, and number and kinds of power sources
must—
(1) Be determined by an electrical load analysis; and
14 CFR Part 25 (up to date as of 4/30/2026)
Airworthiness Standards: Transport Category Airplanes 14 CFR 25.1337(a)(1)
14 CFR 25.1351(a)(1) (enhanced display) page 235 of 403

---

[chunk 5 | page 335]
Airworthiness Standards: Transport Category Airplanes 14 CFR Appendix-F-to-Part-25(b)(2)(i)
14 CFR Appendix-F-to-Part-25(b)(3) (enhanced display) page 335 of 403
```

## Response

```text
O Part 25 aborda cargas estruturais para projeto de aeronaves de transporte através de diversas seções e regulamentos, incluindo:

*   **Airworthiness Standards: Transport Category Airplanes 14 CFR Appendix-F-to-Part-25(e)(1) (enhanced display)**:  O regulamento exige que a carga estrutural seja determinada por uma análise de carga.
*   **14 CFR Part 25 (up to date as of 4/30/2026)**:  O regulamento estabelece requisitos específicos para o design de aeronaves de transporte, incluindo a necessidade de garantir que a carga estrutural seja independente do sistema de combustível.
*   **14 CFR 25.1337(a)(1) (enhanced display)**:  O regulamento exige que a carga estrutural seja determinada por uma análise de carga.
*   **14 CFR 25.1351(a)(1) (enhanced display)**:  O regulamento exige que a
```

## Score

- score: 2
- scale: 1-3
- justification: Resposta aproveita contexto, mas evidencia/rubrica ficam parciais.
