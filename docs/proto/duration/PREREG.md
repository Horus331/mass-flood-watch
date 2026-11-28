# Minimum time over the closure depth: pre-registration (frozen 28 Nov 2026, before any held-out storm is looked at for duration)

## Why
The 26–27 Nov 2026 forward-test storm (`arc20261126`, moderate: 40–61 mm, peak hour 13–15 mm) ended with no flood report in District 3,
but the model driven by the **observed radar rain** closed 78 distinct segments (110 box-segment pairs). Descriptive look at that storm
(reporting only, never used to pass or fail anything below): median time over 30 cm of the closed segments was **0 h** (the depth crossed
30 cm only between half-hourly frames); 21 of 78 were over 30 cm for 1 h or more. On the two development storms the closed segments mostly
stay over 30 cm for hours: sep2023 10th percentile 1.0 h (a 1 h rule removes 9 of 114 closed segments, 1 of 23 labelled), aug2021
10th percentile 1.0 h (removes 19 of 338, 0 of 5 labelled). Being near a stream does not separate the two (almost every closure, confirmed
or not, is within 30 m of a stream channel), so it is not tested.

## Rule tested (fixed now)
**D1:** a segment is closed when the current rule closes it (P ≥ 0.5) **and** it is over 30 cm for at least **1.0 h**
(`hours_over_30cm >= 1.0`, the field the post-processing already writes; half-hourly frames). The 1.0 h comes from the development
storms only (10th percentile of both). No other value is tried.

## Storms and data (fixed now)
- **Held-out storms with reports (decision pool):** the 7 out-of-sample storms of `ENSEMBLE.md` §4: jul2021, sep2021, sep2022, jul2023,
  aug2023, aug2023b, aug2026; their radar runs published in `docs/proto/turing/<storm>_<place>_20m/features_<storm>.csv`
  (`jul2021_worcester_20m`, `sep2021_worcester_20m`, `sep2022_webster_20m`, `jul2023_worcester_20m`, `aug2023_metrowest_20m`,
  `aug2023b_millbury_20m`, `aug2026_leominster_20m`). A site = a label id in `label_ids`; hit when any of its segments is closed.
- **Quiet forward-test storms (false alarms):** `arc20261105`, `arc20261122` radar runs (`docs/proto/archive/<storm>/radar/b*/features_*.csv`),
  segments counted once across overlapping boxes. No reports in either.
- `arc20261126` (the storm that motivated this) is reported, never counted in the pass rule. sep2023 and aug2021 are development storms
  (reported only). The 5 locked storms are not opened.
- Limitation stated now: the 7 held-out radar runs are the published 20 m box runs (their own model build, recorded in `flood_meta.json`),
  not rerun with today's live settings. A pass here is a first stage; going live also needs the same check on live-settings runs.

## Measures (pooled sums)
1. **Site retention:** held-out sites hit under D1 / sites hit under the current rule (7 storms).
2. **Flag reduction:** 1 − (closed segments under D1 / closed under the current rule), over the 7 held-out storms **plus** the 2 quiet storms.
3. **Quiet-storm closures:** closed segments under each rule on the 2 quiet storms (reported).
4. **Lift** (site recall / share of segments closed), current vs D1, 7 storms (reported).

## Pass rule (all)
1. Site retention ≥ 0.90.
2. Flag reduction ≥ 0.20.
3. Lift under D1 ≥ lift under the current rule.

If it passes, D1 is proposed to Mo as a change to the live closure rule (forecast and replays), first checked on live-settings runs,
with a `CHANGE_<date>.md` note for the forward test; nothing changes before Mo says yes. If it fails, the rule stays and the result goes to
`PROJECT_LOG.md` §6. Code: `proto/duration_eval.py` (written after this file is committed). Nothing is tuned after the first number.

## Stage 2 execution note (28 Nov 2026, after stage 1 passed and before any live-settings duration is seen; rule and bars unchanged)
- Runs: the District 3 radar runs with today's live settings, `docs/proto/turing/dm_<storm>_ref/` (27 Nov, `DISTRICT_MAP_PREREG.md`),
  post-processing rerun only to add `h30.json` (hours over 30 cm per segment, from the same run's `segments.geojson`).
- Closed = `seg.json` P ≥ 0.5 (current) vs P ≥ 0.5 and h30 ≥ 1.0 (D1). Sites = the 29 out-of-sample sites of `DISTRICT_MAP_PREREG.md`
  (`proto/district_map_eval.oos_sites`), matched district-wide (`strict`). Same three conditions, pooled over the 7 held-out storms
  (no district-wide runs exist for the quiet storms). The radar runs hit only 3 of the 29 sites, so retention rests on very few sites;
  stated now. sep2023 and aug2021 reported only. Code `proto/duration_eval.py --stage 2`.
