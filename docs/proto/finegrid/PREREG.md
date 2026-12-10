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

## Amendment 1 (4 Dec 2026, 10:55 ET; before any nested or fine run)
Written after the lidar inputs were built (`docs/proto/finegrid/inputs/<box>_provenance.json`: 0 failed tiles, 0 gaps in all four boxes)
and before any run. It fixes how §3 is carried out; the question, readouts and decision rule (§1, §4, §5) are unchanged.

**A. Run box.** Each fine run covers the lidar extent (the §2 box + 200 m on every side). Readouts use the §2 box only, so the inflow
points and the free-outflow edge stay 200 m from every scored road.

**B. Nesting (one-way).** Inflow points are where NHDPlus HR network flowlines with an upstream area ≥ 0.5 km² cross into the run box
(first-order streams; the box is ~2.4 km across); entries closer than 250 m are merged (the 20 m run reports flow over an 11 × 11-cell,
220 m block, so no two entries share one). Script: `proto/finegrid_nest.py flowlines` → `inputs/<box>_entries.json`. The flow at each entry
is the 30-min outflow series of that block in a **20 m District run** with the deployed District settings (CN × 0.88 AMC II, 2 mm/h,
`LF_PARITY=1`, `LF_NOTCH_FIX=1`, `LF_CHAN_ENFORCE=1`, MRMS) and `LF_GAUGES=inputs/gauges_<storm>_nest.json`, on one A100. The same run is the
**20 m reference** of §3 (its depths in the box). Water that enters the run box as sheet flow outside mapped streams is not represented
(reported as a limit; the 200 m margin carries its own rain).

**C. Rules carried to the fine grids, set from the deployed 20 m physical sizes (not tuned):**
- Inflow point: 60 m inside its edge, on the lowest channel cell within 80 m along the edge (the 20 m values of 3 and 4 cells;
  `LF_INFLOW_INSET_M=60`, `LF_INFLOW_SEARCH_M=80`).
- Crossing notch: a square of ~60 m (the 20 m 3 × 3 cells; odd cell count nearest 60 m: 70, 65, 62, 61, 60.5 m at 10, 5, 2, 1, 0.5 m;
  `LF_NOTCH_M=60`); lowest ground searched within 40 m as deployed (`LF_BREACH_M`, already in metres). Keeping the notch size fixed
  isolates the terrain resolution; culvert representation is P2's question.
- Channels: the 30 m channel raster is ~30 m wide on a 1 m grid, so at the fine grids the flowlines are rasterised at the run grid
  (`LF_FINE_CHAN=inputs/<box>_flowlines.json`): cells within max(W/2, 0.71 × cell) of a flowline, W and bankfull depth from the upstream
  area by the same Bieger et al. (2015) relations as the 30 m raster; burn depth unchanged (depth × min(W / cell, 1)). The lakes and wide
  water mask stays the 30 m raster's.
- Land cover, soils and imperviousness: the 10 m / 30 m layers repeated onto the grid (as built in `LF_FINE_DEM`).
- Road points (§4.1): fixed points every 10 m along each inventory segment inside the §2 box, the same points at every grid; depth =
  the deployed closure depth grid (`PROTO_RES_CONSISTENT=1`, start-up water at rain onset removed) at the cell holding the point.
  Closure decisions (§4.2): the deployed rule as run (`prototype.py` via `forecast_ens.py proto`, k scaled to 20 m of road).
- Segments scored for §4.2: inventory segments lying wholly inside the run box with at least one road point inside the §2 box.

**D. Order.** (1) inputs workflow `finegrid_nest.yml`; (2) three 20 m District runs (sep2023, aug2021, aug2023b) on A100; (3) inflow files
per box from those runs; (4) 10 → 5 → 2 → 1 → 0.5 m per box on A100, each grid queued after the previous one's time is known;
(5) readout. A grid that exceeds the 12 h limit or the GPU memory is recorded as such and the finer grids of that box are not run.

### Execution note 1 (4 Dec 2026, 12:40 ET; before any 0.5 m run): 0.5 m terrain source
§3 says 0.5 m comes from the MassGIS 0.5 m mosaic where it covers the box. The MassGIS elevation image service is not that mosaic for
our purpose: it serves 1 m pixels in whole metres (16-bit integers; vs 3DEP 1 m RMSE 0.27–0.30 m = rounding; `inputs/lidar05_probe.json`).
The MassGIS 2021 bare-earth DEM tiles (`be_rasters`, from the "latest and best" tile index) are native 0.5 m, float32, NAVD88: they cover
all four run boxes completely (9–12 tiles each), and their 2 × 2 block means match 3DEP 1 m with mean difference 0.00 m and RMSE
0.056–0.074 m (`inputs/lidar05_tiles.json`). They were resampled (nearest) from EPSG:6348 onto the 0.5 m run grid in EPSG:26986 and are
now the 0.5 m grids (`data/finegrid/<box>_0p5m.npz`, replacing the 1 m-repeated version before it was used). 1, 2, 5 and 10 m stay on
3DEP 1 m as fetched, so the 1 m → 0.5 m step also changes the lidar product (the difference above is the size of that change; whether 3DEP serves the same 2021 survey here is not checked).

