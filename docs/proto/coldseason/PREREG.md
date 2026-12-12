# Cold-season runoff: pre-registration (written 12 Dec 2026, before any run)

## Why this is first
- The live model's ground setting (AMC II, CN x 0.88, infiltration 2 mm/h) was fitted on June-September storms only. No storm below
  2 degC and no October-April storm has ever been scored (STATUS.md C1 row; forecast/ANTECEDENT_BAND_PROPOSAL.md).
- Frozen ground is the model's largest single setting: +174 % closed km in the parametric test (phase1/PARAMETRIC_CLEAN.md); wet ground +67 %.
- From now to April every live storm is a cold-season storm.
- The repo already holds the reports to test it: NWS Local Storm Reports and NOAA Storm Events for Massachusetts 2014-2026
  (obs/catalog/lsr_ma_flood_2014_2026.csv, stormevents_ma_flood_2014_2026.csv). Inside a box around District 3 (lon -72.35 to -71.35,
  lat 41.98 to 42.72), October-April days with reports: 21-22 Oct 2016 (67 LSR), 30 Apr 2021 (31), 16-17 Apr 2018 (28), 3 Nov 2018 (20),
  25 Oct 2017 (11), 12-13 Jan 2018 (10, ice jam / January thaw), 30 Oct 2017 (8), 4 Feb 2022 (5), 23 Oct 2014 (4), 30 Mar 2014 (4),
  25 Dec 2020 (3), 10 Jan 2024 (2). This count was made before any model run; it fixes the candidate list.

## Catalogue (fixed rules)
- Candidates: every October-April day above with at least 3 District 3 reports, merged into one storm when days touch.
- **Excluded: 21-22 Oct 2016.** It is `oct2016` in the PROTOCOL.md locked test set (never run or read until the locked set is opened),
  so this test does not touch it. (Noted 12 Dec 16:33Z, before any run, after checking catalog.json.)
- Each storm gets the summer catalogue's treatment (obs_catalog.py fetch, labels_expand.py, label tiers; boxes of 20 x 20 km around the
  report cluster, as in CATALOG.md). A storm is dropped only for a stated reason written in CATALOG_COLD.md before its runs are scored:
  no radar rain for the window, no labels left after geocoding, or no USGS gauge with data in the box (it then counts for roads only).
- Frozen or not is decided per storm from the CFGI (proto/ground_state.py: KORH daily temperature and snow, 83 / 56 hysteresis) on the
  storm's start day, before any run.
- Development storms: 16-17 Apr 2018 and 3 Nov 2018. All others are held out.
- Amendment 1 (12 Dec 16:38Z, before any run): only flood reports count (FLOOD / FLASH FLOOD types, or rain rows whose text describes
  flooding); rain totals do not. That removes 30 Apr 2021 (its box was CoCoRaHS rain totals) and 12 Nov 2021 (no road report). The box needs
  at least 3 road flood reports and must be centred inside District 3. Final list in obs/CATALOG_COLD.md: 6 held-out storms
  (mar2014, oct2014, oct2017, oct2017b, jan2018, dec2020) and 2 development storms (apr2018, nov2018).

## Settings (fixed)
| id | env | meaning |
|---|---|---|
| S0 | as live (LF_CN_AMC=II, CN x 0.88, LF_INFIL_MMH=2) | today's model |
| S1 | LF_CN_AMC=III | wet dormant ground |
| S2 | LF_CN_FROZEN=1, LF_INFIL_MMH=0 | frozen ground (as proto/whatif.py) |
| S3 | LF_CN_AMC=II, LF_INFIL_MMH=0 | dormant season, no deep infiltration |
Everything else as the live box replays (20 m, T2 terrain, LF_PARITY=1, LF_PHASE=1, radar rain). Runs on Turing.

## Rule chosen from the development storms
Cold-season rule R: on days the CFGI says frozen, S2; on other October-April days, whichever of S0 / S1 / S3 has the lowest median
|ln(modelled rise / observed rise)| over the development storms' gauges (ties: the one with fewer flagged roads). The choice is written
to RESULT.md and committed before the held-out storms are scored.

## Checks on the held-out storms (all must pass for R to go live)
1. Gauges (main): median |ln(modelled / observed rise)| over held-out gauge-storms is lower for R than S0 by at least 0.25, with the
   2.5th percentile of the storm-block bootstrap of the difference above 0.
