# Rain-bug redo: execution note (written 10 Dec 2026, 05:40 ET, before any rerun)

Mo's go: work board card `rainbug-redo`, 10 Dec 2026 05:10 ET.

## Fault

Until commit 4a3833387 (9 Dec 2026), every Turing job sampled MRMS hours through one shared scratch file
(`$LF_WORK/q.grib2`). A job running at the same time as others could read another job's hour. The read-only
check `proto/finegrid_raincheck.py` compares each run's hourly box-mean rain (`rainstats.npz`) with the per-hour
median of the runs of the same storm and box (tolerance max(0.2 mm, 5 %)).

## Affected runs found so far (District 3 box, `docs/proto/turing/finegrid/D3_raincheck_*.json`): 54

| Group | Runs | Results that used them |
|---|---|---|
| Recalibration round 1, development grid | 43 (`rc_sep2023_*` 24, `rc_aug2021_*` 19) | `docs/proto/recal/CHOICE.md` (development table and winner) |
| Recalibration round 1, H1 | `rc_jul2021_x1_cn96_i38_c`, `rc_jul2023_x1_cn96_i38_c`, `rc_sep2021_x1_cn88_i20_n`, `rc_sep2021_x1_cn96_i38_c`, `rc_sep2022_x1_cn88_i20_n`, `rc_sep2022_x1_cn96_i38_c` | `docs/proto/recal/h1_result.json` |
| Crossings v2 no-harm test | `dm_jul2021_xv2` | `docs/proto/naacc/RESULT_XV2.md` |
| 1 m impervious test | `dm_sep2022_imp` | `docs/proto/imp/RESULT.md` |
| D1 culvert sizes | `dm_sep2023_d1q`, `dm_aug2023_d1q`, `dm_aug2023b_d1q` | `docs/proto/culvert_sizes/RESULT.md`; also read by `docs/proto/obs/DEPTH_OBS_RESULT_20m.md` and `docs/proto/obs/MEMA_SITES_SEP2023.md` |

43 + 6 + 1 + 1 + 3 = 54 runs (full names in `D3_raincheck_*.json`, `agrees: false`).

## Audit extended (queued 10 Dec, read-only)

Catalogue-box runs on Turing that were not in the District audit: recalibration H2 (`rc1h2_d_*`, `rc1h2_w_*`),
band coverage test N5 (`band_dry_*`, `band_wet_*`) and the NWM soil-saturation test of 31 Oct (`amcnwm_base_*`,
`amcnwm_nwm_*`): 23 storms, six runs per storm, same box and hours (`raincheck_H2_<storm>`). Runs found with wrong
rain are added to this list and handled the same way. Runs on GitHub runners (one job per machine) are not affected.

## How the redo runs (rules)

1. **Same frozen rules, nothing re-tuned.** Each affected run is solved again with the fixed code, with the same
   name and the same settings as its original request (so every scoring script reads it unchanged). The old
   numbers stay in git history and in the result files' previous versions.
2. Each rerun is checked with the same rain check against the runs of its storm before it is used.
3. Each affected result is re-scored once with its own frozen script and rules. Reported for each: old number,
   new number, whether the verdict changed.
4. **Recalibration round 1 (chain rule).** The development table and choice are recomputed under PREREG_RECAL1 §4.
   - If the winner is unchanged: H1 is re-scored with the rerun H1 runs; H2 and H3 stand unless the H2 audit
     finds wrong rain there (then re-scored the same way); H3 ran on GitHub runners and is not affected.
   - If the winner changes: the new winner is run on H1, H2 and H3 under the same bars, as the pre-registration
     requires for the chosen settings, and the round verdict is taken from those. This is stated before any rerun.
5. Nothing live changes. Any verdict that flips from "not adopted" to "adopted" goes to Mo before anything moves.
6. Execution faults count toward the 3-failure rule per run; a run that fails 3 times is reported, not forced.

## Order

Wave 1: the 6 H1 runs, the 5 `dm_*` runs and 14 development runs. Wave 2: the other 29 development runs.
Then the H2 / band / AMC-NWM reruns if the audit finds any. Re-scoring as each group completes.

## Extended audit result (10 Dec 2026, 07:30 ET; `docs/proto/turing/finegrid/H2_raincheck_<storm>.json`)

104 catalogue-box runs compared (23 storms; 34 of the 31 Oct AMC-NWM run folders no longer exist on scratch, so 17 storms had four runs
to compare instead of six). **9 runs used rain that differs from the median of their storm:**

