# HAND2: height above the nearest drainage, done properly (written 22 Dec 2026, before any HAND v2 build or run)

From VOL1 step 2 (VOL1_STEP2.md, Amendment 2 of PREREG_VOL1): more water caught almost no more report sites (161 extra flagged roads,
1.2 extra sites), so where the water goes is the next fault to fix, ahead of CAL1. Plan from the autopilot hand-off of 22 Dec 11:45Z,
checked by the thread.

## What is wrong now
`hand_m` (proto/closure_ml.py) is the road's height above the Euclidean-nearest stream or water cell, capped at 20 m, and the stream
mask includes the water mask (lakes, ponds, reservoirs). So about half of all District segments read HAND 0 (24 Dec PREREG item 11),
and 104 of 117 report sites in SITEDIST1 read HAND 0, while only 29 lie within 30 m of a mapped stream. HAND says almost nothing at the
places that flood.

## Build (GitHub Actions; no Turing time)
1. Ground: the 10 m DEM tiles (data/dem10), pysheds fill and D8 as in proto/culvert_area.py.
2. Streams: rasterized NHDPlus HR flowlines only, no water-body polygons (lake interiors are crossed by the flowlines that run through
   them). Sensitivity versions: streams from flow accumulation at 0.25 km2 and at 1 km2.
3. HAND = height above the stream cell that the D8 path drains to (not the nearest cell in a straight line). Segment value: the median
   along the segment; the minimum is reported beside it.

## Checks (written before the build)
- (a) District segments with HAND 0 fall from about half to 10 % or less.
- (b) Report sites with HAND 0 fall from 104 of 117 to no more than the 29 within 30 m of a mapped stream plus 10.
- (c) No segment inside or along a lake or reservoir (for example Ash Street, Clinton, by the Wachusett Reservoir) gets HAND 0 from
  the water body alone.
- (d) Descriptive: the Lancaster St / West St, Leominster site of Aug 2026 (DRAINS.md) is reported with its HAND v2; no pass / fail.
If (a)-(c) fail, HAND v2 is not used, and the cause is reported.

## Use (only after (a)-(c) pass)
1. Rerun the static H x V x C list and SITEDIST1's site-HAND percentile on the open storms only (not held-out).
2. Feed HAND v2 into the static score or RANK1 only after that, with its own pre-registration; then judge once on the 23 held-out storms
   at 3 % against 32 % (baseline 26.8 %, 33 of 123, restated under SETTINGS_PARITY1 first), with the red-line rate and the share of
   roads flagged beside it. A move under about 5 points can be noise.
3. The 24 Dec frozen list (d) stays frozen; HAND v2 goes beside it, descriptive only (24 Dec PREREG item 11).
Order: after the 24 Dec shadow runs take Turing first; the build itself needs no Turing time.
