# Benchmark B - B4 - gemma3:1b

## Metadata

- benchmark: B
- prompt_id: B4
- model: `gemma3:1b`
- rag_enabled: true
- knowledge: `TE-251`
- latency_seconds: 14.784
- retrieved_pages: 29, 111, 38, 298, 298
- temperature: 0.2
- top_p: 0.9

## Question

```text
Quais tipos de requisitos de desempenho de decolagem ou pouso aparecem no Part 25?
```

## Rubric

```text
Deve mencionar takeoff/landing performance e condicoes especificadas.
```

## Retrieved Evidence

```text
[chunk 1 | page 29]
of this section. The available propulsive thrust must correspond to engine power or thrust, not exceeding
the approved power or thrust less—
(1) Installation losses; and
(2) The power or equivalent thrust absorbed by the accessories and services appropriate to the
particular ambient atmospheric conditions and the particular flight condition.
(d) Unless otherwise prescribed, the applicant must select the takeoff, en route, approach, and landing
configurations for the airplane.
(e) The airplane configurations may vary with weight, altitude, and temperature, to the extent they are
compatible with the operating procedures required by paragraph (f) of this section.
(f) Unless otherwise prescribed, in determining the accelerate-stop distances, takeoff flight paths, takeoff
distances, and landing distances, changes in the airplane's configuration, speed, power, and thrust, must
be made in accordance with procedures established by the applicant for operation in service.

---

[chunk 2 | page 111]
Where:
t1 is the initial integration time,
t2 is the final integration time, and
a(t) is the total acceleration vs. time curve for the head strike, and where
(b) Each seat type design approved for crew or passenger occupancy during takeoff and landing must
successfully complete dynamic tests or be demonstrated by rational analysis based on dynamic tests of
a similar type seat, in accordance with each of the following emergency landing conditions. The tests
must be conducted with an occupant simulated by a 170-pound anthropomorphic test dummy, as defined
by 49 CFR Part 572, Subpart B, or its equivalent, sitting in the normal upright position.
(1) A change in downward vertical velocity (Δ v) of not less than 35 feet per second, with the airplane's
longitudinal axis canted downward 30 degrees with respect to the horizontal plane and with the
wings level. Peak floor deceleration must occur in not more than 0.08 seconds after impact and
must reach a minimum of 14g.

---

[chunk 3 | page 38]
(1) The segments must be clearly defined and must be related to the distinct changes in the
configuration, power or thrust, and speed;
(2) The weight of the airplane, the configuration, and the power or thrust must be constant throughout
each segment and must correspond to the most critical condition prevailing in the segment;
(3) The flight path must be based on the airplane's performance without ground effect; and
(4) The takeoff path data must be checked by continuous demonstrated takeoffs up to the point at
which the airplane is out of ground effect and its speed is stabilized, to ensure that the path is
conservative relative to the continous path.
The airplane is considered to be out of the ground effect when it reaches a height equal to its wing
span.
(e) For airplanes equipped with standby power rocket engines, the takeoff path may be determined in
accordance with section II of appendix E.
(a) Takeoff distance on a dry runway is the greater of—

---

[chunk 4 | page 298]
must have a positive slope at all points of the airborne portion and at no point must it lie above the
takeoff path specified in paragraph (a) of this section.
(3) Takeoff distance. The takeoff distance must be the horizontal distance along the one-engine-inoperative
take off path determined in accordance with paragraph (2)(a) from the start of the takeoff to the point
where the airplane attains a height of 50 feet above the takeoff surface for reciprocating-engine-powered
airplanes and a height of 35 feet above the takeoff surface for turbine-powered airplanes.
(4) Maximum certificated takeoff weights. The maximum certificated takeoff weights must be determined at
all altitudes, and at ambient temperatures, if applicable, at which performance credit is to be applied and
may not exceed the weights established in compliance with paragraphs (a) and (b) of this section.
(a) The conditions of paragraphs (2)(b) through (d) must be met at the maximum certificated takeoff
weight.

---

[chunk 5 | page 298]
(c) The takeoff path with all engines operating, but without the use of standby power, must reflect a
conservatively greater overall level of performance than the one-engine-inoperative takeoff path
established in accordance with paragraph (a) of this section. The margin must be established by the
Administrator to insure safe day-to-day operations, but in no case may it be less than 15 percent. The
all-engines-operating takeoff path must be determined by a procedure consistent with that
established in complying with paragraph (a) of this section.
(d) For reciprocating-engine-powered airplanes, the takeoff path to be scheduled in the Airplane Flight
Manual must represent the one-engine-operative takeoff path determined in accordance with
paragraph (a) of this section and modified to reflect the procedure (see paragraph (6)) established
by the applicant for flap retraction and attainment of the en route speed. The scheduled takeoff path
```

## Response

```text
De acordo com o Part 25, os seguintes tipos de requisitos de desempenho de decolagem ou pouso aparecem:

*   **Configurações de decolagem e pouso:** As configurações de decolagem e pouso devem corresponder ao poder ou thrust aprovado, não excedendo o poder ou thrust menos do que (1) perdas de instalação, e (2) o poder ou thrust equivalente absorvido pelos acessórios e serviços apropriados para as condições ambientais particulares e as condições de voo.
*   **Condições de segurança:** As configurações de decolagem e pouso devem ser selecionadas para as configurações de decolagem, pouso em voo, aproximação e pouso, em conformidade com as instruções de procedimento estabelecidas em paragraph (f) desta seção.
*   **Procedimentos estabelecidos pelo aplicador:** As configurações de decolagem e pouso podem variar com peso, altitude e temperatura, dentro das condições compatíveis com as procedimentos operacionais exigidos por paragraph (f) desta seção.
```

## Score

- score: 2
- scale: 1-3
- justification: Resposta aproveita contexto, mas evidencia/rubrica ficam parciais.
