# MISS1 decision (21 Dec 2026): the biggest cause of misses is "model short of water"

Rule: PREREG_MISS1.md Amendment 2. All 18 Amendment 3 reruns are in (reruns_pending 0), so the 23 Dec date is not needed.

- View (c): 60 runs, 360 sites, 68 caught at 3 %, 292 missed.
- STREET (street-drainage misses outside box-dry runs) 65 vs WATER (misses in runs the model left dry, plus stream misses) 204.
  STREET - WATER over storms, 95 %: -195 to -73. Without other_damage-only reports: 54 vs 204. All three conditions for "street" fail.
- All 18 reruns stayed box-dry, including ev20230706w3 (102 mm) and ev20250510w3 (121 mm).
- 9 reruns are still rain-short and counted apart: 6 cold-season storms where 83-100 % of the precipitation fell as snow under the
  LF_PHASE filter (ev20180123, ev20230125, ev20230314, ev20240124, ev20250216, ev20260303: correct handling, not a window fault), the
  2 Amendment 2 reruns, and ev20210527 (May, no snow): its window held 64.6 mm District maximum, but the storm's box got 40 mm against a
  District median of 89 mm, so the rain fell mostly outside the box (box placement, noted, not rerun).

Next: one fix only, VOL1 (docs/proto/vol/PREREG_VOL1.md), judged once on the 23 held-out storms against 32 % at the 3 % budget.
Feature freeze holds for everything else. Street drainage stays a known gap (no pipe data yet), not the first fix.
