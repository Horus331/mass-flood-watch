# SGC2 step 0: channel width at the gauges and marks (proto/depth/sgc2_step0.py)

Verdict: **not explained by channel drawing: SGC2 stops, VOL1 next**

- Check 1: Spearman(model/observed rise, min(W/20,1)) = 0.79 over 37 of 40 pairs (needs 0.5 or more).
- Check 2: zero-rise pairs 7, all with W/20 < 0.5: False.
- Reported: HWM2010 error vs burn depth over 55 marks: slope -0.85, r -0.26 (primary arm had no inflow).

| gauge | storm | km2 | obs rise | model rise | width m | W/20 | burn m |
|---|---|---|---|---|---|---|---|
| GATES BROOK NEAR WEST BOYLSTON,  | aug2018b | 8.1 | 0.85 | 0.0 | 4.68 | 0.234 | 0.098 |
| GATES BROOK NEAR WEST BOYLSTON,  | jul2023b | 8.1 | 0.68 | 0.0 | 4.68 | 0.234 | 0.098 |
| GATES BROOK NEAR WEST BOYLSTON,  | sep2021 | 8.1 | 0.77 | 0.0 | 4.68 | 0.234 | 0.098 |
| SEVENMILE RIVER NEAR SPENCER, MA | jul2019 | 22.8 | 0.3 | 0.03 | 8.16 | 0.408 | 0.239 |
| SEVENMILE RIVER NEAR SPENCER, MA | jul2023 | 22.8 | 0.24 | 0.0 | 8.16 | 0.408 | 0.239 |
| COCHITUATE BK BL LAKE COCHITUATE | aug2023 | 45.3 | 0.27 | 0.08 | 7.23 | 0.362 | 0.197 |
| QUINSIGAMOND RIVER AT NORTH GRAF | aug2020b | 66.3 | 0.05 | 0.0 | 11.82 | 0.591 | 0.433 |
| QUINSIGAMOND RIVER AT NORTH GRAF | aug2021 | 66.3 | 0.36 | 0.02 | 11.82 | 0.591 | 0.433 |
| QUINSIGAMOND RIVER AT NORTH GRAF | aug2023b | 66.3 | 0.21 | 0.0 | 11.82 | 0.591 | 0.433 |
| QUINSIGAMOND RIVER AT NORTH GRAF | jul2021b | 66.3 | 0.15 | 0.0 | 11.82 | 0.591 | 0.433 |
| QUINSIGAMOND RIVER AT NORTH GRAF | may2018 | 66.3 | 0.1 | 0.0 | 11.82 | 0.591 | 0.433 |
| QUINSIGAMOND RIVER AT NORTH GRAF | sep2018w | 66.3 | 0.19 | 0.0 | 11.82 | 0.591 | 0.433 |
| STILLWATER RIVER NEAR STERLING,  | aug2018b | 75.4 | 0.3 | 0.17 | 12.41 | 0.621 | 0.469 |
| OTTER RIVER AT OTTER RIVER, MA | jun2020b | 88.3 | 0.31 | 0.0 | 13.11 | 0.655 | 0.511 |
| OTTER RIVER AT OTTER RIVER, MA | sep2018b | 88.3 | 0.36 | 0.0 | 13.11 | 0.655 | 0.511 |
| QUINAPOXET RIVER AT CANADA MILLS | aug2018b | 119.9 | 0.38 | 0.12 | - | - | - |
| QUINAPOXET RIVER AT CANADA MILLS | jul2023b | 119.9 | 0.61 | 0.23 | - | - | - |
| WARE RIVER NEAR BARRE, MA | jul2023d | 142.7 | 0.0 | 0.0 | - | - | - |
| NORTH NASHUA RIVER AT FITCHBURG, | aug2026 | 166.3 | 1.03 | 0.96 | 16.45 | 0.823 | 0.736 |
| NORTH NASHUA RIVER AT FITCHBURG, | jul2023c | 166.3 | 0.88 | 0.64 | 16.45 | 0.823 | 0.736 |
| CHARLES RIVER AT MEDWAY, MA | jun2020 | 170.2 | 0.45 | 0.39 | 16.38 | 0.819 | 0.731 |
| BLACKSTONE RIVER, W. MAIN ST., A | aug2019 | 184.9 | 1.11 | 0.37 | 16.56 | 0.828 | 0.744 |
| BLACKSTONE RIVER, W. MAIN ST., A | aug2020b | 184.9 | 0.65 | 0.17 | 16.56 | 0.828 | 0.744 |
| BLACKSTONE RIVER, W. MAIN ST., A | aug2021 | 184.9 | 1.64 | 1.0 | 16.56 | 0.828 | 0.744 |
| BLACKSTONE RIVER, W. MAIN ST., A | aug2023b | 184.9 | 0.93 | 0.29 | 16.56 | 0.828 | 0.744 |
| BLACKSTONE RIVER, W. MAIN ST., A | jul2021 | 184.9 | 1.68 | 0.41 | 16.56 | 0.828 | 0.744 |
| BLACKSTONE RIVER, W. MAIN ST., A | jul2021b | 184.9 | 1.17 | 0.43 | 16.56 | 0.828 | 0.744 |
| BLACKSTONE RIVER, W. MAIN ST., A | may2018 | 184.9 | 0.62 | 0.17 | 16.56 | 0.828 | 0.744 |
| BLACKSTONE RIVER, W. MAIN ST., A | sep2021 | 184.9 | 2.14 | 0.74 | 16.56 | 0.828 | 0.744 |
| QUINEBAUG R BL WESTVILLE DAM NR  | sep2022 | 244.5 | 0.14 | 0.0 | 18.7 | 0.935 | 0.905 |
| WARE RIVER AT INTAKE WORKS NEAR  | jul2023d | 249.4 | 0.24 | 0.41 | 18.72 | 0.936 | 0.906 |
| SUDBURY RIVER AT SAXONVILLE, MA | aug2023 | 274.5 | 1.1 | 0.98 | 25.33 | 1.0 | 1.152 |
| NASHUA RIVER, WATER STREET BRIDG | aug2018b | 284.9 | 0.12 | 0.21 | 20.59 | 1.0 | 1.026 |
| NORTH NASHUA RIVER NEAR LEOMINST | aug2026 | 284.9 | 2.2 | 1.85 | 19.77 | 0.988 | 0.988 |
| NORTH NASHUA RIVER NEAR LEOMINST | jul2023c | 284.9 | 2.12 | 1.66 | 19.77 | 0.988 | 0.988 |
| BLACKSTONE RIVER AT NORTHBRIDGE, | aug2021 | 365.2 | 1.42 | 1.69 | 21.23 | 1.0 | 1.045 |
| BLACKSTONE RIVER AT NORTHBRIDGE, | sep2019 | 365.2 | 0.45 | 0.36 | 21.23 | 1.0 | 1.045 |
| BLACKSTONE RIVER, RT 122 BRIDGE  | jun2020 | 632.0 | 0.77 | 0.5 | 26.77 | 1.0 | 1.179 |
| BLACKSTONE RIVER, RT 122 BRIDGE  | sep2018m | 632.0 | 0.74 | 0.63 | 26.77 | 1.0 | 1.179 |
| BLACKSTONE RIVER, RT 122 BRIDGE  | sep2019 | 632.0 | 0.31 | 0.5 | 26.77 | 1.0 | 1.179 |