2. No overshoot: R's median modelled / observed rise is between 0.67 and 1.5.
3. Roads: share of report sites in the top 3 % of roads (score_v2, 30 m, sites clustered at 150 m) is not lower for R than S0: the
   2.5th percentile of the paired difference is at least -0.03.
4. Quiet storms: on the five live Nov-Dec 2026 storms with no reports (prospective/RESULTS.md), R flags at most 1.5 x S0's segments,
   pooled (replayed with their radar rain).
5. Summer untouched: R changes nothing June-September; the summer catalogue scores must be bit-identical.
Frozen arm (S2): judged only if at least 3 held-out storms are frozen; otherwise S2 stays as today (what-if only) and is reported.

## If it passes
Live: forecast.yml picks the ground setting from the date and the live CFGI. Changelog entry and a note on the site's method page.
If it fails: reported as failed, nothing changes, and the result says which check failed.

## Execution notes (12 Dec 17:15Z, before any result)
- Gauge ratio inputs come from each run's `score.json` (proto/score.py). A gauge counts when its observed rise is at least 0.05 m. A modelled rise below 0.01 m is set to 0.01 m, so the log stays finite.
- Road sites for check 3: `LABELS.md` (28 sites, built before any run finished). Check 3 is scored with `score_v2` through `score_plan` on Turing (plan `proto/turing/plans/coldseason_v1.json`).
- Rule step: `python proto/coldseason.py rule` (development storms only).
- 12 Dec 17:20Z, before any result: the first batch of runs (ids `cold<s>_<storm>_solve/post`, submitted 16:50Z) left out three live settings: T2 terrain (LF_NOTCH_FIX, LF_CHAN_ENFORCE), the snow split (LF_PHASE=1) and depth counted from rain onset (PROTO_RES_CONSISTENT=1, PROTO_RC_START_H=rain). The PREREG says "everything else as the live model", so that batch was cancelled unread and resubmitted as `cold<s>v2_<storm>`. Plan: `proto/turing/plans/coldseason_v2.json`.

- 12 Dec 17:45Z, before any result: check 4 runs on Turing with `python proto/coldseason.py quiet --arm <R's non-frozen arm> --jobs-out x`
  (38 radar boxes of the 5 quiet storms, S0 and R, same env as the winter set, T0/HOURS from each box's config.json). None of the 5 is
  CFGI-frozen, so R there is its non-frozen arm. If that arm is S0, check 4 passes without a run. Held-out gauge checks 1-2 run with
  `python proto/coldseason.py heldout`, which refuses to run until RESULT.md names the rule.
- 12 Dec 18:05Z, before any result: the rule step (`python proto/coldseason.py rule`) picks the lowest median |ln| of S0, S1, S3 on the
  two development storms; an exact tie keeps S0 (the live setting). It writes dev_gauges.json and prints the line "non-frozen arm: Sx",
  which RESULT.md quotes.
- 12 Dec 18:52Z, before any result: no GPU had started any of the 64 v2 requests in 90 min, so each still-pending solve/post pair was
  cancelled and resent as one CPU request on Turing's long partition (`coldseason.py jobs --cpu`, LF_FORCE_CPU=1, 16 cores). Run names
  stay cold<s>v2_<storm>, so plan coldseason_v2.json is unchanged. LF_PARITY=1 gives the CPU and GPU solvers the same physics and time
  step (docs/proto/parity/PARITY.md); all 32 runs use the same solver, so the arms stay comparable.
- 12 Dec 20:00Z, before any result (all 32 CPU requests failed before the solver ran; no depth or gauge output exists):
  - 24 failed because the CPU request still called the CUDA build (LF_FORCE_CPU alone does not switch the binary). Resent with
    LF_EXE=~/scratch/lisflood/build_cpu/lisflood and LF_EXE_CUDA=0, as the earlier Turing CPU runs did (ids `<name>_cpu2`).
  - 8 failed with "no rain data at all": mar2014cold and oct2014cold have no MRMS hourly QPE on AWS or the IEM mirror (it starts later).
    They leave the set. Held-out storms are now oct2017cold, oct2017bcold, jan2018cold, dec2020cold (16 road sites, 4 storms).
    Only jan2018cold is CFGI-frozen, so the frozen arm stays below the 3-storm minimum and is reported, not judged (as already written).
    Checks 1-3 keep their thresholds on the smaller set; the bootstrap resamples 4 storms.
