# Green-Ampt soak-in (GA1): result, 15 Dec 2026

Pre-registration: `PREREG_GA1.md`. Code (frozen with it): `proto/runoff/ga_eval.py`. Raw: `ga_eval.json`, `ga_eval.md`.
Runs: `ga_v1/ga1_<storm>_ga` (25 storms, `LF_LOSS=ga`, SSURGO soils grid widened 14 Dec so the Metrowest and Northbridge boxes fit),
deployed arm `inflow_v1/inf1_<storm>_base` (pin c062fd6). Parity reruns match the deployed runs exactly (sep2023, jul2021, sep2018).

**Verdict as pre-registered: not adopted.** G1 and G4 pass; G2 and G3 fail.

| check | Green-Ampt | deployed | pass |
|---|---|---|---|
| G1 3 % prediction rate, held-out 23 (published labels) | **29.6 % (29/98)** | 23.5 % (23/98) | yes (+6.1 points) |
| G2 no held-out storm loses a site | sep2018 and sep2019 each lose their only site | | no |
| G3 rule-flagged segments <= 1.05x, rule lift | 891 (0.70 % of roads), lift 8.1 | 244 (0.19 %), lift 10.1 | no |
| G4 gauge rise error, 22 storms | 0.285 m | 0.368 m | yes |
| red-line rate (report) | 14.3 % (14/98) | 6.1 % (6/98) | |

Gains at every budget (site hits of 98): 1 % 12 -> 15, 2 % 15.4 -> 21.4, 3 % 23 -> 29, 5 % 27.8 -> 35, 10 % 45 -> 54.
Storms gaining: jul2021 +2, jul2023 +2, jun2020 +2, aug2020b +1, jul2021b +1. Development storms (report only): sep2023 31 -> 32, aug2021 6 -> 6.8.

What it means. Green-Ampt is the first change to move the 3 % rate past the ~5-point noise line, and the gauges get closer too. It fails
because the red line (p_close >= 0.5) now flags 3.7 times as many roads, at lower lift. That is the opposite of PREREG_GA1 §6, which
expected Green-Ampt to make less runoff: it makes more on these soils, so the ranking improves and the fixed cut-off becomes too loose.
These runs were scored on published labels only, as fixed for tests already running on 14 Dec; the written-records baseline (26.8 %,
33/123) applies from the next test. Follow-up: GA2 (`PREREG_GA2.md`) re-sets only the closure cut-off on the development storms.
