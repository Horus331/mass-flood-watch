# P3 depth observations on the P1 fine-grid runs (reporting only)

Readout `proto/depth_obs.py compare` (`finegrid.slurm STEP=depthobs`, Turing CPU, 6 Dec 2026) on the P1 runs at 10 m and 1 m, next to
the deployed 20 m District runs (`DEPTH_OBS_RESULT_20m.md`). Only observations inside a P1 run box can be read on the fine runs: 4 in
Leominster downtown (L1, Sept 2023 = calibration storm) and 6 in Marlborough (M1, 18 Aug 2023); none in the L2 or W1 boxes.
Depth = model water at the observation; for overtopped crests (lower bound 0.01 m) the verdict uses water relative to the road crest.

| storm | obs | lower bound (m) | 20 m District | 10 m (P1) | 1 m (P1) |
|---|---|---|---|---|---|
| sep2023 | L028 | 0.5 | inside (1.33 m) | inside (1.74 m) | inside (2.70 m) |
| sep2023 | L046 | 0.01 | below (1.02 m) | below (1.04 m) | below (1.94 m) |
| sep2023 | MEMA-03 | 0.01 | below (1.15 m) | below (1.25 m) | below (1.32 m) |
| sep2023 | MEMA-05 |  | wet (>= 5 cm) (1.02 m) | wet (>= 5 cm) (1.04 m) | wet (>= 5 cm) (1.94 m) |
| aug2023b | MARL-M1 | 0.01 | below (0.10 m) | below (0.12 m) | below (0.31 m) |
| aug2023b | MARL-M2 | 0.01 | below (0.09 m) | below (0.12 m) | below (0.23 m) |
| aug2023b | MARL-M3 | 0.01 | below (0.07 m) | below (0.09 m) | below (0.46 m) |
| aug2023b | MARL-M5 |  | dry (< 5 cm) (0.00 m) | dry (< 5 cm) (0.00 m) | dry (< 5 cm) (0.00 m) |
| aug2023b | MARL-M6 |  | dry (< 5 cm) (0.00 m) | dry (< 5 cm) (0.00 m) | dry (< 5 cm) (0.00 m) |
| aug2023b | MARL-M7 |  | dry (< 5 cm) (0.02 m) | dry (< 5 cm) (0.00 m) | dry (< 5 cm) (0.00 m) |

**Reading:** the verdict is the same at 20 m, 10 m and 1 m for all 10 observations. Finer grids put more water at most of them
(e.g. Marlborough M3 0.07 → 0.46 m), but no overtopped crossing is reproduced at any grid and the Marlborough sites M5–M7 stay dry.
Resolution alone does not close the gap to the observations; the drainage and blockage steps (P2) and the P4 re-evaluation are
where the next change has to come from. Nothing tuned.
