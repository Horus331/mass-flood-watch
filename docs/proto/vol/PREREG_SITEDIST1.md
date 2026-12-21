# SITEDIST1: does the extra water land near the report sites? (written 21 Dec 2026 ~14:00Z, before any SITEDIST1 number)

Descriptive only: no pass/fail, no change to MEASURE.md or to the VOL1 step 2 pick. Seen before writing: VOL1_CHECK (the three check
beds: flooded area up 4-8x, report sites still not caught). Not seen: any distance or HAND number below.

## Runs

VOL1 step 1 beds (sep2023, ev20170712, ev20221222, ev20230702, ev20231218) and the post-hoc check beds (ev20180814w3, ev20230706w3,
ev20250510w3), arms A-D, from their segpd.json (road segments with depth, label matches; SCORE_AUDIT=1).

## Measures, per report site (one site = the score_v2 site cluster)

1. Distance from the site's matched road segments to the nearest road segment with 0.10 m or more of water in the box, per arm
   (road-network distance proxy: straight-line distance between segment vertices; cells off the road are not seen by segpd).
2. HAND and drainage area of the site's segments (District features file, hand_m and area_km2) as a percentile of the box's
   segments. Reported twice: all segments, and leaving out segments with hand_m = 0 (the known stream-mask flaw, where the water mask
   counts as stream and about half of District segments get HAND 0).
3. Whether the site's segment is within 30 m of a mapped stream line (docs/drain/streams.json) or has hand_m = 0.

## Reading (fixed now)

- If the median distance (1) stays above 200 m in every arm and the site HAND percentiles (without the HAND-0 segments) sit above the box
  median, the misses are about where the water goes (HAND v2, routing, no street-drainage term), not how much; HAND v2 then moves
  ahead of CAL1 in BACKLOG (PREREG_VOL1 Amendment 2).
- If instead most sites are within 100 m of wet roads in arm C but under the cut, the 0.10 m threshold or the ranking is the issue.
- Otherwise reported as mixed.
