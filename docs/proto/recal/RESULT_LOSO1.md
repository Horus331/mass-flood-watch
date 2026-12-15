# Leave-one-storm-out calibration (LOSO1): result, 15 Dec 2026

Pre-registration: `PREREG_LOSO1.md`. Code (frozen with it): `proto/loso_eval.py`. Raw: `loso_eval.json`, `loso_eval.md`.
Runs: `loso_v1/loso1_<storm>_<combo>` (200 runs, 8 combinations x 25 storms) plus the deployed `inflow_v1/inf1_<storm>_base` (cn88_i20).

**Verdict as pre-registered: not adopted.** The deployed runoff settings stay (CN multiplier 0.88, soak-in 2.0 mm/h).

| check | result | pass |
|---|---|---|
| A1 LOSO 3 % prediction rate, held-out 23 | 22.4 % (22/98) vs deployed 23.5 % (23/98) | no |
| A2 no held-out storm loses a site | aug2020b -1, sep2018w -2, sep2021 -1 | no |
| A3 all-25 choice cn80_i38 flags <= 1.05x | 57 vs 244 segments, lift 13.4 vs 10.1 | yes |

Mo's question (13 Dec, why tune on Sept 2023 only): Sept 2023 alone picks 0.80 / 3.8 mm/h (22 of 98 held-out); Aug 2021 alone picks the
deployed 0.88 / 2.0 (23 of 98). Every fold except the one leaving out sep2023 picks 0.80 / 3.8, so the choice is stable across storms;
tuning on other storms does not give a better model.

Across all 9 combinations the 3 % rate stays between 21 and 24 of 98, inside noise. This agrees with RECAL1: the runoff settings are not
what limits the model. What they do move is the red line: from 2 of 98 sites with 57 roads flagged to 12 of 98 with 567, at about the same
lift (deployed: 6 of 98, 244). A single fixed rule hides that trade-off, so it will be reported as a curve (BACKLOG).
SMAP: no CN bias tracks storm wetness (one choice in 24 of 25 folds), so the condition to reopen SMAP is not met. SMAP stays data only.
