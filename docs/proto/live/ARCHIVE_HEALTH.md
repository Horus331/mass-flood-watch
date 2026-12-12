# Forecast archive: catch-up, backfill and daily health check (written 12 Dec 2026, before running)

## Where it stood (12 Dec, read-only look)
- Colab "Daily saver" (Drive `flood_atlas_d3/archive/`): only ran when the notebook was opened: 13–16, 20–21 and 28–29 Oct. Last
  entry 29 Oct 18:29 UTC. NWM as `nwm/<day>_tHHz_short_range_d3.parquet` (~140 KB), ECMWF as `ecmwf/<model>_<cycle>_tp_NE.npz`.
  The Drive files are left as they are (nothing edited or deleted).
- Since 2 Nov the GitHub job `archive_daily.yml` (`proto/archive_daily.py`) replaces it and writes to the Hugging Face dataset
  `mohabeldokla/mass-flood-watch-tiles`, folders `archive/ecmwf/` and `archive/nwm/`. Its runs succeed, but (a) GitHub starts the
  09:35 / 21:35 UTC schedule hours late or skips it, so most days get one run; (b) each ECMWF run takes only the latest cycle and the
  one 12 h before, so the 06Z/18Z or 00Z/12Z pairs alternate and about half the cycles are never saved; (c) nothing reports gaps.
  Gap with no archive at all: 30 Oct – 1 Nov.

## Changes
1. ECMWF: every cycle (00/06/12/18Z, IFS and AIFS) of the last 4 days that is not yet in the dataset, not only the latest two.
2. NWM: every 00/06/12/18Z short-range cycle of the last 3 days that is missing; when AWS no longer has a cycle, the same files from
   NOAA's Google Cloud copy (`storage.googleapis.com/national-water-model`), which keeps older cycles.
3. `backfill --since YYYY-MM-DD`: the same for older days, from the AWS ECMWF open-data bucket and the Google Cloud NWM copy, as far as
   they still hold the files, within a time budget per run (resumable: the dataset is the state).
4. `health`: per day since 30 Oct, how many of the expected files are in the dataset (ECMWF 4 cycles x 2 models, NWM 4 cycles),
   the missing ones of the last 14 days, and the last time a file was added. Written to `docs/proto/live/archive_health.json` after
   every archive run; a GitHub warning when yesterday (UTC) is incomplete. A listing error is reported as an error, never as "missing".
5. A second daily schedule (03:20 UTC) so one late or skipped GitHub start does not lose a day.

## Checks (pre-registered)
- C1 file names unchanged (`<model>_<YYYYMMDDHH>_tp_NE.nc`, `<YYYYMMDD>_tHHz_short_range_crossings.csv.gz`), so the skip check
  (name already in the dataset) still works and nothing is downloaded twice: a second run right after the first adds 0 files.
- C2 every new ECMWF file: New England crop (lat 41–43.5, lon −74 to −69.5), `tp` present, at least 10 steps, values ≥ 0.
- C3 every new NWM file: 533 reaches (the crossings' reaches), 18 hourly columns, at least 95 % finite values, flows ≥ 0.
- C4 a backfilled NWM cycle read from Google Cloud equals the AWS copy for a cycle both still hold (max abs difference 0).
- C5 health: yesterday complete after the next run; any gap in the last 14 days listed by cycle.
If C2–C4 fail for a source, that source's files are not uploaded and the failure is in the health file.

## Result of the first catch-up (12 Dec 2026, run 48997356935)

- Every cycle from 30 Oct to 12 Dec is now in the dataset: 43 of 43 days complete (8 ECMWF files and 4 NWM files a day), none missing in the last 14 days, no failed checks (C2, C3).
- Added in this run: 166 ECMWF files (IFS and AIFS cycles that the old saver had skipped, back to 30 Oct), the ensemble file, and 11 NWM cycles (30 and 31 Oct, 12 Dec). All NWM came from AWS, so C4 (the Google Cloud copy) was not needed.
- The Colab saver on Google Drive is no longer needed for the archive. Nothing on Drive was changed or deleted.
- From now on the scheduled runs (09:35 and 21:35 UTC, health at 03:20 UTC) keep it current, and the autopilot reads `archive_health.json` every run.
