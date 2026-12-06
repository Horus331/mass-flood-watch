# P1.3 Buildings as obstacles: plan fixed before any run

Written 6 Dec 2026 (12:55 ET), before any building run and before the P1 grid decision. It applies on whichever working grid g
P1 ends with: 10 m by the frozen rule (`RESULT_P1.md`; `DIAG05.md`), unless Mo chooses otherwise. Development storms only; nothing
here is scored against held-out labels, and nothing goes live.

## 1. What is built

- **Source:** MassGIS Building Structures (2-D) outlines in the four P1 run boxes (`docs/proto/finegrid/inputs/buildings_compare.json`;
  HF `data/finegrid/buildings/<box>_buildings_massgis.json`). OSM is reported only (88–97 % area agreement).
- **Method (`sim/colab/w9_lisflood.py` `raise_buildings`, opt-in `LF_BUILDINGS`, default off):** every cell whose centre lies inside an
  outline (courtyard holes excluded) is raised 10 m above the lidar (`LF_BUILDING_H`), so water goes round it. The outlines carry no
  heights; 10 m only has to exceed any flood depth. Rain on a raised cell runs off onto the ground next to it (roof runoff).
- **Never raised:** mapped channels, open water, crossing notch blocks. Depression breaching never cuts a building cell.
- **The lidar crest used for road heights (`Z_RAW`) is not changed.** The mask is written to `buildings.npy` in the run output.
- At a coarse grid a small house may hold no cell centre; the log reports the share of outline area represented as whole cells.

## 2. Runs

For each box (L1, L2 on sep2023; W1 on aug2021; M1 on aug2023b): the P1 run at grid g with exactly the same settings, nesting
and inflows, plus `LF_BUILDINGS=hf:buildings/<box>_buildings_massgis.json`. A100 only. The P1 run at g without buildings is the
reference (not rerun).

## 3. Readout (reporting only)

Same fixed 10 m road points and scored segments as P1 (`proto/finegrid_nest.py readout`), reference vs buildings: median and p90
|Δd|, same-closure share, closed segments, wet road points. Also: road points that fall on raised cells (count and share), solver
mass-balance tail, the P3 depth-observation readout (`depth_obs.py compare`) for both runs.

## 4. Checks before buildings go into P4

Buildings enter P4 (step 2.1, kept only if the development score improves without more than 1.5× the flags) only if all hold:
1. Mass-balance tail no worse than the reference run's by more than 0.5 percentage points.
2. At most 1 % of the scored road points fall on raised cells (outlines overlapping the road).
3. No raised cell with peak depth ≥ 0.30 m (water standing on a roof means the obstacle leaks or the mask is wrong).

If a check fails, the failure and its cause are reported and buildings wait for an amendment written before any further run.
No closure count, label or depth observation is used to choose the height, the source or the method.
