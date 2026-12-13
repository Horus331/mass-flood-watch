# Culverts sized to the real barrel (LF_BREACH_SIZED): pre-registration (13 Dec 2026, ~10:45 UTC, before any run)

Frozen before any sized run exists. Nothing below changes after a result is seen; changes go in dated amendments, written before the
numbers they could affect.

## 1. Why

The model opens a 3×3-cell notch (60 m × 60 m) through the road fill at every mapped stream crossing, cut to the lowest ground within
40 m. That lets water pass under every road as if each culvert were as big as the gap the lidar shows. A small culvert in a real storm
passes much less: water ponds upstream and can go over the road. This is one of the gaps Mo named (13 Dec): "we know what the model is
missing but don't implement it". The code to fix it exists and has never been tested on District 3: `sized_notch` in
`sim/colab/w9_lisflood.py` (LF_BREACH_SIZED=1). Where the survey gives a culvert's shape, span and rise, the notch is cut no lower than
the culvert's invert (crest − fill − rise), and given the Manning n at which it passes the barrel's HDS-5 capacity at headwater = rise
(`sim/infra/culvert.py`). Crossings without a size, and bridges, keep the default opening.

## 2. Arms (one factor)

- **base**: the 25 base runs already made for the river-inflow test (`docs/proto/inflow/inflow_v1`, `inf1_<cat>_base`, plan
  `proto/turing/plans/inflow_v1.json`, pin `c062fd63644c70b0a2e68c2d9f0fa056681694d3`, CPU on Turing via `run_inlets.slurm`). These are the
  live settings: CN × 0.88, AMC II, LF_INFIL_MMH=2, LF_NOTCH_FIX=1, LF_CHAN_ENFORCE=1, LF_PHASE=1, PROTO_RES_CONSISTENT=1,
  PROTO_RC_START_H=rain, deployed crossings file `docs/network/crossings_all.json`. Their scores exist and were already reported
  (`docs/proto/inflow/RESULT.md`); the base arm is not rerun.
- **sized**: the same 25 runs with `LF_BREACH_SIZED=1` and nothing else changed, at the **same pin**, on the same CPU solver
  (`proto/turing/plans/culvert_v1.json`, made by `python proto/turing/culvert_plan.py make`, which asserts that every task equals its
  base task plus LF_BREACH_SIZED=1). CPU runs are used because the GPU solver gave two different answers for the same input on different
  nodes (`docs/proto/culvert_sizes/RESULT.md`, rerun note); the CPU parity solver does not have that problem.
- Sizes: the deployed `crossings_all.json` (statewide 5,231 crossings with shape and rise; 942 in District 3). The D1 file
  (`crossings_d1.json`, corrected NAACC positions plus D1 and city sizes) is **not** used: it moves culvert positions too, which failed its
  own no-harm test (`docs/proto/naacc/RESULT_XV2.md`), and would make this a two-factor change.
- No recalibration. CN × 0.88 stays as it is.

## 3. Storms

- **Decision set:** the held-out 23 (`inlets_plan.DECISION`), box-wide, 98 report sites.
- **Development, reported only:** sep2023 (Leominster, the calibration storm) and aug2021 (Worcester).
- The PROTOCOL.md locked storms are not run or read.

## 4. Decision rule (the same rule as INLETS_PREREG §5 and the inflow test)

`python proto/culvert_join.py`, then `python proto/inlets_eval.py --dir docs/proto/culverts/scored` (run prefix `cv1`, candidate arm
`sized`). PROTOCOL v2 §5a, held-out 23, box-wide, k = 1, 2000 bootstrap replicates. **Adopted only if all five hold:**
1. pooled site recall at 3 % flagged gains **≥ +0.04**;
2. the one-sided 5 % lower bound of the gain is **> 0**;
3. FSS at 300 m at 3 % **does not drop**;
4. no held-out storm with ≥ 3 sites loses **> 1 site** at 3 %;
5. the pooled rule lift (`p_close ≥ 0.5`) is **≥ 0.8 ×** the base's.

**No-harm outcome (stated now):** if 3, 4 and 5 hold, recall at 3 % does not drop, and 1–2 fail, the change is called "no harm, no
measured gain". It does **not** go live as the default on that basis alone. It stays opt-in and is offered to Mo as a physics
correction with its result, because the decision rule above is the one every other model change has had to pass.

**Reported with the verdict, not part of it:** site and label recall at the rule; recall at 1 / 2 / 5 / 10 %; PR-AUC; gauge rise
error and bias (`score.py`); rule-flagged segments per storm; the DRAINS failure-mode check as `inlets_eval` computes it.

