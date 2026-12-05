# Depth observations vs the deployed 20 m District runs (P3 readout 1, 4 Dec 2026; reporting only)

Runs: `dm_<storm>_d1q` (deployed settings: 20 m, CN × 0.88 AMC II, 2 mm/h, `LF_PARITY=1`, `LF_NOTCH_FIX=1`, `LF_CHAN_ENFORCE=1`, MRMS).
Observations and bounds: `DEPTH_OBS.md` (rules fixed before this readout). Script: `proto/depth_obs.py compare` (model at the road point
nearest each located observation within 30 m; depth = deployed closure depth grid; for overtopping rows the level over the crest =
model ground + peak depth − highest unedited 10 m lidar cell). Outputs: `docs/proto/turing/finegrid/depthobs_dm_<storm>_d1q.json`.
**Sept 2023 is the calibration storm. Nothing was changed or tuned from this readout.** Gauge rows (G) are not in this readout.

## Result

| Storm | Rows with a depth bound | Inside | Below | Above | States (S): wet / dry | Not matched |
|---|---|---|---|---|---|---|
| sep2023 (calibration) | 19 | 2 (L028 Central St, C122 Industrial Rd) | 17 | 0 | 1 / 2 | 1 (MEMA-04, no road within 30 m) |
| aug2021 | 2 | 0 | 2 | 0 | 1 / 1 | 0 |
| aug2023b (18 Aug) | 3 | 0 | 3 | 0 | 2 / 3 | 0 |
| **all** | **24** | **2** | **22** | **0** | **4 / 6** | **1** |

- **Stated depths:** Route 2 at Exit 99 "3 ft" (L009) vs model 0.12 m; Route 2 below Route 12 "4–6 ft" (C011) vs 0.46 m; Industrial Rd
  "6–8 in" 0.02 m (C121) and 0.18 m (C122, inside).
- **Reference objects:** Route 2 Fitchburg "headlight deep" (L005) 0.00 m; "half way up doors" (C070) 0.01 m; Worcester Route 20 cars
  submerged (W001/W002) 0.39 m (bound ≥ 0.50); Central St submerged vehicles (L028) 1.33 m (inside).
- **Overtopped crossings (14 located):** the modelled water stays below the road crest at every one (0.04–5.8 m below), including the
  Marlborough Mowry Brook culverts (1.5–3.9 m below), Exchange St (L046, 2.3 m below) and Sterling Upper North Row Rd (1.9 m below).
  The cell depth there is often large (0.3–1.0 m) because the notch holds stream water; the road itself is not overtopped.

Update 5 Dec 01:57Z: three MEMA rows located from fixed sources (`DEPTH_OBS.md`) and sep2023 read again: MEMA-01 Route 2 at Exit 99 "several
feet" vs 0.12 m (below); MEMA-03 Kingman Dr bridge overtopped vs 1.05 m under the crest (below); MEMA-05 Exchange St (state) wet.

## Reading
The deployed 20 m model is **low against every bounded observation but two (22 of 24), and never high**, on the calibration storm as well as the two
development storms. The direction is the same as the held-out misses (`docs/proto/district/MISSES.md`: too little water reaches the roads)
and the Marlborough blocked-culvert check (too little water reaches Mowry Brook). This is the baseline the P1 fine-grid runs and the P4
design are read against with the same script (reporting only). Caveats: positions of crowd and media reports are approximate (30 m
match); the crest is the highest 10 m lidar cell in the 20 m cell, which can sit above the travelled lane where the cell takes in an
embankment, so the overtopping rows may be read slightly low.
