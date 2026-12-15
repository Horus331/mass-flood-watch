# Model vs static H x V x C vs chance on the MEASURE.md sites (proto/static_compare.py)

Check (a) site sets and scorer: pass. 23 held-out District 3 storms, box domain, 95 % intervals from 2000 paired bootstrap draws over storms.

| label set | measure | model | static H x V x C | chance |
|---|---|---|---|---|
| published | 3 % prediction rate | 23.5 % (23/98) [15-32] | 31.6 % (31/98) [22-40] | 6.6 % (6.45/98) [6-7] |
| published | red-line rate (model's own rule count) | 6.1 % (6/98) [1-12] | 6.1 % (6/98) [0-16] | 0.7 % (0.66/98) [0-1] |
| published + written records | 3 % prediction rate | 26.8 % (33/123) [17-36] | 29.3 % (36/123) [21-38] | 7.2 % (8.84/123) [7-8] |
| published + written records | red-line rate (model's own rule count) | 8.1 % (10/123) [2-15] | 5.7 % (7/123) [0-15] | 0.8 % (1.04/123) [0-2] |

Roads flagged: 3 % budget = 3.00 % of segments for every method; red line = 0.19 % (the model's rule count, used for all three).
Static minus model at 3 %, 95 % interval: published [+0.0, +18.4] points; with written records [-6.3, +13.3] points.

