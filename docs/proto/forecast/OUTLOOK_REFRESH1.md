# OUTLOOK_REFRESH1: refresh the 7-day outlook when the flood model is skipped

Written 21 Dec 2026 ~23:55Z, before any test run.

## Problem
The `due` job in `.github/workflows/forecast.yml` skipped every job (gate, outlook, rain) once the HRRR cycle was published. On 21 Dec the
18Z cycle published at 19:58Z (a late backup slot), so the 22:10Z and 23:50Z slots did nothing: `outlook.json` stayed issued 19:55Z on the
NBM 13Z run, the 19Z long-range NBM was never read, and the NWS alerts on the outlook would not refresh until the 02:40Z run. During a
Flood Watch week (NWS Boston, 24 Dec 06Z to 25 Dec 12Z, southern District 3) that is an ~8 h old picture of Thursday's storm.

## Change
- `due` gets a second output, `outlook`. On a scheduled slot where the model is skipped it is true when the outlook is 3 h old or more
  (this also refreshes its NWS alerts), or when a newer long-range NBM cycle (01/07/13/19Z, f168 index posted on AWS) exists than the
  outlook's `health.rain_run`.
- The `outlook` fetch job runs on `run` or `outlook`. A new `outlook_only` job rebuilds `outlook.json` against the published cycle's
  status (read only) and commits that one file. No gate, flood model, Turing request or status file is touched.
- The rain atlas is not part of this: `live_feeds.yml` already refreshes `forecast_rain/` between cycles.
- `proto/outlook.py` is unchanged. A manual run with `outlook_only` true and a test prefix writes only `<prefix>_outlook.json`.

## Checks (written before running)
1. On a slot whose HRRR cycle is already published, the commit touches only `outlook.json` (the job fails if anything else is staged),
   never `forecast_status.json`, `forecast_latest*` or `forecast_rain/`.
2. `health.rain_run` moves to each new long-range NBM cycle within one slot of it posting.
3. No extra gate, flood-model or Turing job is submitted by an outlook-only slot.
4. Over 48 h the outlook's age on the site never passes 7 h (STALE_H).

First test: workflow_dispatch with `outlook_only` true and prefix `test_outlook1` (writes `test_outlook1_outlook.json`).

## Result
21 Dec 23:5xZ, first two runs (code 2ad2e1dda):
- Manual test (prefix test_outlook1): the commit holds only `test_outlook1_outlook.json`; gate, rain, flood and publish skipped.
- Scheduled 23:50Z slot (cycle 18Z already published): `due` said run false, outlook true (NBM 19Z posted, outlook on 13Z). The commit
  (2bebf4587) holds only `outlook.json`; gate, flood, Turing request and publish skipped. `health.rain_run` moved 13Z to 19Z, issued 23:52Z.
- Checks 1 to 3 pass on this slot. Check 4 (age never past 7 h) is watched to 24 Dec 00Z.

## Amendment 1 (22 Dec 2026, committed 06:50Z)
The 05:50Z skipped slot ran a little under 3 h after the 02:52Z outlook, so it did not refresh and the outlook stayed on NBM 01Z until
the 08:40Z run (about 6 h; check 4 still held). The age cut-off is now 2 h 45 min. Check: on the next skipped slot more than
2 h 45 min after the outlook was issued, only outlook.json is rebuilt.
