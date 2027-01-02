# NOPLACE1: do some Worcester street-flood calls carry a default point instead of a place? (2 Jan 2027 02:05Z, report only)

Lead (autopilot, 02:00Z hand-off): three Worcester "Flooding Condition on Street" calls on 1 Jan 2027, a dry day, share one point,
42.26729, -71.82521.

Rule, written before any count and before any storm's score is looked at:
- A point (lat and lng to 5 decimals) is a "no place" point when at least 5 calls in the archive share it exactly and they fall on at
  least 3 different days. Calls at a "no place" point are marked no_place and never enter a road key. Nothing is deleted.
- The count is read from the SeeClickFix flood archive (docs/proto/obs/round3/scf_flood_d3.csv, which already leaves out the windows of
  the locked storms) and from the live log (docs/proto/obs/flood_sources/). No storm score is opened.
- Dry days are counted only where a rain record in the repo covers the day; otherwise the day is listed as not known.

## Result (02:15Z)

- The 1 Jan point (42.26729, -71.82521) is not in the archive: scf_flood_d3.csv ends 23 Oct 2026, and the live log on main
  (docs/proto/obs/flood_sources/) has no Worcester rows yet. The three 1 Jan calls sit with the SeeClickFix logger of the data collection
  work, so the count there is theirs to run (pointer in BACKLOG).
- In the archive (3,549 flood calls, 2018 to 23 Oct 2026), 8 points meet the rule. Seven of them carry one real house address each
  (for example 413 Theresa Street, Fitchburg, 10 calls on 10 days; 27 Balis Ave, Worcester, 7 and 5 calls on two points 1 m apart).
  These look like repeat problem spots, not a default point. The eighth is 455 Main St, Worcester, which is City Hall: 6 calls, all
  "Catch Basin Not Taking Water - old", 9 May to 6 Jun 2023. That one does look like a default point.
- So the rule as written does not tell a default point from a repeat spot: it would mark 7 real places as "no place". It is NOT applied;
  nothing is marked and nothing deleted. Dry days were not counted (no rain record was joined).
- A better rule needs its own write-first: a point is "no place" only when its address is not a street address or is the city's own
  building (for Worcester, 455 Main St), checked before any count. Left for the data collection work, which holds the live calls.
