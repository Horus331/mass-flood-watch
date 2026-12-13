# Curbs step (a): result (rule in LIDAR_CHECK.md applied once, 13 Dec 2026 11:45Z)

Run: Actions curbs_lidar, run 49105034593. Numbers: lidar_check.json. Cross-section sides measured, `Curb = 3` / `Curb = 0`:
L1 1,142 / 2,348; W1 3,436 / 892; M1 2,082 / 934; L2 has no curbed pieces in the Road Inventory (0 / 686).

| grid | box | median step S, curb / no curb (m) | median ridge H, curb / no curb (m) | sides with H >= 0.10 m, curb / no curb |
|---|---|---|---|---|
| 0.5 m | L1 | 0.147 / 0.150 | 0.207 / 0.215 | 70 % / 71 % |
| 0.5 m | W1 | 0.149 / 0.115 | 0.214 / 0.140 | 75 % / 59 % |
| 0.5 m | M1 | 0.141 / 0.130 | 0.194 / 0.189 | 73 % / 65 % |
| 1 m | L1 | 0.180 / 0.194 | 0.196 / 0.200 | 68 % / 69 % |
| 1 m | W1 | 0.180 / 0.120 | 0.200 / 0.121 | 72 % / 56 % |
| 1 m | M1 | 0.164 / 0.160 | 0.180 / 0.180 | 69 % / 62 % |

## Verdict (as written)
**The lidar does not show curbs as a separate feature at either grid size** (0.5 m: 0 of 3 boxes pass; 1 m: 1 of 3, W1 only).
So step (b), the burn-in, goes ahead with its own pre-registered box test.

## Reported only
- About 70 % of road-edge sides already have a rise of 0.10 m or more within 4 m of the paved edge, curbed or not. The lidar holds
  road-edge ridges (curbs, berms, sidewalks, lawn edges); the Road Inventory `Curb` code does not pick out which ones.
- So the burn-in should add height only where the Road Inventory says curb **and** the lidar shows no ridge (about 30 % of curbed
  sides). Raising every curbed edge would double-count the ridges already there.
- The paved width (`Surface_Wd`) and the road line position are approximate; the 6 m search window covers most of that error, but some
  rises found may be a sidewalk edge or driveway rather than the curb itself.
