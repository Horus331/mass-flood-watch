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
