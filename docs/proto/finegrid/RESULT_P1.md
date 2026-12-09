# P1 fine-grid benchmark: result (rule applied once, 5 Dec 2026 21:30 ET)

Rules: `PREREG.md` (782dadebf5), Amendment 1, execution notes 1–3. Development storms only (L1, L2 sep2023; W1 aug2021; M1 aug2023b).
Readouts: `docs/proto/turing/finegrid/<box>_readout.json` (main ladder), `<box>_readout_src.json` (execution note 3, reported only).

## 1. Convergence table (successive grids, road points every 10 m inside the box)

Median |Δd| at road points (cm) / same-closure share. **Bold** = fails the §5 bar (≤ 3 cm and ≥ 95 %).

| Pair | L1 (147 segs) | L2 (13) | W1 (444) | M1 (147) |
|---|---|---|---|---|
| 20 → 10 m | 0.6 / **0.946** | 0.2 / 1.000 | 0.2 / 0.987 | 0.0 / 1.000 |
| 10 → 5 m | 0.6 / 0.980 | 0.2 / 1.000 | 0.2 / 0.989 | 0.0 / 1.000 |
| 5 → 2 m | 0.8 / 0.973 | 0.4 / 1.000 | 0.3 / 0.989 | 0.0 / 0.993 |
| 2 → 1 m | 0.4 / 0.993 | 0.3 / 1.000 | 0.1 / 0.991 | 0.0 / 0.986 |
| 1 → 0.5 m | 0.5 / 0.993 | 0.5 / **0.846** | 1.0 / 0.953 | 0.0 / **0.939** |

Solver time on one A100 (s), 10 / 5 / 2 / 1 / 0.5 m: L1 36 / 55 / 256 / 1,920 / 25,773; L2 32 / 52 / 389 / 3,558 / 27,613;
W1 19 / 21 / 177 / 1,426 / 20,066; M1 19 / 20 / 133 / 1,127 / 15,929. All ≤ 12 h (0.5 m needed the solver's own 6 h cap raised, `LF_SOLVE_TIMEOUT_H`).

Segments closed (P ≥ 0.5), 1 m → 0.5 m: L1 23 → 26, L2 1 → 7, W1 13 → 24, M1 3 → 14.

## 2. Decision (§5, as written)

The working resolution is the coarsest grid g that passes against the next finer grid in every box. 20 m fails (L1, 94.6 %).
**10 m passes against 5 m in all four boxes, so the rule gives 10 m.** (5 → 2 and 2 → 1 also pass everywhere; 1 → 0.5 fails in L2 and M1.)

## 3. Reported only (not part of the rule)

- **The 1 m → 0.5 m step is the only one that moves closures materially**, and the change is in one direction (more closures at 0.5 m
  in every box). Wet road points (≥ 5 cm in either run) rise sharply at 0.5 m (M1 176 → 824, W1 1,266 → 3,790, L2 176 → 276).
- **Lidar source is not the cause** (execution note 3): at the same 1 m cells, 3DEP vs MassGIS 2021 lidar gives 99.3 % (M1) and 99.8 % (W1)
  same closures; at the same MassGIS lidar, 1 m vs 0.5 m gives 94.6 % and 95.5 %.
- **Not yet checked whether the extra 0.5 m closures are physical.** L2 at 0.5 m reports water of 1–6 m on Wachusett St and May St
  reaching 30 cm 0.5 h into the storm; behaviour like that has come from input artefacts before (notch or channel geometry at a new cell
  size, start-up water). A diagnostic (where and when the new closures appear, and what the terrain and channel/notch masks look like
  there at 1 m vs 0.5 m) is needed before any reading of the 0.5 m runs.
- Wet-point |Δd| (execution note 2) is 1.6–16 cm (median) between 20 m and 1 m and 2.8–94 cm at 1 → 0.5 m.

## 4. Consequence

By the frozen rule the working grid for P2–P4 is 10 m. The 0.5 m behaviour means "converged" holds for 20/10 → 1 m but not at the
finest step; whether that reflects real street-scale water or a 0.5 m input artefact is open.

## 5. Correction (9 Dec 2026): some runs used another job's rain

Turing jobs running at the same time shared one MRMS scratch file, so a job could read another job's rain hour (fixed in
`sim/colab/w9_lisflood.py`, 4a3833387). The rain check (`proto/finegrid_raincheck.py`; `docs/proto/turing/finegrid/<box>_raincheck.json`)
compares each run's hourly box-mean rain with the other runs of its box:

| Run | Box-mean storm total | Other runs of the box | Hours that differ |
|---|---|---|---|
| `fg_W1_5m` | 31.7 mm | 60.8 mm | hour 4 (29 mm missing) |
| `fg_L1_5m` | 185.3 mm | 183.6 mm | hour 34 (+1.7 mm, after the rain) |
| `fg_L1_10m` | 183.9 mm | 183.6 mm | hour 0 (+0.3 mm) |

All other runs in this table (20 m parents excluded, not checked here) match their box exactly. **W1's 10 → 5 m and 5 → 2 m rows
compared runs with different rain and are not valid**; the L1 rows are affected only marginally. The section 4 consequence was in any
case superseded by Mo's decision of 7/8 Dec (1 m working grid; convergence re-run with buildings + inlets, PREREG Amendment 2). The
numbers above are kept as published.
