# Segment split v2: development and held-out (H1) read

Rules: `SEGSPLIT_PREREG_V2.md` (1bc564a66, written 11 Dec 17:05 ET before any v2 run). Code: `proto/segsplit.py` (v2 functions), `proto/segsplit_v2_dev.py`, `finegrid.slurm STEP=segsplit2`; prototype post step rerun with `PROTO_PTFRAMES=1` (per-point storm-added depth behind series `d`). Outputs `docs/proto/turing/segsplit2_dev/`, `docs/proto/turing/segsplit2_h1/` (each with the stretches per snapshot). Reporting only; nothing live changed.

## Consistency conditions (pre-registered)

| Tier | Run | Segments ever closed | 1. wet points on a dry piece | 2. lengths off by > 1 m | 3. closures and p_close identical to live | 4. snapshots with v2 above whole |
|---|---|---|---|---|---|---|
| development | `d3_sep2023_t2` | 127 | 0 of 8,524 | 0 | yes | 0 |
| development | `rc_aug2021_x1_cn88_i20_n` | 163 | 0 of 4,841 | 0 | yes | 0 |
| H1 | `rc_aug2023_x1_cn88_i20_n` | 7 | 0 of 210 | 0 | yes | 0 |
| H1 | `rc_aug2023b_x1_cn88_i20_n` | 15 | 0 of 268 | 0 | yes | 0 |
| H1 | `rc_aug2026_x1_cn88_i20_n` | 49 | 0 of 1,141 | 0 | yes | 0 |
| H1 | `rc_jul2021_x1_cn88_i20_n` | 19 | 0 of 882 | 0 | yes | 0 |
| H1 | `rc_jul2023_x1_cn88_i20_n` | 6 | 0 of 109 | 0 | yes | 0 |
| H1 | `rc_sep2021_x1_cn88_i20_n` | 357 | 0 of 16,340 | 0 | yes | 0 |
| H1 | `rc_sep2022_x1_cn88_i20_n` | 9 | 0 of 66 | 0 | yes | 0 |

**All four conditions hold on every H1 storm (and on both development storms).** By the rule fixed beforehand, v2 is ready to propose to Mo for live use; any live change goes to Mo with screenshots first. Also checked: series `d` is reproduced exactly from the per-point depths on every run (0 mismatches).

## Change against whole-segment removal and live v1 (reported, not a condition)

At the storm peak, whole / v1 (live) / v2:

| Tier | Run | Residents losing timely access | Cut off from every service | Person-hours losing access (storm) | Impassable road length (km) |
|---|---|---|---|---|---|
| development | `d3_sep2023_t2` | 83,497 / 80,024 / 77,335 | 8,290 / 4,159 / 2,645 | 1,097,577 / 1,057,993 / 1,041,947 | 47.9 / 12.49 / 0.92 |
| development | `rc_aug2021_x1_cn88_i20_n` | 150,080 / 143,413 / 143,248 | 8,927 / 3,133 / 2,700 | 1,025,188 / 968,968 / 962,198 | 59.3 / 13.97 / 1.02 |
| H1 | `rc_aug2023_x1_cn88_i20_n` | 41,470 / 41,470 / 41,470 | 62 / 37 / 37 | 313,437 / 313,212 / 313,212 | 3 / 0.9 / 0.04 |
| H1 | `rc_aug2023b_x1_cn88_i20_n` | 62,485 / 62,485 / 62,485 | 501 / 89 / 47 | 443,886 / 443,000 / 443,000 | 6.74 / 0.5 / 0.09 |
| H1 | `rc_aug2026_x1_cn88_i20_n` | 60,109 / 59,126 / 58,761 | 3,567 / 2,435 / 2,053 | 437,183 / 430,465 / 425,349 | 19.3 / 3.78 / 0.41 |
| H1 | `rc_jul2021_x1_cn88_i20_n` | 80,450 / 80,421 / 80,421 | 1,317 / 583 / 420 | 591,009 / 586,192 / 585,233 | 9.31 / 2.46 / 0.18 |
| H1 | `rc_jul2023_x1_cn88_i20_n` | 15,468 / 15,461 / 15,461 | 527 / 446 / 142 | 156,944 / 156,428 / 156,476 | 3.28 / 0.92 / 0.04 |
| H1 | `rc_sep2021_x1_cn88_i20_n` | 351,504 / 334,202 / 329,458 | 27,691 / 12,604 / 10,068 | 2,561,269 / 2,414,239 / 2,384,372 | 176.64 / 39.3 / 3.36 |
| H1 | `rc_sep2022_x1_cn88_i20_n` | 15,883 / 15,812 / 15,812 | 986 / 381 / 381 | 74,384 / 74,150 / 74,150 | 3.78 / 0.61 / 0.06 |

Reading:
- The impassable length falls by an order of magnitude against v1 (the stretch is now only the points ≥ 30 cm at that snapshot, ±5 m), and by ~50× against whole-segment removal.
- Residents cut off from every service fall most (Sept 2021: 27,691 / 12,604 / 10,068). Residents losing *timely* access change little on light storms: most of that loss comes from slowed and closed segments elsewhere on their routes, not from the closed segment they live on.
- v2 is not always below v1 (Jul 2023 person-hours 156,476 vs 156,428): v1 uses one storm-wide stretch without padding, v2 pads each stretch by 5 m, so a block point within 5 m of a stretch end can lose access in v2. Not a condition; reported as found.
- Trace of the ~1 % gap (12 Dec 04:10 ET, `docs/proto/turing/segsplit2_trace/`): the live `proto/cascade.py` run today on the same Sept 2023 rerun gives exactly this script's v1 numbers (80,024 losing timely access, 4,159 cut off, hospital 23,576, fire 42,345, police 27,677). So the script matches the live code; the published `d3_sep2023_t2/cascade.json` (80,901; regenerated 3 Dec) predates a later input or code change and is ~1 % high. Closures, delay and cut-off counts are identical; which input changed is not yet found. **Found 12 Dec:** no input changed; the published file was computed off Turing, whose projection puts road points ~21 cm from Turing's and moves some Census blocks to another road (see the correction in `SPLIT_ACCESS_DIFF.md`). The published Sept 2023 `cascade.json` now holds the Turing v2 run. Published cascade figures (Paper 1, How it works) are left as they are until Mo decides.

## What a live switch would change (for Mo, not done)

1. `proto/cascade.py` access step: per-snapshot stretches (v2) instead of the storm-wide v1 stretch, behind a flag first.
2. Map: the 'impassable stretch' layer drawn from the same stretches per snapshot (needs the per-point depths in the replay packs).
3. Closure counts and closure probabilities unchanged (condition 3).
Screenshots on the test page come before any of this goes live.
