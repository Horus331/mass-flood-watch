# VOL1 step 0: where the rain goes before the flood solver (descriptive; no new runs)

From flood_meta.json of 45 rain-OK dev + open runs with 10 mm or more of area-average rain (held-out and locked storms not used).

| | storms | rain kept after the curve number (median) | rain left after the extra 2 mm/h soak-in (median) | water left, mm (median) |
|---|---|---|---|---|
| model left the area almost dry | 37 | 10% | 3% | 0.9 |
| model made floods | 8 | 24% | 11% | 7.5 |

The deployed loss is the curve number (AMC II, scale 0.88) and then a further 2 mm/h taken off every hour (LF_INFIL_MMH=2, mode rain). The curve number already holds back infiltration, so the second step may count the same loss twice. In storms with steady rain under 2 mm/h it removes most of what the curve number let through; in short, intense storms (sep2023, aug2021) it removes little.

This is a description, not a test. The test (VOL1 proper) is pre-registered on its own before any loss setting changes.

Figure: VOL1_STEP0.png.
