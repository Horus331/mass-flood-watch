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
