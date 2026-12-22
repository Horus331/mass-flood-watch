# River inflow at the box edge: result (scored once, 13 Dec 2026 ~06:30 UTC)

Pre-registration: `PREREG.md` (with its execution note and addenda, all written before any held-out inflow run).
Commands: `python proto/inflow_join.py`, then `python proto/inlets_eval.py --dir docs/proto/inflow/scored` (decides) and
`python proto/inflow_gauges.py --dir docs/proto/inflow/scored` (reported). Base runs: inflow_v1 (pin c062fd6); inflow runs: inflow_v2
(pin 1570455, inputs in `prep/`, made on GitHub Actions).

**Verdict: not adopted.** Nothing changes live.

**22 Dec 2026: to rerun with EDGE1.** The edge-entry search counted some river exits as entries; in 7 storms water was put at an exit
(docs/proto/inflow/PREREG_EDGE1.md, EDGE1_AUDIT.json). This verdict stands only until the test is rerun with the fixed function.

| PROTOCOL v2 §5a condition (held-out 23, k = 1) | value | pass |
|---|---|---|
| 1. pooled site recall gain at 3 % >= +0.04 | 0.000 (98 sites; 0.235 both arms) | no |
| 2. one-sided 5 % lower bound > 0 | 0.000 | no |
| 3. FSS 300 m at 3 % does not drop | -0.0001 | no |
| 4. no storm with >= 3 sites loses > 1 site | worst 0 | yes |
| 5. rule lift >= 0.8 x base | 10.02 vs 10.08 | yes |

- **Roads:** every held-out storm catches the same report sites with and without the inflows, at 3 % and at the rule. Rule-flagged
  segments 244 -> 246. The calibration storm (sep2023) is also unchanged (31 / 79 box sites at 3 %, 27 Leominster sites at the rule).
- **Rivers (reported, does not decide):** median modelled / observed gauge rise is unchanged overall (0.314, 36 held-out gauge-storms)
  and for gauges under 300 km2. For the 4 gauges over 300 km2 it moves 0.83 -> 1.38 (median |ln| 0.33 -> 0.31). So the inflows do
  reach the big rivers; the low rise at small and mid-size gauges is not caused by the closed box.
- **Coverage:** 73 inflow sources over 24 of 25 storms (sep2018: no river enters its box that passes the filters), about 4,850 km2 of
  upstream land fed in all. Every donor was chosen on real gauge answers (no `failed_ahead` in any prep file).

## What it means
- The roads the reports name flood from local rain and small streams inside the box, not from rivers coming in from outside, as the
  `district/MISSES.md` reading expected. A forecast version with NWM inflow (stage B) is not built.
- Under-predicted river rise at gauges under 300 km2 has another cause (rain volume, soil, or channel shape), not the missing upstream water.

## Limitations
- 46 of the 73 sources take their flow from a gauge much bigger than the stream (area ratio under 0.05), and 61 come from a gauge
  downstream. That follows the pre-registered donor rule; it makes those small hydrographs rough, but their peaks are small (most
  under 5 m3/s), and the big sources (9 over 20 m3/s) come from same-river gauges.
- `inflow_gauges.py` reads its coverage table from the old in-run report, so it prints 0 sources for prep runs; the coverage above is
  counted from `prep/*.json`. The run logs (`scored/*_inflow/w9_tail.txt`) show the sources loaded ("inflow (prep)" lines).

## Full readouts

