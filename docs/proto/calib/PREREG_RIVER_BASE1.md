# RIVER_BASE1: which start water made the false closures, and do rivers need a steady flow? (shadow only)

Written 31 Dec 2026 00:05Z, before any run. Nothing live changes. Held-out 26.8 % (33/123) is untouched. Cause: 28 Dec PREREG Op note 78.

## Step 0: count
- On the Framingham box (192000,892000,212000,912000) and the Clinton box, print the cells LF_BASEFLOW_WATER=0 empties, split into
  (a) inside an NHDPlus HR waterbody polygon of lake/pond or reservoir type, (b) channel cells over 50 km2 outside (a), (c) the rest.
- Fix the w9 log line wording (says 'lake/reservoir cells').

## Step 1: lake-only option (new value, default unchanged)
- LF_BASEFLOW_WATER=lake: start water removed on (a) only.
- Zero-rain 24 h runs (START_POOL1 arm 1 set-up) on both boxes. Pass: 5 or fewer of the 20 Framingham roads close; Ash Street 25330
  and 25331 stay open. If the roads come back, the source is river cells: report it and keep today's setting.

## Step 2: steady river flow at the box edge
- ev20180302 with LF_GAUGES set, edge inflow (lf_inflow.py, LF_INFLOW_SCOPE=edge, with the EDGE1 entry fix) at a constant USGS flow at
  t0 scaled by drainage area, on the setting step 1 leaves standing.
- Pass: modelled flow at Saxonville (Sudbury) and Maynard (Assabet) at hour 12 within 0.7 to 1.3 of USGS, and no road closes before
  the rain that is open in step 1.
- The 13 Dec inflow test (docs/proto/inflow/RESULT.md) was not adopted because the roads named in reports did not change and its
  edge search put water at some exits (EDGE1). This step is about the river level before rain, not about road recall, and uses the fix.

## Step 3: open storms (only after steps 1-2 pass)
- 3 % rate, red-line rate and share flagged side by side with base_v1 and bw0_v1; under 5 points is noise; no gain claimed.

## Amendment 1 (31 Dec 2026 02:00Z, written before the lake count; after the area-only count of step 0)
- The first step 0 readout (docs/proto/turing/river_base1_step0) split the emptied cells only by drainage area (24,361 emptied of 54,523;
  11,864 over 50 km2 holding 1.42 of 1.54 million m3). That does NOT show rivers rather than lakes made the false closures: a lake on a
  big river (the Framingham reservoirs on the Sudbury) also drains more than 50 km2.
- The lake layer: docs/water.json (the map's water layer; 'lakes' = waterbody polygons, 'areas' = river-area polygons; lon/lat =
  origin (-73.6, 41.1) + cumulative integer steps / 100000, as docs/lab.html decodes them). Its source and date are not recorded in
  the repo, so it is a stand-in for NHDPlus HR waterbodies, stated as such.
- Split, cells and m3: (a) inside a 'lakes' polygon, (b) inside an 'areas' polygon and not (a), (c) over 50 km2 outside (a) and (b),
  (d) the rest. Same two finished start.wd files, no model run. Step 1's LF_BASEFLOW_WATER=lake uses mask (a).
- Clinton: no finished pair of zero-rain runs exists there; its count comes with step 1's runs. Step 1 marks unchanged.

## Step 0 result (Amendment 1 split; readout river_base1_step0b, 31 Dec 02:07Z; Framingham box only)
| class | cells | m3 | mean start depth |
|---|---|---|---|
| (a) in a lake polygon | 6,114 | 294,504 | 0.12 m |
| (b) in a river-area polygon | 4,250 | 507,444 | 0.30 m |
| (c) channel over 50 km2 outside (a), (b) | 5,484 | 663,951 | 0.30 m |
| (d) the rest | 8,513 | 69,486 | 0.02 m |
| all | 24,361 | 1,535,385 | |
Lakes hold 19 % of the removed water, rivers ((b) + (c)) 76 %, (d) 4.5 %.

## Amendment 2 (31 Dec 03:00Z, written before the per-road count and before any (d)-only run)
- The autopilot (NEAR_WATER1, its own measure, not reproduced yet) finds none of the 20 Framingham roads within 60 m of a lake polygon,
  and 14 of them (300, 302, 13823, 15393, 20776, 27813, 28034, 33711, 45459, 45502, 46341, 46350, 46356, 52428) 428 m or more from
  every lake, river area and mapped river line in docs/water.json; in arm 1 two roads about 1.2 km from mapped water pass 30 cm at
  0.1 h. Its inference: the source is class (d) (small channel cells, probably ftype 558 paths along brooks) or water let down from
  upstream ponds. So step 1 (lake-only) is expected to fail its mark; the mark stays as written.
- (i) No model run: for each of the 20 roads, the removed start water within 100 m by class a to d, the largest start depth there, and
  (d) split at 5 km2 drainage.
- (ii) One more zero-rain arm on the same box (START_POOL1 arm 1 set-up), start water removed on (d) only. Marks, fixed now: (d)-only
  leaves 4 or fewer of the 14 closed -> small paths are the source, and lakes and rivers may keep their water for step 2; 10 or more
  still closed -> not (d); 5 to 9 -> partial, report counts. Shadow only; no 3 % claim; held-out 26.8 % untouched.
