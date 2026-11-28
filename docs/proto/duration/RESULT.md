# Minimum time over 30 cm (1 h): result (scored once, 28 Nov 2026)

Pre-registration `PREREG.md` (c43fa9da3). Code `proto/duration_eval.py`, numbers `result.json`. Stage 1 (published radar box runs).

## Verdict: **pass** (3 of 3)

| Condition | Bar | Result | |
|---|---|---|---|
| Site retention (7 held-out storms, 29 sites) | ≥ 0.90 | 1.00 (5 of 5 hit sites kept) | pass |
| Flag reduction (7 held-out + 2 quiet storms) | ≥ 0.20 | 0.37 (938 → 592 closed segments) | pass |
| Lift, D1 vs current | D1 ≥ current | 12.7 vs 8.5 | pass |

## Per storm (closed segments, current → D1; hit sites current → D1)

| Storm | Role | Closed | Sites hit |
|---|---|---|---|
| jul2021 | held out | 74 → 47 | 1 → 1 of 5 |
| sep2021 | held out | 309 → 288 | 2 → 2 of 5 |
| sep2022 | held out | 45 → 22 | 0 → 0 of 4 |
| jul2023 | held out | 43 → 13 | 0 → 0 of 5 |
| aug2023 | held out | 236 → 88 | 1 → 1 of 4 |
| aug2023b | held out | 40 → 21 | 0 → 0 of 2 |
| aug2026 | held out | 98 → 85 | 1 → 1 of 4 |
| 5–7 Nov 2026 (arc20261105) | quiet, no reports | 43 → 22 | — |
| 22–23 Nov 2026 (arc20261122) | quiet, no reports | 50 → 6 | — |
| 26–27 Nov 2026 (arc20261126) | reported only (motivated the test) | 78 → 21 | — |
| sep2023 | development | 114 → 105 | 47 → 47 |
| aug2021 | development | 338 → 315 | 5 → 5 |

## Reading
- Closures that only touch 30 cm between two half-hourly frames are almost never where reports are: removing them keeps every
  confirmed site on every storm (held-out and development) and removes about a third of the flags, two thirds on quiet storms.
- Caution: the held-out storms give only 5 hit sites, so "no site lost" rests on a small number; the development storms (52 hit sites,
  none lost) point the same way. The ranking of roads (top 3 %) is unchanged: D1 only affects the fixed "closed" rule and the forecast flags.
- **Next (stage 2, as pre-registered):** the same check on live-settings runs (the District 3 radar runs `dm_<storm>_ref` of 27 Nov) before
  any live change; then Mo decides. Nothing in the live model has changed.
