# DESIGN3: the design-storm road list with no start water on lake cells (written 22 Dec 2026 ~06:00Z, before any run)

DESIGN1 (DESIGN1.md) ran with channel start water on lake and reservoir cells. Ash Street, Clinton is in its top 25 at every return
period, already at 2-yr (1.29 m and 0.96 m), which matches the reservoir artifact fixed live by DEM_CREST3. The list for Prof. Tao
(BACKLOG item 3) waits on this rerun.

## Runs
`proto/turing/plans/design_v3.json` (`proto/design_plan.py --v3`): the same 26 tiles, Atlas 14 24-hour storms at 2, 10 and 100 years
(78 tasks), the DESIGN1 common block (deployed settings, LF_PHASE off), plus LF_BASEFLOW_WATER=0. Ranked with proto/design_rank.py and the
same home-tile merge rule as DESIGN1. Trails and unnamed non-roads are dropped from the list for Tao, as already planned.

## Checks (written before running)
- (a) Ash Street, Clinton (segments 25330-25331) is below the red line (p_close < 0.5) at 2-yr and 10-yr.
- (b) Every road in the 2-yr and 10-yr top 25 of DESIGN1 that leaves the top 25 is listed, with whether it lies within 200 m of a
      water-mask cell. The unnamed Framingham segment (rank 1 at 2-yr, 1.69 m) and Route 117, Lancaster are looked at first.
- (c) For segments more than 200 m from any water-mask cell, the red-line count at each return period changes by under 5 % from DESIGN1.
      If it changes more, stop and find out why before any list goes to Prof. Tao.
Queued after the VOL1 step 2 re-run; the 22 Dec 12Z shadow runs go ahead of it on Turing.
