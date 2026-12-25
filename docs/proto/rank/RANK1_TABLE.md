# RANK1 exploratory table on the open storms (25 Dec 02:54Z)

`python proto/rank/rank1_table.py` -> RANK1_TABLE.json. Open storms only: no held-out storm and no 24 Dec data. 53 of 58 open storms (200
of 219 sites) have at least 90 % of their box segments in the District features file; the other 5 (19 sites) are left out. Both fixed
checks pass: model on all 58 storms = 24.8 hits; the subset gives 20.8 / 19.0 / 28.0 / 28.0 hits (model / static / equal / traffic).

| Ranking, top 3 % of roads | Sites caught | 3 % rate | 95 % (storms) | Official sites (26) | Crowd sites (174) |
|---|---|---|---|---|---|
| Model (VOL1 arm A) | 20.8 | 10.4 % | 6.6-14.7 | 26.9 % | 7.9 % |
| Static H×V×C | 19.0 | 9.5 % | 5.1-14.4 | 19.2 % | 8.0 % |
| Equal rank average, model + static | 28.0 | 14.0 % | 9.8-18.1 | 34.6 % | 10.9 % |
| Traffic (AADT) alone | 28.0 | 14.0 % | 8.4-20.6 | 53.8 % | 8.0 % |
| Model + traffic ranks | 24.0 | 12.0 % | 8.1-16.1 | 38.5 % | 8.0 % |

- Equal average minus model: +3.6 points (95 % -1.6 to +8.6); minus static: +4.5 (-0.5 to +9.6). Under 5 points with intervals that
  include 0, so not an established gain.
- Placebo (static averaged with the model's ranks shuffled within each storm, 200 draws): mean 16.8 hits, 95th percentile 22.0; the real
  equal average gives 28.0, above every draw. So the model's ranks add information to the static ranking that a random ranking does not.
- Traffic alone ties the equal average overall and leads on official sites (53.8 % of 26): reported closures follow busy roads. Prereg
  item (c) stands: RANK1 has to be shown beside traffic alone, and a RANK1 that does not beat it is a better predictor of reported
  closures, not better flood physics.
- Red-line rate (each arm at the model's own p >= 0.5 count): near 0 for every arm, because the model flags almost nothing at p >= 0.5 in
  these mostly dry open-storm boxes (0.01 % of roads). Roads flagged: 3.0 % for every arm at the 3 % budget.
- Open-storm rates sit far below the held-out 26.8 % because the site mix differs (mostly crowd sites in nearly dry boxes); they are not
  on the same scale.
