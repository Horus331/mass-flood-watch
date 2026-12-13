# Fast picture check: the 20 m water surface drawn on 1 m ground vs real 1 m runs (pre-registration)

Written 13 Dec 2026 (~10:00 UTC), before any code for it ran and before any output of this method was looked at. Development storms
only (the four P1 boxes: L1, L2 on sep2023; W1 on aug2021; M1 on aug2023b). No held-out storm, no label and no site is read. Nothing
here changes the model or a published figure; it decides only whether the drawing may go on the map.

## 1. Runs used (all already finished on Turing, settings as in `docs/proto/finegrid/`)
| Box | 20 m parent | 1 m with buildings (truth) |
|---|---|---|
| L1, L2 | `fg_sep2023_20m` | `fg_L1_1m_bld3`, `fg_L2_1m_bld3` |
| W1 | `fg_aug2021_20m` | `fg_W1_1m_bld3` |
| M1 | `fg_aug2023b_20m` | `fg_M1_1m_bld3` |

Depth in every run = the displayed peak depth (`prototype.res_consistent_depth`, `PROTO_RC_START_H=rain`).

## 2. The drawing (fixed here; `proto/fastmap.py downscale`)
1. Surface S20 = ground z20 + depth on 20 m cells with depth >= 3 cm; no surface elsewhere.
2. The surface is carried into dry 20 m cells up to 2 cells (40 m) from the nearest wet cell, with that cell's value.
3. S20 is resampled to 1 m by bilinear interpolation of the cell centres (nearest value where a neighbour has no surface).
4. Fine depth = S1 - z1, where z1 is the 1 m run's own ground (lidar with buildings raised 10 m, `z.npy`); kept where >= 3 cm and
   8-connected to a 1 m cell that lies inside a wet (>= 3 cm) 20 m cell. Buildings are dry by construction.

## 3. Arms compared with the truth, inside the P1 box (`finegrid_nest.BOXES`, not the padded run box)
- **P (picture):** section 2.  - **B (blocks, today's map):** each 1 m cell takes the depth of the 20 m cell holding it; building cells
  set dry (same mask as P, so the comparison is only about the drawing).
- Cells excluded from all scores: building cells of the truth run, and permanent water (cells wet >= 3 cm in the truth run's first
  snapshot at or after rain onset).

## 4. Scores (per box)
- CSI10 and CSI30: critical success index of wet >= 10 cm and >= 30 cm, 1 m cells.
- Road median |dd| (cm) at the fixed 10 m road points of the P1 readout (`finegrid_nest.readout` points), and the share of points with
  the same >= 30 cm decision.

## 5. Rule (applied once)
The picture goes on the map, labelled "drawn from the 20 m run", if **both** hold:
1. CSI10(P) >= CSI10(B) in at least 3 of the 4 boxes; and
2. road median |dd|(P) <= road median |dd|(B) + 1 cm in at least 3 of the 4 boxes.
Otherwise the map keeps the 20 m blocks, and the reason is reported. CSI30, the pooled scores and sizes in bytes (S20 tiles vs 1 m depth
tiles) are reported, not judged. If a run file is missing on Turing, that box is reported as missing and the rule uses the remaining
boxes with "at least all but one".
