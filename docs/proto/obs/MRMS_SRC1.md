# MRMS_SRC1: radar rain before Oct 2020 after Iowa State's archive went away (written 22 Dec 2026 ~07:00Z, before any staged run)

## What broke
w9 reads hourly MRMS rain from AWS (noaa-mrms-pds, from 2020-10-14) and, before that, from Iowa State's mtarchive mirror
(GaugeCorr_QPE_01H, then RadarOnly). Since about 21 Dec 2026 the mtarchive MRMS paths answer HTTP 403 and its index lists only 2026/
(probe.yml run on GitHub Actions, 22 Dec ~06:30Z). IEM announced the scale-back of its raw MRMS archive (news of 24 Sep 2025 and 9 Aug
2026; "a rolling 30 day cache" kept). So every storm before 2020-10-14 lost its rain: VOL1 step 2 failed on all 14 such storms
(28 tasks; 20 failed, 8 finished before the files went), and the held-out and dev storms before Oct 2020 cannot be rerun as they are.

## Replacement
dynamical.org keeps the NOAA MRMS hourly analysis as a public Zarr store (CC BY 4.0, no account; also on the AWS Open Data registry as
dynamical-noaa-mrms). Its `precipitation_surface` is "Derived from MultiSensor_QPE_01H_Pass2 from October 2020, GaugeCorr_QPE_01H
before", on the 0.01 deg grid, stored as the mean rate over the previous hour. These are the same products w9 used.
- `proto/mrms_stage.py` (GitHub Actions, `.github/workflows/mrms_stage.yml`) cuts each storm's hours and boxes into `<storm>.npz` on the
  `mrms-cache` branch; `run_inlets.slurm` copies it to Turing scratch; w9 reads it first for hours before 2020-10-14
  (`mrms_npz_hour`, product recorded as "dynamical GaugeCorr_QPE_01H"). AWS hours and the forecast are unchanged.

## Checks (written before the first staged run)
1. Same data: on post-2020 hours the copy matches the AWS Pass2 grib it was made from (mean absolute difference under 0.05 mm per
   cell, same time label: the +-1 h labels match worse). Pre-2020 GaugeCorr cannot be compared with IEM any more; instead:
2. Same storms: for the VOL1 step 2 storms whose arm-A run finished on IEM GaugeCorr before the files went, the rerun's rain totals
   (flood_meta) agree with the IEM run within 2 % (box mean and max).
3. No hour that the IEM runs had is missing in the copy (stage report lists missing hours; any missing hour is named).
VOL1 step 2: all 28 tasks of the 14 storms before Oct 2020 are rerun on the copy (both arms, so each A-C pair has the same rain);
the 8 that finished on IEM are kept only for check 2.
