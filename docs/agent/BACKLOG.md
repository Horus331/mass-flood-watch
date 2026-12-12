# Backlog

Items the autopilot and the thread can pick up. Claim one in CLAIMS.md before starting.

## Watch every run
- **Archive health:** read docs/proto/live/archive_health.json. Flag it in the hand-off when `yesterday_complete` is false, when
  `error` is set, or when `made` is more than 30 h old (the job did not run). Plan and checks: docs/proto/live/ARCHIVE_HEALTH.md.

## Model
- Frozen-ground backtest: find cold-season District 3 events with MassDOT closures (e.g. the Dec 2023 and Jan 2024 rain-on-snow storms)
  and score CFGI-frozen runs against the normal setting. Needs a winter replay pack on Turing.
- Culvert drainage-area ratio: compare each culvert's drainage area with the matched NHDPlus reach's TOT_BASIN_AREA (better than the
  12 Dec low-flow / side-stream checks). Unclaimed.
- RDI recompute with split v2 on Turing.
