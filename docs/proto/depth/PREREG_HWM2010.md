# HWM2010: the model against the 67 USGS high-water marks of the March-April 2010 flood in District 3

Written 2026-12-18, before any model run of 2010 exists and before any model number at these marks is seen.

## Why
The 3% road measure scores where floods happen, not how deep. DEPTH1 checks depth at river gauges (tier A: 40 gauge peaks). The only
surveyed flood elevations inside District 3 are the high-water marks of USGS Open-File Report 2010-1315 (Zarriello and Bent,
doi 10.3133/ofr20101315): 67 marks in 19 District 3 towns (docs/proto/depth/ofr2010_d3.csv; Sudbury 33, Nashua 16, Assabet 13,
Charles 3, Otter 2), elevations in NAVD 88. This replays the 2010 storms and compares.

## Storms and rain
- mar2010a: t0 2010-03-12T12:00Z, 132 h. mar2010b: t0 2010-03-28T12:00Z, 132 h (rain, then river drain-down).
- Rain: NCEP Stage IV hourly analyses (4 km, radar plus gauges), from the IEM archive, cropped to District 3 and kept in
  data/rain/stage4_<storm>.npz; interpolated linearly to the model cells (sim/colab/lf_stage4.py). The model's normal rain (MRMS)
  starts after 2010, so this is the one input that differs from the deployed model.
- Snow phase off (LF_PHASE=0): the phase step reads HRRR temperatures, which start in 2014. Treated as rain; this is an assumption.

## Model
The deployed configuration (open_base_v1 common settings), 20 m, CPU solver, pinned commit, LF_PHASE=0. Tiles: 20 km boxes chosen
so every mark is at least 3 km inside one tile (proto/hwm2010_plan.py); a mark is scored in the tile where it sits farthest from the
edge. No river inflow from outside the tile in the primary arm (as deployed). An inflow arm is a later step and reported apart.

## Measure (fixed now)
At each mark: the model peak water surface (model ground plus peak depth) at the nearest river or water cell within 60 m (the gauge rule
of proto/score.py), taken as the higher of mar2010a and mar2010b, because a mark records the season's highest water.
- Primary: peak water-surface error, model minus mark (m): bias, mean absolute error, RMSE, and the share of marks within 0.5 m.
- Secondary: rise above the lidar surface at that cell (mark minus lidar vs model surface minus lidar), R2, NSE and KGE on that rise.
- Reported by river, and for marks rated good or excellent apart from fair and poor.
- Marks where the model is dry within 60 m are counted and reported, not dropped.
- No rating words (good, satisfactory) are used until the thresholds are quoted from the source paper.

## What it can and can't say
It checks flood height on the big rivers of District 3 for one season. It doesn't touch the 3% headline and changes no setting.
Without upstream inflow the model is expected to be low on the large rivers; that is reported as it comes.

## Amendment 1 (21 Dec 2026, after the primary result; inflow arm written before it runs)

The primary arm ran with no river inflow from outside each 20 km tile, as this plan said, so its 1.23 m low bias (HWM2010.md) mixes two
things: water that never entered the tile, and any shortfall of the model itself. The inflow arm separates them.

- Runs: the same 18 tasks (9 tiles x mar2010a/b), deployed settings, plus gauged inflow at the tile edge with the 13 Dec inflow code
  (LF_INFLOW=usgs, SCOPE edge, DONOR external, MIN_KM2 10). Inflow inputs are prepared on GitHub Actions (inflow_prep.yml, one file per
  task in docs/proto/depth/inflow_prep); a task whose upstream gauges have no March-April 2010 record runs without them and is listed.
  Plan: proto/turing/plans/hwm2010_inflow_v1.json. Scored with proto/hwm_eval.py unchanged, against the same 62 marks.
- Checks (fixed now):
  1. Nashua plus Charles: the mean water-surface error moves toward zero by more than 1.0 m.
  2. Sudbury plus Assabet: the mean error changes by less than 0.3 m.
  3. Reported beside: the bias using only marks whose model cell lies within 0.5 m of the lidar ground at the mark.
- Reading: if 1 and 2 both hold, HWM2010 is mainly an inflow effect and stops counting as evidence that the model is short of water;
  that question then rests on DEPTH1 (small streams), where box-edge inflow was already ruled out. If 1 fails, the shortfall is real on
  the big rivers too.
