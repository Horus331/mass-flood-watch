# Leave-one-storm-out calibration (LOSO1): pre-registration (13 Dec 2026, ~11:00 UTC, before any LOSO run)

Frozen before any run in `loso_v1` exists. Changes go in dated amendments written before the numbers they could affect. The scoring code
(`proto/loso_eval.py`, with its selftest) is frozen with this file.

## 1. Question

Mo (13 Dec): why is the model tuned on Sept 2023 only, and would another storm give a better model? The deployed curve-number factor (0.88)
was fitted on Sept 2023 Leominster. RECAL1 (`RESULT_RECAL1.md`) retuned on two storms and found no held-out gain, but it never let every
storm take a turn as the test. This round asks whether settings chosen with each storm left out in turn beat the deployed settings on the
storm that was left out.

## 2. Settings and runs

- Grid (3 × 3, inside RECAL1's pre-registered ranges): curve-number factor `LF_CN_SCALE` 0.80, 0.88, 0.96 × constant soak-in
  `LF_INFIL_MMH` 1.3, 2.0, 3.8 mm/h. Deployed = 0.88 / 2.0 (`cn88_i20`). Everything else as deployed (impervious NLCD, crossings as deployed).
- Storms: the 25 non-locked storms (development sep2023 and aug2021, plus the held-out 23), boxes and hours as in
  `proto/turing/plans/inflow_v1.json`.
- The deployed combination's 25 runs are the river-inflow test's base runs (`docs/proto/inflow/inflow_v1`, CPU on Turing, pin
  `c062fd63644c70b0a2e68c2d9f0fa056681694d3`). The other 8 combinations × 25 storms = 200 runs use the same plan settings, the same pin and the
  same CPU solver (`proto/turing/plans/loso_v1.json`, made and checked by `python proto/turing/loso_plan.py make`).
- Locked storms (`PROTOCOL.md`) are not run, read or used in any fold.

## 3. Folds (PROTOCOL v2 §2 LOSO)

For each of the 25 storms *t*: on the other 24, choose the combination with the most pooled report sites caught at 3 % flagged, among
combinations whose pooled rule-flagged segments (`p_close ≥ 0.5`) on those 24 are at most **1.2 ×** the deployed combination's. Ties:
deployed first, then the CN factor closest to 0.88, then soak-in closest to 2.0, then fewest flags. Storm *t* is then scored with its fold's choice.
The **all-25 choice** is the same rule applied to all 25 storms. It is the setting that would go live.

## 4. Decision (held-out 23; development storms reported only)

Adopted only if all hold:
- **A1.** LOSO site hits at 3 % pooled over the held-out 23 are **at least 1 more** than the deployed setting's (98 sites).
- **A2.** **No held-out storm loses a site** at 3 % under LOSO (Mo's rule of 13 Dec: small gains count, losses do not).
- **A3.** The all-25 choice, on the held-out 23: rule-flagged segments ≤ **1.05 ×** deployed, and pooled rule lift (site hits at the rule ÷
  chance site hits) **≥ deployed's**.
- **A4.** If A1–A3 pass and the all-25 choice is not the deployed one, it is checked once on the 81 District 4–6 transfer storms (RECAL1's
  H3, CN factor and soak-in only, as in RECAL1 amendment 2): pooled site hits at 3 % not lower and pooled rule lift not lower than the
  deployed runs there (`rc1h3_d`). These storms are not used for any choice.
If the all-25 choice is the deployed setting, nothing changes and the round says so.

**Reported, not part of the decision:** each fold's choice (does it change from storm to storm?); the combination that Sept 2023 alone
would pick, and that Aug 2021 alone would pick, with their held-out 23 site hits (this answers Mo's question directly); every combination's
held-out 23 hits and flags.

## 5. Expectation (written before any run)

RECAL1 found the runoff settings are not what limits the model (no held-out gain on 111 storms; the 2-storm winner reached more sites only
by flagging 40 % more roads). A small LOSO change or no change is the likely result. The value of the round is the answer to Mo's
question, whichever way it goes.

## 6. Process

- Queue: `loso1_runs_a` and `loso1_runs_b` (`run_inlets`, PLAN `proto/turing/plans/loso_v1.json`, PIN as above, partition `long`), then
  `loso1_collect` (`collect_scores`) to `docs/proto/recal/loso_v1/`. Turing priority: the culvert test (`cv1_*`) goes first.
- A run that fails for a technical reason is rerun unchanged under a new queue id. Until all 225 runs have scores, the verdict is "incomplete".
- `python proto/loso_eval.py` writes `loso_eval.json` / `.md`; the verdict goes to `RESULT_LOSO1.md` whatever it is.

## 7. Limits

- 98 held-out sites: a one-site gain cannot be told apart from chance. A1 asks only that LOSO does not do worse and gains something.
- Using the held-out 23 inside folds makes them training data for other folds (PROTOCOL v2 allows this for LOSO). The untouched checks
  are A4 (Districts 4–6) and the new storms that the flood-event database work adds as a final set.