### Execution note 2 (5 Dec 2026, 01:10 ET; after the first L2 readout, before any decision): a reported-only depth figure on wet points
The first readout (L2, 20/10/5/2 m) shows that most road points are dry in every run, so the median |Δd| over all road points (§5) is
small by construction (0.2–0.4 cm). The decision rule is **not changed**. Each pair in the readout now also reports, for information only,
the median and 90th percentile |Δd| over road points wet (≥ 5 cm) in either run, and the number of such points. It is labelled post hoc
and does not enter the choice of the working resolution. With 13–19 scored segments in L2, one segment changing its decision is 5–8 %.

### Execution note 3 (5 Dec 2026, 13:35 ET; after the M1 and W1 0.5 m readouts, before L1/L2 0.5 m and before any decision): lidar-source side check
In M1 the 1 m → 0.5 m pair misses the closure bar (93.9 %, 9 of 147 segments; W1 passes at 95.3 %). Per execution note 1 this step changes the
lidar product as well as the cell size. To show how much of the change is the source, a **reported-only** side run is added for M1 and W1:
the same 1 m run with the terrain taken from the MassGIS 2021 0.5 m grid as 2 × 2 block means (`data/finegrid/<box>_mg1m.npz`, made by
`.github/workflows/finegrid_mg1m.yml`; run name `fg_<box>_mg1m`; deployed settings and nesting as the other runs). Side readout
(`<box>_readout_src.json`): 3DEP 1 m → MassGIS 1 m (source only, same cell size) and MassGIS 1 m → 0.5 m (cell size only, same source).
**The decision rule (§5) and the main ladder are not changed**: the working resolution is chosen from the main 20/10/5/2/1/0.5 m table
exactly as written; the side check only explains the 1 m → 0.5 m step in the result write-up.

## Amendment 2 (8 Dec 2026, 16:05 ET; Mo's decision of 7 Dec 04:22 ET, confirmed 8 Dec 15:41 ET; before any run below)
The §5 rule picked 10 m on a bare surface (no buildings, no inlets). Those are the street-scale features a fine grid exists to resolve, so
"no change below 10 m" without them does not show that finer is unneeded (Mo). This amendment replaces the working-grid choice; the P1
readouts stay on file as the bare-surface benchmark.

1. **Working grid = 1 m in nested boxes.** The 20 m District run feeds the box boundary exactly as in Amendment 1 (same inflow files,
   box + 200 m). 10 m is kept only for fast screening and the parent run. **0.5 m is dropped** (start-up water and cut-cell artefacts,
   `DIAG05.md`; 4–8 h per box).
2. **Features in every run below:** buildings as obstacles (`PREREG_P13_BUILDINGS.md`, `LF_BUILDINGS`, MassGIS outlines of the box) and
   inlets as a capped, clogging-aware sink (`LF_INLETS=1`, `sim/colab/lf_inlets.py` as frozen in `docs/proto/drains/INLETS_PREREG.md`:
   MassDOT inlets everywhere; Leominster municipal structures from the DPW pipe ends in L1/L2; clog 0.5). Marlborough's mapped pipe
   network with SWMM is P2 (`SWMM_PLAN.md` Amendment 2) at 1 m in M1, run after the steps below.
3. **Sink on the GPU, checked first.** The inlet sink is run-tested only on the CPU solver; the CUDA kernel (`LF_PATCH_CUDA_SINK=1`) is
   compiled but untested. Before any 1 m inlet run: M1 at 2 m with buildings + inlets, once on the CPU build and once on the patched GPU
   build. The GPU build is used for the runs below only if removed volume agrees within 1 % and the median |Δd| at the fixed road points is
   ≤ 1 cm with ≥ 99 % same closures. Otherwise inlet runs use the CPU build; a box that does not finish in 24 h at 1 m is run at 2 m and
   this is reported.
4. **P1.3 at 1 m:** each box at 1 m with buildings only (no inlets) against the P1 bare 1 m run; the three checks of `PREREG_P13_BUILDINGS.md` §4.
5. **Convergence re-run with features:** each box at 1, 2 and 5 m with buildings + inlets; readout as §4 (fixed 10 m road points), pairs
   1 m vs 2 m and 2 m vs 5 m. **Production may move to 2 m only if 2 m passes against 1 m in every box under the §5 bars** (median
   |Δd| ≤ 3 cm and ≥ 95 % same closures); otherwise production stays at 1 m. 5 m vs 2 m is reported only.
6. **Then P4** at the grid step 5 chooses (`docs/proto/P4_DESIGN_DRAFT.md`, frozen before any P4 run). Development storms only; nothing live.

### Amendment 2, step 3 result (8 Dec 2026, 19:55 ET): inlet runs use the CPU build