## 5. What we expect (written before any run)

- **A held-out gain is unlikely.** Of the 119 held-out labels, **5** lie within 150 m of a crossing that has a surveyed size (sep2022,
  aug2018b, sep2018, sep2018w and jun2020, one each; computed 13 Dec from `proto/data/labels_<storm>_*.csv` and `crossings_all.json`).
  Bar 1 needs about 4 more sites caught out of 98. Ponding behind a culvert can reach further than 150 m, so this is a lower bound on
  the sites that could move, not a forecast.
- **sep2023 may lose sites.** The no-harm test of corrected culvert positions (RESULT_XV2) showed that the calibration storm's fit leans
  partly on how the current notches pass water. A loss there is reported and explained, and does not decide.
- Gauges: smaller culverts hold water back, so downstream gauge rises may fall slightly.

## 6. Process

- Queue (`turing-queue`): `cv1_runs` (`run_inlets`, PLAN `proto/turing/plans/culvert_v1.json`, PIN `c062fd63…`, array 0–24, partition
  long), then `cv1_collect` (`collect_scores`) after it, pushing the small json files to `docs/proto/culverts/culvert_v1/`.
- A run that fails for a technical reason is rerun unchanged under a new queue id. No storm is dropped or re-boxed after a result is seen.
  Until all 23 decision storms have both arms, the verdict is "incomplete".
- Each sized run's log must show "N sized to the NAACC culvert (LF_BREACH_SIZED)" with N > 0 for boxes that contain sized crossings; a
  run where sizing silently did not happen ("crossing breach skipped") is a technical failure, fixed and rerun before scoring.
- The verdict goes to `docs/proto/culverts/RESULT_SIZED.md` whatever it is, and a line to `docs/CHANGELOG.md` if it changes anything live.

## 7. Known limits (stated before the result)

- **Sizes only where surveyed.** 942 of 9,393 District 3 crossings have a size; the rest keep the full opening.
- **Positions as deployed.** Some NAACC records in `crossings_all.json` are attached to the wrong crossing (RESULT_XV2); a size can sit
  on a neighbouring crossing. Fixing positions is a separate step with its own test.
- **Capacity at one headwater.** The notch's n is set for headwater = rise. Above the crown the notch conveys like an open channel,
  more than a pressurised barrel, so ponding at high flows is under-stated.
- **No blockage.** Every sized culvert is assumed clean. Debris and partly blocked barrels are a later step (`LF_XINGS_PARTIAL`).
- **One calibration storm.** The model's CN scale was fitted on sep2023 alone. Moving to calibration across several storms with rotating
  held-out folds is the next planned step after this culvert test (13 Dec plan, before the infiltration and pipe tests, which would otherwise each be
  judged against a fit to one storm); this test does not retune anything.

## Amendment A1 (13 Dec 2026, 10:40 UTC, after the runs were queued and before any sized run had started or any number existed)

Mo, 13 Dec 10:34Z (voice, relayed): take any improvement, even a small one. A second route to adoption is added. §4's five-condition
rule still decides first; if it fails, the change is **adopted** when all of these hold (the "small gain, no loss" route):
- S1. Pooled held-out site hits at 3 % flagged go up by **at least 1 site** (98 sites, held-out 23, box-wide).
- S2. **No held-out storm loses a site**, at 3 % flagged and at the rule (`p_close ≥ 0.5`), counted storm by storm.
- S3. **No extra false alarms:** pooled rule-flagged segments over the held-out 23 rise by **no more than 5 %**, and the pooled rule
  lift is **≥ the base's** (not 0.8 ×).
- S4. FSS at 300 m at 3 % does not drop by more than 0.005 (§4 condition 3 allowed no drop; the inflow test showed the score moves by
  about 0.0001 from noise in the ranking, so a strict zero would block on rounding).
- sep2023 and aug2021 stay report-only. A loss there is explained in the result, as §5 expects for sep2023.
- With S1–S4 met and §4's bars 1–2 not met, the result says plainly that the gain is too small to tell from chance on 98 sites. It goes
  live because it is a physics correction that loses nothing, not because the gain is proven.

Why this is still a fair test: S2 is stricter than §4 condition 4 (no storm may lose any site), and S3 is stricter than §4 condition 5.
The cost, stated now: each change adopted on the held-out 23 makes those storms a little less "unseen". So the new storms from the
13 Dec storm search are kept as a separate final set that no adoption decision uses until it is opened once.
