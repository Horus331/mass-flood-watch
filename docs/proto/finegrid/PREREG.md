# P1 fine-grid benchmark: rules fixed before any run (4 Dec 2026)

Physics Round 2, item P1 (`claude/model_colab/2026-12-04_Prompt_Physics_Round2.md`, Mo-delegated 4 Dec 09:25 ET). **Development storms and
boxes only; no held-out storm is run or read under this file.** Nothing live.

## 1. Question
What is the coarsest grid at which modelled water on the roads stops changing when the grid is refined, and can the model run there?

## 2. Boxes (EPSG:26986, metres; fixed now)
| Box | Storm (development) | Extent x0, y0, x1, y1 | Why |
|---|---|---|---|
| L1 Leominster downtown | sep2023 | 176800, 918600, 178800, 920600 | densest 2 × 2 km window of Sept 2023 labels (27 storm reports, 6 DPW points), Exchange St area |
| L2 Leominster Wachusett St | sep2023 | 174000, 915500, 177000, 917500 | 31 DPW edge washouts on Wachusett St (the largest miss cluster) |
| W1 Worcester | aug2021 | 173000, 887200, 175000, 889200 | densest 2 × 2 km window of Aug 2021 labels (4 of 15) |
| M1 Marlborough | aug2023b (18 Aug 2023) | 196400, 898200, 198600, 900200 | city sites M1–M3 (Mowry Brook culverts) and M5–M7 (drain surcharge); M4/M8 lie 3 km west, outside |

Marlborough has been development data since 1 Dec (city reply read); Sept 2023 is the calibration storm. Nothing here is a test.

## 3. Grids and runs
- Grids: **20 m (reference, the deployed District run's own depths in the box), 10, 5, 2, 1, 0.5 m**. 0.5 m is run where memory and the 12 h
  limit allow; if not, that is reported as the compute limit.
- Same rain (MRMS, as the District run), same loss settings (CN × 0.88, soak-in 2 mm/h, `LF_PARITY=1`), same crossings set (v1).
- Boundary: one-way nesting from the 20 m District run (`LF_INFLOW=file`: inflow where channels cross the box edge, free outflow).
- Terrain: 3DEP 1 m lidar resampled (mean) to each grid; 0.5 m from the MassGIS 0.5 m mosaic where it covers the box, else 1 m repeated
  (reported). Channels, crossing notches and Manning n carried over by the same rules, scaled to the grid; any rule that needs a new
  length constant (e.g. notch width) is set from physical size (road crest width), not tuned, and written here before the run as an amendment.
- Buildings are **not** in this benchmark (they come next, P1.3, on the chosen grid), so the convergence test isolates resolution.
- One GPU type (A100) for every run (rerun variation found 4 Dec, `docs/proto/culvert_sizes/RESULT.md`).

## 4. Readouts (per box, per grid)
1. Depth at the road points (every 10 m along each inventory segment in the box), crest-relative as deployed (start-up water removed).
2. Segment closure decision as deployed (second-deepest point ≥ 30 cm, P ≥ 0.5).
3. Runtime on one A100, peak GPU memory, cells, mass balance error.
4. Change between successive grids g and the next finer g′: median and 90th-percentile |Δd| at road points; share of segments with the same
   closure decision.

## 5. Decision rule (fixed now)
The **working resolution** is the coarsest grid g such that, against the next finer grid g′, in **every** box:
- median |Δd| at road points ≤ 3 cm, **and**
- the closure decision is the same on ≥ 95 % of segments,
- **and** g solves one storm box in ≤ 12 h on one A100.

If no grid down to 1 m meets the change criteria, the finest feasible grid is used and the result is reported as "not converged at the
lidar limit" (3DEP vertical accuracy ~10 cm RMSE vs curb heights ~15 cm). If 0.5 m is needed and feasible, 0.5 m is used.
Reported regardless: the full convergence table, compute per grid, and the depth change at the named sites (Wachusett St, Exchange St,
Marlborough M1–M3, M5–M7, Worcester sites).

## 6. Then (separate files, each written before its run)
P1.3 buildings as obstacles on the chosen grid; P1.4 nested production layout (which towns can run fine-grid); P2 drainage on the fine grid
(SWMM_PLAN amendment first); P4 design and held-out pre-registration.
