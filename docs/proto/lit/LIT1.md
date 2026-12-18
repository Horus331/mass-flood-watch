# LIT1 results: closure depth, match distance, depth inside H x V x C classes

Pre-registration: `PREREG_LIT1.md`. Deployed held-out runs, read only. No model change.

The pre-registered check did not pass exactly, so every comparison below is against this re-read of the deployed model, on the same sites: aug2026 scores 1 site more here (written record AUG2026-X01 matches road segment 22328 within 30 m on the catalogue road geometry, which the deployed run scored as a miss), and sep2018 has 2 more road segments here (3097 vs 3095; same hits). Official deployed figures stay 23/98 and 33/123.

## published (98 sites, 23 storms)

- Check: FAILED ['aug2026', 'sep2018'].
- Deployed model at 3 %: 24.0/98 = 24.5 %; chance 6.6 %.

| closure depth | 3 % rate | red-line rate | roads at red line | red-line lift |
|---|---|---|---|---|
| 0.15 m | 24.5 % | 15.3 % | 0.83 % | 5.6 |
| 0.3 m | 24.5 % | 7.1 % | 0.19 % | 10.6 |
| 0.5 m | 24.5 % | 2.0 % | 0.05 % | 10.5 |

| match radius | 3 % rate | chance | lift |
|---|---|---|---|
| nearest road | 17.3 % | 3.0 % | 5.8 |
| 20 m | 26.5 % | 6.7 % | 4.0 |
| 30 m | 26.5 % | 7.6 % | 3.5 |
| 50 m | 28.6 % | 9.3 % | 3.1 |
| 100 m | 35.7 % | 14.5 % | 2.5 |
| 150 m | 37.8 % | 21.0 % | 1.8 |
| partial credit (1 at 20 m, 0 at 150 m) | 32.4 % | | |

- Test C, depth inside H x V x C classes: 29.0/98 = 29.6 % (model 24.5 %, static 31.6 %); difference from the model, 95 % interval +0.0 to +11.6 points.

## published + written records (123 sites, 23 storms)

- Check: FAILED ['aug2026', 'sep2018'].
- Deployed model at 3 %: 34.0/123 = 27.6 %; chance 7.2 %.

| closure depth | 3 % rate | red-line rate | roads at red line | red-line lift |
|---|---|---|---|---|
| 0.15 m | 27.6 % | 18.7 % | 0.83 % | 5.6 |
| 0.3 m | 27.6 % | 8.9 % | 0.19 % | 10.6 |
| 0.5 m | 27.6 % | 3.3 % | 0.05 % | 13.0 |

| match radius | 3 % rate | chance | lift |
|---|---|---|---|
| nearest road | 17.9 % | 3.2 % | 5.6 |
| 20 m | 28.5 % | 7.1 % | 4.0 |
| 30 m | 29.3 % | 8.0 % | 3.7 |
| 50 m | 30.1 % | 9.6 % | 3.1 |
| 100 m | 38.2 % | 14.9 % | 2.6 |
| 150 m | 43.1 % | 21.0 % | 2.1 |
| partial credit (1 at 20 m, 0 at 150 m) | 35.6 % | | |

- Test C, depth inside H x V x C classes: 38.0/123 = 30.9 % (model 27.6 %, static 29.3 %); difference from the model, 95 % interval -1.4 to +8.9 points.

