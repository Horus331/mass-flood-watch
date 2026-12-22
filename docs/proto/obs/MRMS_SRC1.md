# MRMS_SRC1: radar rain before Oct 2020 after Iowa State's archive went away (written 22 Dec 2026 ~06:20Z, committed 06:22Z, before any staged run)

## What broke
w9 reads hourly MRMS rain from AWS (noaa-mrms-pds, from 2020-10-14) and, before that, from Iowa State's mtarchive mirror
(GaugeCorr_QPE_01H, then RadarOnly). Since about 21 Dec 2026 the mtarchive MRMS paths answer HTTP 403 and its index lists only 2026/
(probe.yml run on GitHub Actions, 22 Dec ~06:30Z). IEM announced the scale-back of its raw MRMS archive (news of 24 Sep 2025 and 9 Aug
2026; "a rolling 30 day cache" kept). So every storm before 2020-10-14 lost its rain: VOL1 step 2 failed on all 14 such storms
(28 tasks: indices 0-19 failed in vol1s2_runs; 94-101 are in the second array and will fail the same way), and the held-out and dev storms before Oct 2020 cannot be rerun as they are.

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
2. Same storms: each rerun's arm-A rain (flood_meta `inputs.phase.precip_total_mm_cellsum`, `rain_total_max_mm`, `rain_total_mean_mm`)
   agrees within 2 % with the earlier open-storm run of the same storm, window and box that read IEM GaugeCorr (base_v1 or a3_v1,
   whichever the VOL1 step 2 task was built from).
3. No hour that the IEM runs had is missing in the copy (stage report lists missing hours; any missing hour is named).
VOL1 step 2: all 28 tasks of the 14 storms before Oct 2020 are rerun on the copy (both arms, so each A-C pair has the same rain);
none of them had finished on IEM.

## Results so far (22 Dec 2026 06:31Z)
- Check 1 passes (`mrms_src1/verify_aws.json`): on 2023-09-11 22Z and 23Z and 2021-07-09 12Z (8,800 cells each over District 3) the
  copy matches the AWS Pass2 grib with a mean absolute difference of 0.003-0.011 mm (max 0.22 mm on 102 mm cells); the -1 h and +1 h
  labels differ by 1.9-6.4 mm on average, so the time label is the same as AWS's (hour ending at the label).
- Check 3 passes (`mrms_src1/stage_vol1s2_v1.json`): all hours of the 14 VOL1 step 2 storms before Oct 2020 are in the copy, none missing.
- Check 2 passes (22 Dec, VOL1_STEP2.json): for all 14 storms, arm A's rain cell sum agrees with the earlier IEM run within 0.04 % (max 0.037 %).
- Other plans with storms before Oct 2020 (held-out restatement, CAL1, dev storms) are staged the same way before they run.
