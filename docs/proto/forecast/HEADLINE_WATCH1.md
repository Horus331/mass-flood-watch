# HEADLINE_WATCH1: the forecast headline names an NWS Flood Watch that runs past its window (22 Dec 2026 19:50Z; display only)

Problem: forecast_status.json said "No road closures expected in District 3 in the next 48 h" (22 Dec 12Z cycle, window to 24 Dec 12Z)
while an NWS Flood Watch for District 3 towns runs 24 Dec 06Z to 25 Dec 15Z and most of the storm's rain falls after the window ends.
True for the window, but read alone it says the opposite of the Watch.

Change (proto/forecast.py watch_clause, called by status): only when the headline says no closures and no segment is likely or possible,
and the sentinel (docs/site/data/status.json) lists a Flood Watch / Flash Flood Watch / Flood Warning / Flash Flood Warning whose end is
after the window start, one clause is added, local time:
- the alert runs past the window end: "; an NWS Flood Watch runs Thu 1 AM to Fri 10 AM, past the end of this forecast (Thu 7 AM)"
- it starts after the window: "; an NWS Flood Watch starts Thu 1 AM, after the end of this forecast (Wed 7 AM)"
- it lies inside the window: "; an NWS Flood Watch is in force Thu 1 AM to Fri 10 AM"
The status also gets nws_beyond_window with the same words. State, gate, counts, runs, the shadow run and every score are unchanged; the
sentinel's own Watch rule (SENTINEL_WATCH1) is the source, so nothing new is fetched.

Checks: (a) selftest (six cases) passes; (b) on today's 12Z status the clause reads "; an NWS Flood Watch runs Thu 1 AM to Fri 10 AM,
past the end of this forecast (Thu 7 AM)" (checked against the live files); (c) on the next live cycle (22 Dec 18Z), the headline carries
the clause if the cycle still shows no closures, and nothing else in forecast_status.json changes beside it. Not part of the 24 Dec
PREREG; no scoring rule uses the headline.

Check (c), 22 Dec 18Z: not tested. The keeper's 18Z run started 19:47Z, before this change (19:50Z), and a workflow run uses the code of
its start, so its headline (built 21:09Z) has no clause. Moved to the 23 Dec 00Z cycle; expected words there: "; an NWS Flood Watch runs
Thu 1 AM to Fri 10 AM, past the end of this forecast (Thu 7 PM)". If 00Z lacks it, it counts as a fail, fixed before the 24 Dec 06Z run.

Check (c), passed on the second 22 Dec 18Z build (scheduled run, built 22:47Z, after the change): "No road closures expected in District 3
in the next 48 h; the map shows where the rain collects; an NWS Flood Watch runs Thu 1 AM to Fri 10 AM, past the end of this forecast
(Thu 1 PM)". Window end 24 Dec 18Z = Thu 1 PM local, as expected; no other field changed. The 23 Dec 00Z build is read as a second look.
