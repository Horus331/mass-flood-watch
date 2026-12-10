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
