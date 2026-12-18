# LADDER1: the full return-period ladder for District 3 roads (written 18 Dec 2026, before any run)

**Why.** DESIGN1 runs the 10-year and 100-year storms. The literature idea filed on 18 Dec asks for the rest of the ladder, so every road
gets the rarest-storm-it-survives number that planners use: the smallest return period that closes it. This ranks roads; it decides
nothing, and the 3 % headline is unchanged.

**Rain and model.** Exactly DESIGN1 (PREREG_DESIGN1.md): NOAA Atlas 14 Volume 10 partial-duration depths, 24-hour alternating-block
hyetograph per Atlas 14 cell, point rainfall with no areal reduction, deployed settings, LF_PHASE off, 20 m, the same 26 tiles, one pinned
commit. New return periods: 2, 25, 50, 200 and 500 years (plan `design_v2`, 130 tasks, `python proto/design_plan.py --ladder`). The 200-
and 500-year grids were added to `data/atlas14/na14_d3_pds.npz` on 18 Dec 2026 from the NOAA HDSC service (median District 3 24-hour
depth: 2-yr 80.9, 10-yr about 125, 25-yr 153.7, 50-yr 174.3, 100-yr 197.0, 200-yr 224.9, 500-yr 267.5 mm); the older grids are unchanged
byte for byte.

**Order.** The design_v1 smoke tile must finish cleanly first. Then one ladder smoke tile (the 2-year storm on the first tile), then the
rest, after the design_v1 runs, so the long partition stays open for the storm tests.

**Outputs** (`proto/design_rank.py`, which now merges every return period present):
- `roads_<T>yr.csv` for each return period, and `roads_ladder.csv`: per segment, the smallest return period at the red line
  (p_close ≥ 0.5), the smallest deeper than 30 cm, and p_close and depth at each return period.
- `LADDER1.md` / `.json`: per return period, roads at the red line, roads deeper than 30 cm and roads that first reach the red line there;
  the 25 roads that close in the most frequent storm.
- **Monotonicity check** (fixed now): a road at the red line in one storm should stay there in every rarer storm. The share that drops
  off between neighbouring return periods is counted and reported. Above 2 % at any step is a model problem to explain before the ladder
  is given to anyone; it is not smoothed away.

**Later, reporting only.** Ranking the roads by their ladder return period is a static map. Its 3 % rate on the held-out storms (same sites,
same 30 m matching, same storms as the headline) will be reported beside the model and the static H×V×C score. It is a candidate only if
it is 5 points or more above the model with written records and the paired bootstrap interval excludes 0, as in PREREG_LIT1.md test C.

**Known limits, stated with every result.** The model under-predicts river rise (DEPTH1), so river-side depths are likely low; AMC II is
average wetness; point rainfall overstates a district-wide storm, more so for the rare ones; the 500-year grid is an extrapolation by NOAA
and its confidence band is wide.
