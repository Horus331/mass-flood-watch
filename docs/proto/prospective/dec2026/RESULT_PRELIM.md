# 14-15 Dec 2026 forward test: preliminary result (17 Dec 2026, ~08:30Z)

Scored against `PREREG.md` (12 Dec, amendments 1-3) with no change to the model since. Numbers: `score_prelim.json`, radar:
`radar_hourly.json` (MRMS RadarOnly 1 h QPE, hour ending, District 3 towns), scripts `proto/prospective_dec2026_radar.py` and
`proto/prospective_dec2026_score.py`. This is preliminary: LSR and Storm Events reports are not in yet (see Pending).

## Result in one line

The issue cycle (14 Dec 12Z) forecast **0 likely closures and 1 possible** (Pine Grove Avenue, Bellingham). Rain was big enough for the
test to count (24 h radar maximum 39.5 mm, over the 25 mm bar), and so far **no flood report from the scored sources** (NWS LSR,
Storm Events, MassDOT events log) exists, so there is nothing to hit or miss yet. With fewer than 5 located reports the PREREG allows
counts only, no skill claim.

## Checks

| check | reading |
| --- | --- |
| Issue cycle | 14 Dec 12Z: radar first over 2 mm anywhere in District 3 in the hour ending 16Z (Northbridge 5.5 mm). Second reading (first hour with District-mean rate >= 1 mm/h, ending 17Z) gives the same cycle. |
| 1. Dry-storm false alarms | Does not apply: largest 24 h radar total over 14 Dec 12Z - 16 Dec 06Z is 39.5 mm (24 h ending 15 Dec 20Z), above 25 mm. Storm total 14 Dec 12Z - 17 Dec 00Z: District max 67.8 mm (Bellingham), mean 43.4 mm. |
| 2. Reports (LSR, Storm Events, MassDOT) | Collected 18 Dec 11:03Z by `archive_followup.yml` (`docs/proto/archive/20261214_arc20261214/storm.json` labels; window 14 Dec 18Z - 17 Dec 06Z): LSR 0 flood reports in District 3 (2,265 Massachusetts rows read), MassDOT events log 0, Storm Events not yet published for December (NCEI file runs to November; rechecked when it appears). Located reports from check 2 sources: 0, so checks 2, 6 and 13 give counts only and claim nothing. SeeClickFix kept 4 (descriptive only). |
| 3. Gauges (rise >= 0.3 m, from the 14 Dec 22Z stage) | Observed side only, and not final: many rivers were still rising at 17 Dec 06-07Z after the 16 Dec rain. Largest so far: North Nashua near Leominster +0.92 m, Millers at Athol +0.62 m, Blackstone at Woonsocket +0.60 m, Quinapoxet near Holden +0.57 m, Blackstone at Uxbridge (Rt 122) +0.55 m. East Pepperell tagged regulated. Modelled rises of the issue run and bands I / III: pending. No gauge reached action stage. |
| 6. Ranking (top 3 %) | List written 18 Dec (`docs/proto/archive/20261214_arc20261214/forecast/top3pct.csv`, run `fcd3_forecast_d3_2026121306`, commit daaa1c42, readout `docs/proto/turing/top3pct2_2026121306/top3pct.json`). Budget 3 % of 45,099 District road segments = 1,353; only 316 segments had a positive score (rise after the onset frame), so the list holds 316 (0.70 % of roads). Located reports from check 2 sources: 0 so far, so no rate yet. The 5 SeeClickFix reports (descriptive only) lie 926 m to 2,946 m from the nearest listed segment: none within 30 m. |
| 10. Windows | Issue cycle valid 14 Dec 12Z - 16 Dec 12Z. |
| 11. Storm period | Last hour over 2 mm ended 16 Dec 22Z; the fixed cap (16 Dec 12Z) bites first, so reports after 16 Dec 12Z are listed apart, unscored. |
| 12. East Park Terrace (24147) | No report of any source within 150 m. Flagged likely at 14 Dec 00Z, 06Z and 18Z (not in the issue cycle): a false alarm again, descriptive. |
| 13. CRITICAL.csv | No report of any source within 30 m of any (a) model or (b) MassDOT repeat site. (c) top 3 % list: no report of any source within 30 m (nearest 926 m). |

## SeeClickFix (not a check 2 source; descriptive only)

| time (UTC) | town | category | in window | nearest flagged segment (any cycle) |
| --- | --- | --- | --- | --- |
| 15 Dec 17:41 | Oxford | Drainage & Stormwater | yes | 12.0 km |
| 16 Dec 02:33 | Worcester | Catch Basin - Blocked | yes | 2.6 km |
| 16 Dec 14:33 | Worcester | Flooding Condition on Street | after cap | 0.55 km (Dewey St, 15 Dec 00Z possible) |
| 16 Dec 18:37 | Fitchburg | Storm Drains | after cap | 19.8 km |
| 16 Dec 19:23 | Fitchburg | Stormwater NBS Maintenance | after cap | 20.8 km |

None of these lies within 30 m of a flagged or critical location. The one flooding-on-street item came after the cap.

## Forecasts per cycle (box forecast, k-of-8)

13 Dec 06Z 0/0; 18Z 0/0; 14 Dec 00Z 1 likely (East Park Terrace) / 1; 06Z 1/2; **12Z 0/1 (issue)**; 18Z 3 (Ash St Clinton x2,
East Park Terrace) / 2; 15 Dec 00Z 0/13 (12 in Worcester); 16 Dec 00Z 0/0; 06Z 5 (Route 9, Salem End Rd, Little Tree Ln, Knight Rd,
all Framingham) / 1. Several District-run flags are start-up water (BACKLOG: LF_SPINUP_H missing from forecast_d3.slurm).

## Pending (final result)

1. LSR / Storm Events labels from `archive_followup.yml` (evidence window now ends 16 Dec 22Z, so due after ~17 Dec 22Z).
2. Check 6 / 13(c): list written 18 Dec; scoring waits for located LSR / Storm Events reports (check 2).
3. Check 3 modelled rises (issue run, bands I / III); observed rises re-read once rivers fall.
4. Check 8 per-member maxima from kofn_meta.json.

## Lessons for the next PREREG

- Tie the report window to the radar rule (12 h after the last hour over 2 mm), not to a fixed clock cap. Here the main 16 Dec burst
  (16-22Z) fell after the 16 Dec 12Z cap, and so did the only "flooding on street" report.
- `storm_archive.py` (MERGE_H = 12) folded the 16 Dec rain into this storm, while the radar replay window stays 14 Dec 18Z + 48 h; a
  second burst needs its own archive entry or a window that follows the evidence end.
