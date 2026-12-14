# Sized culverts (NAACC survey sizes, `LF_BREACH_SIZED=1`): result, 14 Dec 2026

**Verdict: NOT ADOPTED.** Stays opt-in. Pre-registration: `PREREG_SIZED.md` (§4 and Amendment A1). Both arms at pin c062fd6; all 23
held-out storms scored. The one box that stalled in the first submission (sep2018w Shrewsbury, 8 h limit) was rerun unchanged
(`cv1c_task`, 14 Dec) and finished normally. Every sized run's log shows crossings sized to the NAACC culvert (158-295 per box).

| 3 % measure, held-out 23 storms (98 sites) | base | sized culverts |
|---|---|---|
| prediction rate at 3 % road budget | **23.5 %** (23) | **22.4 %** (22) |
| red-line rate (rule) | 6.1 % (6) | 7.1 % (7) |
| share of roads flagged at the rule | 0.0019 | 0.0031 |
| lift at the rule | 10.1 | 7.3 |
| FSS 300 m at 3 % | 0.024 | 0.022 |

Decision rule §4: conditions 1, 2, 3 and 5 fail (gain -0.010, lower bound -0.053, FSS -0.0016, rule lift 7.3 vs 10.1).
Amendment A1 ("small gain, no loss"): S1 fails (one site fewer, not one more), S2 fails (jul2023b loses its one hit at 3 %), S3 fails
(rule-flagged roads +62 %, 244 -> 396).

What happened: sizing 942 surveyed crossings to their real barrels holds water back behind road fills. That adds one red-line hit, but
it flags 62 % more road segments, so each flag is worth less, and the 3 % ranking loses one site. The calibration storm (sep2023,
report only) loses 4 of its 31 hits at 3 %, as §5 expected, and the Leominster gauge rise error grows from 0.10 m to 0.15 m.

What this means for the model: real culvert sizes alone make the model pond too much at crossings. The pre-registered limits (§7) name
the likely reasons: one-headwater capacity under-states flow above the crown, and the CN scale was fitted to one storm with the
full-opening notches. Calibration across many storms (the next planned step) is the place to revisit sizes, not another one-factor test now.

Full tables: `scored/eval.md` (made by `python proto/culvert_join.py && python proto/inlets_eval.py --dir docs/proto/culverts/scored`).
