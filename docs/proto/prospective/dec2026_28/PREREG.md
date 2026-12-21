# 28-29 Dec 2026 storm: third cold-season forward test, wet start (written 21 Dec 2026, ~03:30Z, before any HRRR cycle covers it)

From the autopilot hand-off of 20 Dec 20:45Z, checked by the thread. At writing, the ECMWF 00Z ensemble of 20 Dec gives a 34 % chance of
25 mm or more in 24 h on 28 Dec (Ashland) and 16 % of 50 mm or more; 32 % and 15 % on 29 Dec (Bolton). No HRRR cycle reaches 28 Dec.
If no HRRR cycle up to 27 Dec 18Z meets the forecast gate for 28-29 Dec, this test lapses and is recorded as "no storm".

Nothing here changes the live model, the map or any setting.

## Why

It follows the 24 Dec storm by four days, so the ground will be wetter than the model's fixed normal start (AMC II). The model already
runs low on water at gauges (DEPTH1). This is a clean, forward test of whether a wet start (AMC III) ranks roads better.

## Rules (the 24 Dec rules, docs/proto/prospective/dec2026_24/PREREG.md with its amendments, unless stated)

1. Issue cycle, ranking run, top 3 % list, CRITICAL.csv lists (a)-(d), scorer, 30 m match, report sources and crowd tiers: as for 24 Dec,
   written to this storm's own archive folder.
2. Storm period and report window: from the issue cycle to 12 h after the last hour with radar over 2 mm anywhere in District 3.
   Reports dated after the 24 Dec window closes and before this window opens count for neither storm. The 24 Dec end time is copied here
   when that storm is scored.
3. Wet-start arm: the live box forecast's issue member already runs a wet band (AMC III) beside normal (AMC II). Both are scored on the same
   located reports inside the boxes: the 3 % rate and the red-line rate, with the share of roads flagged beside each.
4. Ground at the issue cycle (descriptive): 5-day radar rain, NWM top-soil percentile, CFGI, SNODAS snow water.
5. Labels read twice, as for 24 Dec: storm end + 5 days, and when NCEI Storm Events publishes December.

## What it can decide

Nothing on its own. Fewer than 5 located reports: counts only. One storm never adopts a wet start; this storm joins the CAL1 tuning set as
a wet-start storm, and AMC III is judged only through CAL1 under docs/proto/scoring/MEASURE.md.