| Run | Total mm (median) | Hours | Result that used it |
|---|---|---|---|
| `rc1h2_w_jun2020` | 66.32 (65.63) | 9 | recalibration H2 (`h2_result.json`) |
| `rc1h2_d_jun2020b` | 26.71 (26.27) | 6 | H2; also the band test's "normal" arm |
| `rc1h2_w_jun2020b` | 26.61 (26.27) | 9 | H2 |
| `rc1h2_w_sep2018` | 64.50 (70.66) | 1, 2, 7 | H2 |
| `rc1h2_d_sep2018b` | 23.45 (28.24) | 7, 9 | H2; band normal arm |
| `rc1h2_d_sep2018m` | 54.79 (55.50) | 6 | H2; band normal arm |
| `rc1h2_w_sep2018m` | 53.79 (55.50) | 6, 9 | H2 |
| `band_dry_sep2018m` | 56.20 (55.50) | 6 | band test N5 (`BAND_RESULT.md`) |
| `band_wet_sep2018m` | 56.20 (55.50) | 6 | band test N5 |

In sep2018m no two of the four test runs agree with each other, so which hours are right is settled only by the reruns (their rain is
clean by construction). All 9 are rerun with the same plan entries; then H2 and the band test are re-scored once each under their
frozen rules. The AMC-NWM test (31 Oct, not adopted) cannot be checked for 17 storms (folders gone); where it could be checked, its runs
agree.

## Re-scored so far (10 Dec 2026, 13:00 ET; same frozen scripts, nothing re-tuned)

All 11 priority reruns pass the rain check (`D3_raincheck_*_rr.json`: each equals its storm's median, e.g.
`rc_jul2023_x1_cn96_i38_c` 10.34 mm, was 19.73 mm). Per-segment results (`seg.json`) changed only for `rc_sep2022_x1_cn96_i38_c`; for the
other ten the published segment file is byte-identical after the rerun (the wrong hours were light hours, so no segment's probability
changed at the precision stored).

| Result | Before | After | Verdict |
|---|---|---|---|
| 1 m impervious (`docs/proto/imp/result_imp.json`) | as published | identical | unchanged: fails |
| Crossings v2 no-harm (`result_xv2.json`) | as published | identical | unchanged: fails |
| Recalibration H1 (`docs/proto/recal/h1_result.json`) | winner 4 / 29 sites, 473 flags (0.97 x deployed) | 4 / 29 sites, 461 flags (0.95 x); sep2022 35 -> 23 flags | unchanged: not worse, no gain |
| D1 culvert sizes (`docs/proto/culvert_sizes/RESULT.md`) | sep2023 73 / 74, aug2021 100 / 101; held-out sites near a sized crossing 0 / 1 | identical (readout rerun 10 Dec on the rerun runs) | unchanged (reporting only) |
| Recalibration development choice (`docs/proto/recal/dev_table.json`) | winner `x1_cn96_i38_c`, 41 labels / 421 flags vs deployed 38 / 301 | all 43 reruns pass the rain check (144 development runs, `D3_raincheck_*_rr3.json`); 9 of 72 combinations change (largest: `x2_cn80_i13_n` 10 -> 28 labels, `x2_cn96_i13_n` 39 -> 35); winner, its numbers, the deployed row and the top 5 identical; `x2_cn92_i13_n` no longer eligible (454 > 451.5 flags) | unchanged: same winner, so by the chain rule H1 (re-scored 10 Dec), H2 and H3 stand; round verdict unchanged: not adopted |
| Recalibration H2 (`h2_result.json`) | 22 vs 21 of 98 sites, Δ +0.010 (lower −0.023) | same; only `rc1h2_w_sep2018` scores changed; reported FSS Δ 0.00235 -> 0.00236 | unchanged: not worse, no gain |
| Band test N5 (`band_result.json`) | normal 6 sites, normal-or-wet 12, flags 1.79x | identical file | unchanged: band useful |

Not explained by the rain fault: the 4 Dec "rerun not bit-identical" finding (`dm_sep2021_d1q` 335 closed segments vs 354 in the
published run and in a second rerun). All three runs pass the rain check (same hourly rain), so that difference has another cause
(still open).

## Correction (10 Dec 2026, 17:45 ET): band runs were right; H2 reruns had not run

With the AMC-NWM folders for sep2018m now found by the check (six runs instead of four), the median for sep2018m is 56.20 mm and
`band_dry_sep2018m` / `band_wet_sep2018m` agree with it: **the band test's own dry and wet runs used the right rain.** The band test is
still affected through its "normal" arm, which is the H2 deployed runs (`rc1h2_d_jun2020b`, `rc1h2_d_sep2018b`, `rc1h2_d_sep2018m` wrong).
Affected catalogue runs: **7 (all H2)**, not 9.

The first H2 rerun request (10 Dec 13:30 ET) did not re-solve anything: the plan script skips entries already marked done. Plan runs now
take `FORCE=1` (46e631488); the 7 H2 entries are re-solved with it, rain-checked from the new folders, then scored and collected.

## Redo complete (11 Dec 2026, 06:00 ET)

Every affected result has been rerun on clean rain and re-scored once under its frozen rules: 1 m impervious, crossings v2, D1, H1, H2,
band test and the recalibration development choice. No verdict changed. The only open question carried over is the 4 Dec sep2021
non-bit-identical rerun, which the rain fault does not explain.
