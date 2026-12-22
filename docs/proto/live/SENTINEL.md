# Sentinel: storm state for District 3 (Phase 0.4, 11 Nov 2026)

`proto/sentinel.py`, run by `.github/workflows/sentinel.yml` every ~10 min (GitHub cron can run late). Light: about a minute, no model run.
Output: `docs/site/data/status.json`, shown at **/status/** on the site.

## States (fixed before the first run)

| state | when |
|---|---|
| **ACTIVE** | a Flash Flood Warning or Flood Warning in force touching District 3, or MRMS radar 1 h rain ≥ 25 mm anywhere in the District 3 box |
| **WATCH** | a Flood Watch, Flash Flood Watch or Flood Advisory in force touching District 3, or radar 1 h rain ≥ 10 mm, or the newest forecast's rain gate triggered (not a forced run) with its window still open |
| **QUIET** | otherwise |

Up at once; down only after 60 min without the higher state's condition. The 10 / 25 mm levels are the live-feeds alert levels
(`proto/live_feeds.py RAIN_LEVELS`, NWS heavy-rain rates ~0.4 / 1 in/h). If NWS alerts and radar are both unreachable the state is held from
the last good check, `blind` is set, and the job fails so an Issue is opened.

## Sources and refresh

| source | how the sentinel reads it | refresh at the source |
|---|---|---|
| NWS alerts | api.weather.gov, every run | real time |
| MRMS radar 1 h rain | newest RadarOnly QPE 1 h file on AWS, District 3 box maximum | ~2 min |
| HRRR | newest cycle with 18 h out on AWS | hourly (~1 h 50 min latency) |
| road-closure forecast | `forecast_status.json` (forecast.yml) | 6-hourly |
| live feeds | `live/status.json` (live_feeds.yml) | hourly |
| USGS gauges | `live/gauges.json` (live feeds) | ~15 min at USGS; read hourly here |

## What each state will start (not wired yet)

QUIET: hourly refresh. WATCH: pre-stage the ensemble. ACTIVE: full physics ensemble, refresh every 5–10 min. Wiring waits for the engine
work (Phase 3) and for ARC's answer on recurring Turing jobs.

## Failures

`tools/health_issues.py` (a step of the sentinel, every ~15 min) opens one GitHub Issue per failing live workflow ("Failing: <name>"), comments on repeat failures and
closes it on the next success.

## SENTINEL_WATCH1 (22 Dec 2026, written before the change ran live)
A Flood Watch or Flash Flood Watch now counts from the time NWS sends it, not from its onset, so the state is WATCH while a watch is out
ahead of the rain (the reason names the onset: "Flood Watch from <onset> until <end> (towns)"). Warnings and Flood Advisories still count
only once in force. Found 22 Dec 09:45Z: status.json read QUIET while outlook.json listed the 24 Dec Flood Watch.
Checks: (1) selftest: a watch with sent < now < onset gives WATCH, a warning with a future onset stays out; (2) the next live run reads
WATCH with the onset in the reason; (3) nothing the forecast or scoring reads changes (only status.json; no workflow acts on WATCH);
(4) after the watch ends (25 Dec 15Z) the state falls back through the normal hysteresis.
Result (1): selftest passes.
Result (2), first try (09:52Z run): still QUIET. The NWS query itself only asked for alerts sent in the last 15 min (alerts_live(0.25)),
so the watch sent at 04:51Z was never fetched. The query now looks back 48 h; in_force still decides what counts.
Result (2), 10:00Z (dispatched run): WATCH, "Flood Watch from 2026-12-24T06:00Z until 2026-12-25T15:00Z (...)". Check 2 passes. The
updated watch came beside its earlier version (until 25 Dec 12Z); updates of one watch (same event and onset) are now merged, newest end kept.
Check 3: only status.json changed. Check 4 waits for 25 Dec.
