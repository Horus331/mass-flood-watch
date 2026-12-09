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

## 5. Result of the first building runs (1 m, 8 Dec 2026) and Amendment 3

Written 8 Dec 2026 (19:50 ET), after the checks of §4 and the diagnostic, **before any further building run**. Files:
`docs/proto/turing/finegrid/<box>_bldcheck.json`, `<box>_blddiag.json` (`proto/finegrid_nest.py bldcheck`, `proto/finegrid_blddiag.py`).

| box | check 1 (mass) | check 2 (road points on raised cells) | check 3 (raised cells ≥ 0.30 m) | readout vs reference |
|---|---|---|---|---|
| L1 | see note | 5 of 4,259 (0.12 %) pass | **90 cells fail** (4 clusters, max 1.16 m) | median \|Δd\| 0.0 cm, 98.6 % same closures |
| L2 | see note | 1 of 996 (0.10 %) pass | 0 pass | 0.0 cm, 100 % |
| W1 | see note | **93 of 7,871 (1.18 %) fail** | **2 cells fail** (max 0.46 m) | 0.0 cm, 99.8 % |
| M1 | see note | 9 of 4,492 (0.20 %) pass | 0 pass | 0.0 cm, 100 % |

**Check 1 cannot be formed as written for these runs.** The runs use the CUDA solver, whose `.mass` file books neither rain nor outflow
(both columns stay 0; the difference ends up in its volume-error column). So the water balance of §4.1 has no input total to divide by; the
numbers the first `bldcheck` printed for it are not meaningful and are not used. Reported instead (not a gate): the solver's own error column
summed over the run and the stored volume are close between the reference and the buildings run in every box (Σ|Verror|: L1 2.395 vs 2.394
million m³, L2 3.181 vs 3.313, W1 1.155 vs 1.157, M1 0.137 vs 0.136; end volume within 2.5 %).

**Causes (diagnostic, reporting only).**
- *Check 3, L1 and W1:* every failing cluster is enclosed by raised cells (it touches no open cell), is far from any inflow point (≥ 534 m)
  and the box edge (≥ 214 m), and fills from 5.5 h, the start of the heavy rain, staying ≥ 0.30 m for 13–31 h. The roof was made as lidar + 10 m,
  so it copies every hollow of the bare-earth surface under the building; rain on a large roof runs to the hollow and stays there (breaching
  never cuts a building). This is roof storage, not a leak of the obstacle: water stored on roofs instead of reaching the ground.
- *Check 2, W1:* 75 of the 93 points lie on four unnamed highway segments in Worcester (Kelley Square / Route 146 area, segments 673, 44545,
  44544, 44513), the rest on Shirley St, Tainter St, Hacker St and others: outlines of the 2-D layer that overlap the road centreline
  (structures over or beside the road), so the road itself was blocked.

**Amendment 3 (the method for every later building run):**
1. **Flat roofs:** each outline is raised to one level, the highest lidar cell inside it + 10 m (`LF_BUILDING_ROOF=flat`), so no roof holds a
   hollow. Rain on a roof still runs off it onto the ground beside it.
2. **Roads stay open:** cells within 2 m of a centreline of the scored road network (`docs/graph_segments.json`) are never raised
   (`LF_BUILDING_ROAD_M=2`), in addition to channels, open water and crossing notches. Check 2 is then met by construction; the number of
   outline cells left open for roads is reported instead.
3. **Check 1** for CUDA runs = the reported comparison above (not a gate), stated as such in the result.
4. Checks 2–3, the readout and everything else in §1–4 are unchanged. The four buildings runs are repeated at 1 m with 1–2; buildings enter
   the Amendment 2 convergence runs only if all four boxes then pass.

The values (flat roof at the highest lidar cell, 2 m road strip) are fixed from the geometry above only: no closure count, label or depth
observation was looked at to choose them.
