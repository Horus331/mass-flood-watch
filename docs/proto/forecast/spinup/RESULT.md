# SPINUP_D3 result (20 Dec 2026): adopted

Plan: docs/proto/forecast/SPINUP_D3.md (written before the run). Test: the 15 Dec 00Z District cycle, same 8 members, SPINUP=12 PHASE=1,
no site output (readout spinup_test_2026121500_kofn.json and _times.txt in this folder). Compared with the original run (commit 651af1ef7).

| check | rule | result |
|---|---|---|
| 1 | at least 5 of the 7 start-up segments fall to k <= 1 | pass: all 7 (Route 117 Lancaster 5 -> 1; Route 9 Framingham 52428 and 52497 4 -> 0; Salem End Road 4 -> 0; Little Tree Lane 2 -> 0; Knight Road 2 -> 0; Route 62 Berlin 2 -> 0) |
| 2 | Ash Street Clinton (k 8) and East Park Terrace (k 4) within 1 | pass: 8, 8 and 4, unchanged |
| 3 | spin-up hours read from MRMS | pass: every member read 12 observed hours before its cycle (2-11 mm max) |
| 4 | solve time up 30 % at most | pass: 2,582-2,878 s per member against 2,539 s, at most +13 % |

Likely closures 12 -> 5, possible 12 -> 18 (the extra possibles come mostly from real rain in the 12 h before the newest member).
Adopted: forecast_d3.slurm now defaults to SPINUP=12 PHASE=1, matching the live forecast. Ash Street Clinton stays at k 8 with little rain;
that is not start-up water and stays on the backlog (water held in a hollow with no outlet).