```
**Verdict: NOT ADOPTED** (held-out storms scored: 23 / 23)

| PROTOCOL v2 §5a condition | value | pass |
|---|---|---|
| 1. pooled site recall gain at 3 % >= +0.04 | 0.000 (98 sites) | False |
| 2. one-sided 5 % lower bound > 0 (k = 1) | 0.000 | False |
| 3. FSS 300 m at 3 % does not drop | -0.0001 | False |
| 4. no storm with >= 3 sites loses > 1 site at 3 % | worst 0.0 | True |
| 5. rule lift >= 0.8 x base | 10.02 vs 10.08 | True |

| held-out pooled (box) | base | LF_INLETS |
|---|---|---|
| site recall at 3 % | 0.235 | 0.235 |
| lift at 3 % | 3.680 | 3.680 |
| site recall at rule | 0.061 | 0.061 |
| lift at rule | 10.082 | 10.017 |
| FSS 300 m at 3 % | 0.024 | 0.024 |
| mean flagged share at rule | 0.0019 | 0.0019 |

Failure-mode check (DRAINS.md; reported, not a decision): rule-flagged segments 244 -> 246 (drop -0.008), rule-hit sites 6.0 -> 6.0 (drop 0.000); ratio –; sites removed in proportion: **False**

| storm | sites | base 3 % hits | inlets 3 % hits | base rule hits / share | inlets rule hits / share | inlet sink m3/s (inlets, cells) |
|---|---|---|---|---|---|---|
| aug2023 | 6 | 1.0 | 1.0 | 1 / 0.0037 | 1 / 0.0040 | None (None, None) |
| aug2023b | 3 | 0.0 | 0.0 | 0 / 0.0001 | 0 / 0.0001 | None (None, None) |
| aug2026 | 10 | 3.0 | 3.0 | 1 / 0.0077 | 1 / 0.0077 | None (None, None) |
| jul2021 | 4 | 1.0 | 1.0 | 1 / 0.0011 | 1 / 0.0011 | None (None, None) |
| jul2023 | 5 | 0.0 | 0.0 | 0 / 0.0000 | 0 / 0.0000 | None (None, None) |
| sep2021 | 8 | 5.0 | 5.0 | 3 / 0.0143 | 3 / 0.0143 | None (None, None) |
| sep2022 | 4 | 1.0 | 1.0 | 0 / 0.0024 | 0 / 0.0024 | None (None, None) |
| may2018 | 3 | 1.0 | 1.0 | 0 / 0.0000 | 0 / 0.0000 | None (None, None) |
| aug2018b | 3 | 0.0 | 0.0 | 0 / 0.0009 | 0 / 0.0009 | None (None, None) |
| sep2018 | 5 | 1.0 | 1.0 | 0 / 0.0003 | 0 / 0.0003 | None (None, None) |
| sep2018w | 4 | 2.0 | 2.0 | 0 / 0.0000 | 0 / 0.0000 | None (None, None) |
| sep2018m | 4 | 1.0 | 1.0 | 0 / 0.0020 | 0 / 0.0020 | None (None, None) |
| sep2018b | 5 | 1.0 | 1.0 | 0 / 0.0000 | 0 / 0.0000 | None (None, None) |
| jul2019 | 5 | 0.0 | 0.0 | 0 / 0.0000 | 0 / 0.0000 | None (None, None) |
| aug2019 | 2 | 0.0 | 0.0 | 0 / 0.0000 | 0 / 0.0000 | None (None, None) |
| sep2019 | 2 | 1.0 | 1.0 | 0 / 0.0000 | 0 / 0.0000 | None (None, None) |
| jun2020 | 6 | 1.0 | 1.0 | 0 / 0.0033 | 0 / 0.0033 | None (None, None) |
| jun2020b | 4 | 0.0 | 0.0 | 0 / 0.0000 | 0 / 0.0000 | None (None, None) |
| aug2020b | 3 | 1.0 | 1.0 | 0 / 0.0000 | 0 / 0.0000 | None (None, None) |
| jul2021b | 4 | 1.0 | 1.0 | 0 / 0.0012 | 0 / 0.0012 | None (None, None) |
| jul2023b | 2 | 1.0 | 1.0 | 0 / 0.0005 | 0 / 0.0005 | None (None, None) |
| jul2023c | 4 | 1.0 | 1.0 | 0 / 0.0028 | 0 / 0.0028 | None (None, None) |
| jul2023d | 2 | 0.0 | 0.0 | 0 / 0.0023 | 0 / 0.0023 | None (None, None) |

| sep2023 (calibration, report only) | box 3 % hits | box rule hits / share | Leominster city rule hits / flagged | sink m3/s | gauge mean abs rise error m |
|---|---|---|---|---|---|
| base | 31.0 / 79 | 27 / 0.0152 | 27 / 47 | None | 0.1 |
| inlets | 31.0 / 79 | 27 / 0.0154 | 27 / 47 | None | 0.11 |

sep2023 inlets failure-mode check: city flags 47 -> 47, city rule-hit sites 27.0 -> 27.0, ratio –, in proportion: False

```

```
# River inflow: gauge diagnostic (not the decision)

| set | arm | n | median model / observed rise | median abs ln |
|---|---|---|---|---|
| heldout | base | 36 | 0.314 | 1.159 |
| heldout | inflow | 36 | 0.314 | 1.159 |
| development | base | 5 | 0.952 | 0.174 |
| development | inflow | 5 | 0.952 | 0.174 |
| held-out, area lt100 km2 | base | 14 | 0.05 | 2.994 |
| held-out, area lt100 km2 | inflow | 14 | 0.05 | 2.994 |
| held-out, area 100_300 km2 | base | 18 | 0.372 | 0.988 |
| held-out, area 100_300 km2 | inflow | 18 | 0.372 | 0.988 |
| held-out, area gt300 km2 | base | 4 | 0.826 | 0.327 |
| held-out, area gt300 km2 | inflow | 4 | 1.384 | 0.311 |
```
