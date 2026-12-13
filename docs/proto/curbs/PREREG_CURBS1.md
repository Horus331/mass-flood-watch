# Curbs step (b): curbs as low walls in the 1 m boxes. Plan fixed before any run

Written 13 Dec 2026 (about 11:50Z), after step (a) (`RESULT_LIDAR.md`) and before any curb run. District 3 development storms only
(L1 sep2023, W1 aug2021, M1 aug2023b). L2 has no curbed road pieces in the Road Inventory and is not run. Nothing here goes live.

## 1. What is built (`sim/colab/lf_curbs.py`, opt-in `LF_CURBS=1`, default off)
- Source: MassDOT Road Inventory `Curb` (1 left side, 2 right side, 3 both sides), `docs/proto/curbs/road_inventory_d3.json.gz`.
- Where: road-side stretches of 5 m with a curb code and **no lidar ridge** (highest ground from 0.5 m inside to 4 m outside the paved
  edge is less than 0.10 m above the road surface), because step (a) found ridges already on about 70 % of road edges.
- How: cells along the paved edge (half width = `Surface_Wd` x 0.3048 / 2) are raised to the road surface + 0.15 m (`LF_CURB_H`),
  never lowered. Road pieces stop 12 m short of their ends, so intersections stay open. Channels, open water, crossing notches and
  building cells are never raised; depression breaching never cuts a curb cell. The mask is saved as `curbs.npy` in the run output.
- Fine grids only (1 m or finer); a coarser run logs that curbs were skipped.
- Known limit: driveway cuts are not in the data, so a walled stretch also closes driveways along it.

## 2. Runs (Turing, one A100 each)
For each box: the P1.3 1 m run settings exactly (same box, nesting, inflows, deployed loss settings), run twice with today's code:
`fg_<box>_1m_cref` (reference, `LF_CURBS` off) and `fg_<box>_1m_curb` (`LF_CURBS=1`). The reference is rerun rather than reused, so the
only difference between the two is the curbs.

## 3. Readout (reporting only)
`STEP=readout TAG=curbs` (same fixed 10 m road points and scored segments as P1): median and p90 |Δd|, same-closure share, closed
segments, wet road points; plus the solver's volume-error sum and end volume for both runs, and the number of walled cells.

## 4. Checks before curbs go further
Curbs go on to the P4 design (kept only under P4's own rule) only if all three hold in every box run:
1. Volume: the solver's summed |volume error| and the end volume are within 2.5 % of the reference run.
2. At most 1 % of the scored road points fall on walled cells (a wall on the road centre means the width or line is wrong).
3. The closure changes sit on curbed streets: at least 80 % of segments whose closure changes have a walled cell within 15 m.

If a check fails, the failure and its cause are reported and curbs wait for an amendment written before any further run. No closure
count, report site or depth observation is used to choose the height, the ridge level or the method.

## 5. Process
Burn statistics on the 1 m grids before the runs (`proto/curbs_lidar.py burnstats`, `burn_stats.json`) are recorded below as facts about
the input, not results. Queue ids: `cb_<box>_cref_solve/post`, `cb_<box>_curb_solve/post`, `cb_<box>_readout` (runs `STEP=curbcheck`: the readout of section 3 and the checks of section 4, `results/finegrid/<box>_curbcheck.json`).

Burn statistics (Actions run 49105393000, 1 m grids, no channel or notch mask, so an upper bound): road-side stretches walled /
curbed stretches: L1 1,627 / 5,442 (9,296 cells), W1 3,706 / 17,748 (21,597 cells), M1 2,806 / 9,291 (15,879 cells); mean lift
0.17 to 0.19 m. Most curbed stretches (58 to 66 %) already hold a lidar ridge and are left as they are.
