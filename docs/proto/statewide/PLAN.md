# Statewide map: fast 20 m picture plus 1 m boxes (plan, 13 Dec 2026)

Mo's choice (13 Dec 2026, 09:47 UTC): "Fast map plus 1 m boxes". Builds on `docs/proto/district/ARCHITECTURE.md` (1 Nov), which already
recommended 20 m district runs plus a water surface drawn on lidar for the viewer.

## What it is
1. **Whole state at 20 m.** The frozen model, unchanged, run on every MassDOT district (District 3 as now; Districts 1, 2, 4, 5 and 6
   with the same HF input tiles and OSM roads where no MassDOT segment graph exists). About 68 M cells for the state, run as district
   jobs in parallel on Turing (one 20 m District run takes about 23 min of solver time on one A100, measured).
2. **The fast picture.** The 20 m water surface (ground + depth) is drawn on the 1 m lidar ground with buildings, so the map shows water
   between buildings. It is a drawing of the 20 m run, not a new model run, and it is labelled that way. It goes on the map only after
   the check in `PREREG_FASTMAP.md` (against the four 1 m runs with buildings) passes.
3. **1 m boxes where it matters.** Real 1 m runs with buildings, nested in the 20 m run, around the roads the 20 m run flags. They go
   live only after the held-out 1 m test (P4, option (i): the 29 District 3 held-out sites at 1 m), frozen before any run.

## Size on the wire
- Never send 1 m depth. Send the 20 m water surface (smooth, 2 bytes per wet cell) and 1 m ground tiles (static, cached once by the
  browser), and work out depth = surface - ground on the device. Only wet cells are stored (about 2 % of land in a large storm,
  District 3 Sept 2023). Tiles are fetched only for the view on screen.

## Order of work
1. `PREREG_FASTMAP.md` (this folder), frozen before any reading.  2. `proto/fastmap.py` and the Turing check (`finegrid.slurm`
STEP=fastmap).  3. District boxes and OSM roads for Districts 1, 2, 4, 5, 6; one statewide replay on Turing.  4. Viewer: surface +
ground tiles, depth on the device.  5. P4 held-out 1 m test (frozen first).
