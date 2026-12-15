# LOSO calibration: evaluation (proto/loso_eval.py)

Verdict: **not adopted**

- A1 LOSO site hits at 3 % on the held-out 23: 22 vs deployed 23 of 98 (need +1): False
- A2 held-out storms losing a site under LOSO: {'aug2020b': 1.0, 'sep2018w': 2.0, 'sep2021': 1.0}: False
- A3 all-25 choice cn80_i38: rule-flagged 57 vs 244 (cap 1.05 x), lift 13.43 vs 10.08: True
- Single-storm picks (Mo's question): {'sep2023': 'cn80_i38', 'aug2021': 'cn88_i20'}, held-out 23 hits at 3 %: {'sep2023': 22.0, 'aug2021': 23.0}

| held-out storm (left out) | fold choice |
|---|---|
| aug2018b | cn80_i38 |
| aug2019 | cn80_i38 |
| aug2020b | cn80_i38 |
| aug2021 | cn80_i38 |
| aug2023 | cn80_i38 |
| aug2023b | cn80_i38 |
| aug2026 | cn80_i38 |
| jul2019 | cn80_i38 |
| jul2021 | cn80_i38 |
| jul2021b | cn80_i38 |
| jul2023 | cn80_i38 |
| jul2023b | cn80_i38 |
| jul2023c | cn80_i38 |
| jul2023d | cn80_i38 |
| jun2020 | cn80_i38 |
| jun2020b | cn80_i38 |
| may2018 | cn80_i38 |
| sep2018 | cn80_i38 |
| sep2018b | cn80_i38 |
| sep2018m | cn80_i38 |
| sep2018w | cn80_i38 |
| sep2019 | cn80_i38 |
| sep2021 | cn80_i38 |
| sep2022 | cn80_i38 |
| sep2023 | cn88_i20 |

| combination | held-out 23 hits at 3 % | rule-flagged |
|---|---|---|
| cn88_i20 | 23 | 244 |
| cn80_i13 | 24 | 142 |
| cn80_i20 | 24 | 109 |
| cn80_i38 | 22 | 57 |
| cn88_i13 | 23 | 314 |
| cn88_i38 | 21 | 128 |
| cn96_i13 | 24 | 567 |
| cn96_i20 | 24 | 460 |
| cn96_i38 | 21 | 278 |
