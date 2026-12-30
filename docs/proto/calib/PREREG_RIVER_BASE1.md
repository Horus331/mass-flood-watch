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