M1 at 2 m with buildings + inlets (`fg_M1_2m_bi_cpu` vs `fg_M1_2m_bi_gpu`; `docs/proto/turing/finegrid/M1_sinkcheck.json`): median road-point
|Δd| 0.0 cm (p90 0.1 cm; wet points 0.3 / 1.7 cm), same closures 100 %. The removed-volume condition (within 1 %) **cannot be shown**: the CUDA
solver's `.mass` file books neither rain nor outflow (both columns 0), so the water the sink removed cannot be formed from it (the number the
check script printed is not meaningful). By the rule, the GPU is used only if all three conditions hold, so **every inlet run uses the CPU
build** (`LF_EXE=~/scratch/lisflood/build_cpu/lisflood LF_EXE_CUDA=0`). Cost is small: M1 at 2 m took 11 min on 16 CPU cores (2.5 min on the
A100). Buildings for those runs wait on PREREG_P13_BUILDINGS.md Amendment 3 (§5 there).

### Amendment 2, deviation 1 (10 Dec 2026, 05:50 ET): Leominster at 1 m with buildings + inlets rerun beyond the 24 h limit

Step 3 says a box that does not finish in 24 h at 1 m is run at 2 m and reported. `fg_L1_1m_bi2` and `fg_L2_1m_bi2` stopped at the 23 h
solver limit (10 Dec 08:53Z); L1 and L2 were reported at 2 m as the rule says (`L1_readout_bi2b.json`, `L2_readout_bi2b.json`). **Deviation,
Mo's yes (work board `grid-1m`, 10 Dec 05:10 / 05:33 ET):** both are rerun at 1 m with the same settings on Turing's long partition
(`fg_L1_1m_bi3`, `fg_L2_1m_bi3`; CPU build, 16 cores, 7-day slot, solver limit 150 h), each followed by the 5 / 2 / 1 m readout (`_bi3`) and a
rain check. The decision rule (§5 bars, 2 m must pass against 1 m in every box) is unchanged, and the working grid is already decided at 1 m
by W1 (2→1 m 94.8 % same closures), so these runs cannot change the decision; they complete the table. Timing note: the two runs were
queued at 05:38 ET, twelve minutes before this note was written; no output existed at either time.

### Amendment 2, step 3 re-check (10 Dec 2026, 07:10 ET; before any run of it): a counter for the water the sink removes

The 8 Dec check failed only because the removed-volume condition could not be formed: the CUDA `.mass` file books neither rain nor the
sink (`cuda/stats.cpp` writes 0 in that column). Both solvers now count it themselves (opt-in `LF_PATCH_SINK_COUNT=1`,
`w9_lisflood.patch_sink_count`, built only by `proto/turing/build_sinkcount.slurm` into `~/scratch/lisflood_sinkcount/`; production builds
untouched): every mass interval each writes the cumulative m³ removed to `mfw_sink.txt` (CPU: `InfilTotalLoss`, which is the sink alone
with solver infiltration off under `LF_PARITY=1`; CUDA: an atomic sum in the sink kernel). The CUDA kernel also takes the CPU solver's
condition for draining a cell (depth above `DepthThresh`, as `FPInfiltration`), so both solvers apply the same rule. Both builds must pass
the closed-box probe (water removed within 5 %, counter within 1 % of the water the probe lost; the CPU counter was checked locally
before this note: 19,200 m³ counted, 19,200 m³ lost).

**Run and rule (unchanged from step 3):** M1 at 2 m with buildings (Amendment 3: flat roofs, 2 m road strips) + inlets, once on each
counter build (`fg_M1_2m_bic_cpu`, `fg_M1_2m_bic_gpu`), then `finegrid STEP=sinkcheck`: the GPU build is used for inlet runs only if the
removed volume (counters at the last common mass time) agrees within 1 %, the median |Δd| at the fixed road points is ≤ 1 cm and ≥ 99 %
of closures are the same. Reported only, not part of the rule: M1 at 1 m on the GPU counter build (`fg_M1_1m_bic_gpu`) against the clean
CPU run `fg_M1_1m_bi2` (solve time, |Δd|, same closures). If the rule passes, moving inlet runs to the GPU goes to Mo before any
production run uses it.

### Amendment 2, step 3 re-check result (10 Dec 2026, 09:10 ET): GPU still not used for inlet runs

`docs/proto/turing/finegrid/M1_sinkcheck.json` (`fg_M1_2m_bic_cpu` vs `fg_M1_2m_bic_gpu`, counter builds, buildings + inlets): median
road-point |Δd| 0.0 cm (p90 0.1 cm; wet points 0.4 / 1.5 cm), same closures 100 %, but **removed volume 11,783 m³ (CPU) vs 12,208 m³ (GPU) at
t = 64,800 s: 3.6 % apart, over the 1 % bar.** By the rule all three must hold, so inlet runs stay on the CPU build. Solve time 2,390 s (CPU,
16 cores) vs 149 s (A100). Both counters passed the closed-box probe, so the gap is in how the two solvers apply the sink during a storm
(source order: the CPU solver applies it after the flux step and before that step's rain, `iterateq.cpp`; the patched GPU kernel after
that step's rain and before the time-step update, so it acts on deeper water with the previous step's dt), not in the counting. Not tuned;
no new GPU variant is tested against this rule without a new note.
