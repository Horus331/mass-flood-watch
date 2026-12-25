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

## Update 03:59Z: three-way rank sum and two more placebos (autopilot lead, reproduced here)

Placebo seed fixed (zlib.crc32 of the storm name, so reruns give the same draws); restated: the plain equal average's placebo is mean
16.6, 95th percentile 23.0 hits, against 28.0 real (no draw reaches it).

| | Sites caught (200) | 3 % rate | 95 % |
|---|---|---|---|
| equal3 = rank(model) + rank(static) + rank(traffic) | 37.0 | 18.5 % | 14.2-23.4 |
| equal3 minus model | | +8.1 pts | +2.6 to +13.9 |
| equal3 minus equal (model + static) | | +4.5 pts | +0.5 to +8.9 |
| equal3 minus traffic alone | | +4.5 pts | -1.0 to +9.4 |

- Official sites 46.2 % (of 26), crowd 14.4 % (of 174).
- Same-traffic placebo (model ranks shuffled only among roads in the same traffic tenth, 200 draws): equal3 mean 25.0, 95th percentile
  31.0, max 36.0, against 37.0 real; for the equal average, mean 18.9, p95 25.0, max 29.0, against 28.0. So the model's ranks add something
  beyond traffic.
- Search placebo (the whole family of 8 combinations tried, best arm of each shuffled draw against the best real arm): real best 38.0
  (weights 1,2,1), placebo best mean 26.4, p95 32.0; 0.5 % of draws reach 38. So the gain survives pricing in the number of tries.
- Still not shown better than traffic alone (interval includes 0). Traffic is already inside the static score, so it counts twice; part of
  any gain may be that busy roads are reported more. Prof. Tao's 1 Dec point (a flooded road that cuts off first responders matters more than
  one in the middle of nowhere) supports traffic as a consequence term, reported apart from flood physics.
- For the RANK1 prereg (26-27 Dec): equal3 is the candidate primary arm (no fitted weights), named before any other data is read; then the
  Districts 4-6 storms as a second test; then one held-out run 5-7 Jan against 32 % (33/123 now), with traffic alone on the same sites,
  red-line rate and % roads flagged beside it.

## Update 04:58Z: two controls (autopilot lead, reproduced here; tried after seeing equal3, so exploratory)

| Ranking (53 open storms, 200 sites) | 3 % rate | 95 % | 10 % budget | Listed roads in the busiest traffic tenth |
|---|---|---|---|---|
| Model alone | 10.4 % | 6.6-14.7 | 31.3 % | 21.8 % |
| equal3 (model + static + traffic) | 18.5 % | 14.2-23.4 | 35.0 % | 60.2 % |
| Static + traffic, no flood model | 13.0 % | 8.3-17.9 | 28.5 % | 99.4 % |
| Model + hazard + traffic (traffic counted once) | 13.0 % | 9.0-17.4 | 36.5 % | 65.7 % |
| Hazard + traffic, no model | 13.0 % | 8.6-17.7 | 29.5 % | 58.6 % |
| Model + hazard | 7.7 % | 4.1-11.8 | 32.5 % | 26.0 % |
| Hazard alone (FEMA share + low HAND) | 6.0 % | 3.2-9.2 | 19.9 % | 21.0 % |

- equal3 minus static + traffic: +5.5 points (95 % +0.5 to +10.4). The cleanest sign so far that the flood model adds to the ranking.
- But the once-counted version (model + hazard + traffic) minus the model alone: +2.6 points (-2.4 to +7.7), no shown gain at 3 %. So at the
  3 % budget equal3's lead depends on traffic and road class being counted twice (static already holds traffic). At the 10 % budget the
  once-counted version is level or slightly ahead (36.5 % vs 35.0 %).
- For the RANK1 prereg, to be written before Districts 4-6 are read: equal3 primary (no fitted weights); once-counted model + hazard +
  traffic as the fixed secondary; static + traffic and traffic alone as required controls, with fixed wording: if equal3 minus static +
  traffic has an interval including 0 on Districts 4-6, the flood model is not claimed to add to the ranking. Report the busiest-traffic
  share, official / crowd split and the 10 % budget for every arm. Held-out gate unchanged: 40/123 (32 %) vs 33/123 (26.8 %).
