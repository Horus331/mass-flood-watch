# D1 duration rule, stage 2: result (scored once, 28 Nov 2026)

Rule tested (frozen in `PREREG.md`, stage 2 execution note 85b1ed662): closed = P >= 0.5 **and** over 30 cm for >= 1 h (D1),
against the current rule (P >= 0.5). Runs: District 3 radar runs with today's live settings (`docs/proto/turing/dm_<storm>_ref/`),
h30 added by post-processing only. Sites: the 29 out-of-sample sites of `DISTRICT_MAP_PREREG.md`. Numbers: `result_stage2.json`.

## Pooled over the 7 held-out storms

| Measure | Current | D1 | Bar | Result |
| --- | --- | --- | --- | --- |
| Sites hit (of 29) | 3 | 3 | retention >= 0.90 | 1.00, pass |
| Closed segments | 478 | 436 | reduction >= 0.20 | **0.09, fail** |
| Lift (site recall / share closed) | 68.3 | 74.9 | D1 >= current | pass |

**Verdict: fail (1 of 3 conditions missed).** D1 is not adopted; the live closure rule stays as it is.

## Per storm

| Storm | Closed, current | Closed, D1 | Sites hit, current / D1 | Sites |
| --- | --- | --- | --- | --- |
| jul2021 | 20 | 18 | 1 / 1 | 5 |
| sep2021 | 354 | 348 | 2 / 2 | 5 |
| sep2022 | 19 | 7 | 0 / 0 | 4 |
| jul2023 | 6 | 6 | 0 / 0 | 5 |
| aug2023 | 8 | 3 | 0 / 0 | 4 |
| aug2023b | 18 | 6 | 0 / 0 | 2 |
| aug2026 | 53 | 48 | 0 / 0 | 4 |
| sep2023 (development, reported only) | 135 | 118 | 33 / 32 | 90 |
| aug2021 (development, reported only) | 166 | 155 | 5 / 5 | 14 |

## Reading (descriptive, after scoring; nothing tuned)

- With today's live settings most closed segments stay over 30 cm for an hour or more, so a 1 h minimum removes few of them (9 % pooled).
  The large cut in stage 1 (-37 %) came from the older 20 m box runs, where the depth often touched 30 cm only between half-hourly frames.
- The reduction is concentrated on the light storms (sep2022 19 -> 7, aug2023 8 -> 3, aug2023b 18 -> 6), which have no hit sites; the
  large storm sep2021 barely changes (354 -> 348). One development hit site is lost on sep2023 (33 -> 32).
- Retention rests on 3 sites only, as stated before scoring.
- Consequence: the short-lived closures seen in the forward test are not the main source of the live model's over-closure on large storms;
  any new duration variant needs a new pre-registration.
