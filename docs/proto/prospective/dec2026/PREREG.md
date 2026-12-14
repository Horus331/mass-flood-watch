# 14-15 Dec 2026 storm: first cold-season forward test (written 12 Dec 2026, before the storm)

Plan from the autopilot hand-off of 12 Dec 15:45Z, checked and amended by the thread.

- The forecast is already frozen by the forward test: every cycle is committed to ledger.csv and, once the gate fires, to
  docs/proto/archive/<storm>/forecast/ (PROSPECTIVE.md). Nothing extra is needed; the issue cycle is the last cycle before radar shows
  more than 2 mm anywhere in District 3. Baseline = the live model as it stands at that cycle (AMC II), with its band I / III runs.
- Ground on 12 Dec: CFGI 0 (not frozen); highs in the 60s forecast; so this is a dormant-season, unfrozen test.

Checks, scored after the storm with no change to the model in between:
1. If the District 3 maximum 24 h radar total stays under 25 mm: false alarms only. Pass = 0 likely-closed segments, or only segments
   at sites in massdot_repeat_flood_d3.csv.
2. If any flood report exists (LSR, Storm Events, MassDOT events log): classify with PROSPECTIVE.md's rules (hit / right storm, wrong
   roads / missed).
3. Gauges (new, cold season): for every District 3 USGS gauge with a rise of at least 0.3 m, record observed rise and the modelled rise of
   the issue run and of the band I and III runs. Report which band was closest. One storm changes no setting; it is the first data point
   for coldseason/PREREG.md.
4. During the storm: live map checked for warnings where radar shows no rain, and the reverse.
5. If 2 finds a miss: one Turing replay of the issue cycle with radar rain, to separate rain error from model error.

## Amendment 1 (13 Dec 2026, ~18:50Z, before any rain in District 3; radar 0.0 mm)

Added from the autopilot hand-offs of 13 Dec 16:44Z, 17:44Z and 18:45Z, checked by the thread. Descriptive only; it changes no setting and
no pass/fail rule above.

6. Ranking, scored apart from the yes/no alert (checks 1 and 2).
   - Run: the issue cycle's whole-District 3 shadow run (member m0) if one finishes before radar first shows more than 2 mm anywhere in
     District 3; otherwise the newest finished District run before that moment. Today that is `fcd3_forecast_d3_2026121306` (13 Dec 06Z,
     finished 10:40Z), because the Turing queue has been stopped since 13:00Z. Its output already sits unchanged on Turing; the ranking is
     a fixed function of it, so only this definition has to be committed before the rain.
   - Score per segment: peak depth from the rain-onset frame on, minus the depth at that frame (the deployed closure depth,
     CHANGELOG 2026-11-05, with the no-onset rule of CHANGE_2026-12-13), so start-up water does not rank.
   - List: the top 3 % of the District's road segments by that score, written to
     `docs/proto/archive/20261214_arc20261214/forecast/top3pct.csv` with the run id and the commit used.
   - Score: for every flood report with a place found under check 2, whether it lies within 30 m of a listed segment. Report the hit rate
     beside the matched-random rate for the same 3 % share and 30 m rule, computed as for the held-out 23 storms
     (`docs/proto/obs/round2/score_round2_table.md`, chance 0.066 at 3 %). With fewer than 5 located reports, report counts only and
     claim no skill. One storm changes no setting.

## Amendment 2 (14 Dec 2026, ~01:00Z, before any rain in District 3; radar max 0.3 mm/h)

From the autopilot hand-offs of 13 Dec 19:44Z, 20:44Z and 14 Dec 00:45Z, checked by the thread. Descriptive lines only, reported beside
checks 1 to 6; no pass/fail rule changes and no setting changes.

7. Rain by cycle: for every HRRR cycle from 13 Dec 06Z to the issue cycle, the District 3 mean total, max 6 h, max 24 h and whether the
   gate fired (from the ledger and the storm archive). The 18Z cycle was much wetter than 12Z (per the routine: max 24 h about 45 mm
   against 29 mm), so if check 6 scores a District run older than the issue cycle, report the rain gap between that run, the issue cycle
   and radar beside its result, so a ranking miss can be split into old rain and model.
8. Ensemble members: for each forecast box, each member's maximum closure probability and maximum 6 h rain, so a miss under the
   k >= 2 of 8 rule can be traced to older, drier members versus the model.
9. Ground at the issue cycle: P5, the NWM top-soil percentile and CFGI; and how many located reports fall on segments flagged only in
   the wetter-ground run, against the likely and possible classes.
