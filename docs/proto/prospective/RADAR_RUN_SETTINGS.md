# After-storm radar run: frozen baseline settings vs the live forecast's settings (1 Dec 2026)

Reporting only; nothing published to the archive, nothing in the live model or the forward-test scoring changed.

The storm follow-up (`archive_followup.yml`) reruns the flood model on the observed radar rain with the frozen `docs/proto/parity/BASELINE.md`
settings (default `model: baseline`). The live forecast has used the v2 settings since 5 Nov (terrain fix T2 and depth counted from rain
onset, `PROTO_RES_CONSISTENT=1 PROTO_RC_START_H=rain`). In the baseline setting the peak depth includes water already standing in channels
at the start of the run: on 30 Nov box b7 (Shrewsbury/Worcester) one segment reads closed from 0.5 h, five hours before any rain, and 16
segments reach P >= 0.5 under at most 16 mm of rain.

Same storms, same boxes, same radar rain, model v2 (runs 46709602588 and 46709678758, `publish: false`):

| storm | segments P >= 0.5, baseline (archived) | same, v2 | reports matched |
|---|---|---|---|
| arc20261130 | 25 (b7 16, b2 5, four boxes 1) | **3** (b7 2, b5 1) | 0 |
| arc20261126 | 110 | **21** (b3 13, b8 8) | 0 |

So most of the "radar run closes roads nobody reported" seen on these two storms (28 Nov and 1 Dec log entries) was start-up water, not
rain. The forecast-vs-reports result (the forward test itself) is unaffected: it never used the radar run.
**Proposed (needs Mo's yes):** run the after-storm radar job with `model: v2`, matching the live forecast, and keep the baseline run only as a
second line for continuity. Until then, read archived radar-run counts with this caveat.
