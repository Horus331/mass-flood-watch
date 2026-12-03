# Dry / normal / wet band: coverage test (frozen 2 Dec 2026, before any run; reporting only)

TAB_BOARD round 2, N5 (Mo-delegated): freeze now, **run only after the recalibration round 1 verdict** (`docs/proto/recal/PREREG_RECAL1.md`).
Proposal: `ANTECEDENT_BAND_PROPOSAL.md`. Nothing live: whether the live forecast adds the bound runs stays Mo's decision.

## Runs
- Storms: the 23 held-out District 3 catalogue storms (98 report sites), 20 × 20 km boxes, as in recalibration tier H2 (`run_plan_gpu` on Turing).
  The 5 locked storms are not opened.
- **Normal** = the round-1 winner if Mo adopts it, else the deployed settings (`x1_cn88_i20_n`). Written into the execution note before any run.
- **Dry** = normal with ARC I curve numbers; **wet** = normal with ARC III (NRCS NEH 630 Ch 10, the switches used in the 24 Nov parametric
  study). Frozen ground is not tested (no held-out storm is frozen; it stays a labelled scenario).
- Scoring: `proto/score_v2.py` unchanged; flag = the published rule (p_close ≥ 0.5); domain = the run box; sites = 150 m clusters.

## Measures (pooled over the 23 storms)
- N = sites hit by normal; U = sites hit by normal ∪ wet ("closes under normal or wet ground"); D = sites hit by dry.
- F_N, F_U = flagged segments under normal and under normal ∪ wet; S = segments in the boxes.
- Normal lift = (N / 98) / (F_N / S). **Added-site lift** = ((U − N) / 98) / ((F_U − F_N) / S).

## Reading (fixed now)
- **Band useful** if U − N ≥ 3 sites **and** added-site lift ≥ normal lift **and** F_U ≤ 2 × F_N.
- **Band not useful** otherwise: it catches more only by flagging more; the band would then be shown, if at all, as an explicitly labelled
  what-if, not as forecast guidance.
- Reported, no bar: D / N (how many normal hits survive dry ground, i.e. "closes even if dry"); per-storm U − N; the ground-state label
  (5-day rain class, NWM soil percentile) for storms where wet adds sites vs not.
- Caveat written now: the held-out District 3 report sites were inspected on 30 Nov (`docs/proto/district/MISSES.md`); results are also
  reported without any site within 150 m of those 29, as in H2.

## Execution note (3 Dec 2026, 15:10 ET; written after the recalibration verdict, before any band run)
- Recalibration round 1 closed **not adopted** (`docs/proto/recal/RESULT_RECAL1.md`), so **normal = the deployed settings** (CN × 0.88,
  soak-in 2 mm/h, NLCD, crossings v1, AMC II).
- Normal runs are not repeated: they are the deployed-arm runs of recalibration tier H2 (`docs/proto/recal/h2_runs/rc1h2_d_<storm>/`), which
  are exactly the 23 storms, boxes, hours and settings named above, already scored with `score_v2.py`.
- Dry and wet runs: plan `proto/turing/plans/band_n5.json` (46 tasks) = the same H2 deployed tasks with only `LF_CN_AMC` set to `I` (dry) or
  `III` (wet); same Turing chain as H2 (GPU solve → CPU post → CPU scoring → collection to `docs/proto/forecast/band_runs/`).
- Scoring script `proto/band_eval.py` (written before any band result): reads the three arms' `score_v2.json` per storm, pools the hit
  flags per site and the flagged-segment counts, applies the reading above, and repeats it without sites within 150 m of the 29 H1 sites.
