# District 3 flood-event database

Built by `proto/events_db.py` (fetch modes run on GitHub Actions, because the sandbox can't reach the data hosts) and `proto/events_build.py` (`python3 proto/events_db.py build`). Built 2026-12-13.

## Files
- `storms.csv` / `storms.json`: one row per storm (flood signals in District 3 grouped with an 18 h gap and matched to rain). Columns include tier, season, best 20 km box (EPSG:26986), sites in box, max station rain, radar era (`rain_grid`), role, `final_test`.
- `sites.csv`: one row per flooded road (or town-only report) per storm, with source(s), coordinate quality (`segment`, `approx`, `town`), URL and quote where there is one.
- `reports.csv.gz`: every raw report kept after the District 3 filter.
- `rain_events.csv`: 1,185 rain events 1990–2026 with ≥1.0 in at some District 3 county station (NOAA ACIS, ≥3 wet stations).
- `FROZEN_FINAL.json`: the frozen final-test storms (see below).
- `research/`: dated reports found by hand in news, town and state documents (230 rows, URL + quote each).
- `known_sites/townplans_recurring.csv`: 296 roads that town hazard plans call repeat flood spots (no dates; for checking, not scoring).

## Sources used
NWS Local Storm Reports 2004–now (IEM), NOAA Storm Events 1993–now (town names read from the event text for zone-level rows), MassDOT crashes on a water-covered road 2007–now, SeeClickFix 311 2008–now (catch-basin-only issues dropped), news and town records (research/), the project's own curated labels, ACIS daily station rain 1990–now, FEMA disaster declarations. FEMA NFIP claims: every OpenFEMA claims endpoint tried returned 404 on 2026-12-13, so none are in.

## Tiers
- **A**: ≥3 roads placed from NWS, NOAA, news or curated reports inside one 20 km box.
- **B+**: ≥3 placed roads in one box once 311 issues and water-surface crashes count.
- **B**: some placed roads, or ≥3 town-only reports, or ≥3 crashes. Use for checking hit rates only.
- **C**: county-zone or indirect reports only.

Locked storms (PROTOCOL.md §2) are dropped with a ±24 h margin and never appear here.

## Frozen final test
Rule: new tier A and B+ storms where `int(sha256('mfw-events-final-2026-12-13' + id)[:8], 16) % 3 == 0`. 38 storms. Never tune, calibrate or pick settings on them; score them once at the end. `sha256_of_list` in FROZEN_FINAL.json guards the list.

## Counts (2026-12-13 build)
421 storms: A 70, B+ 105, B 184, C 62. A+B+ = 175 (44 already in the test pool, 131 new: 93 open for testing, 38 frozen). Of A+B+: 66 cold-season, 109 warm; 32 before 2014 (radar: Stage IV), 1 before 2004.
