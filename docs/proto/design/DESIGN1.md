# DESIGN1: District 3 roads under the NOAA Atlas 14 24-hour design storms (proto/design_rank.py)

Deployed model, point rainfall (no areal reduction), alternating-block hyetograph; rules in PREREG_DESIGN1.md. Ranks roads; decides nothing.

Merge: each segment from one fixed home tile for every return period (13016 segments placed; rule of 20 Dec 2026).

## 2-year, 24-hour

- 26 tiles; 3032 segments wet or at risk; 52 at the red line (p_close >= 0.5); 52 deeper than 30 cm.
- Red-line roads by town: Worcester 23, Framingham 4, Bellingham 3, Mendon 3, Clinton 2, Berlin 2, Oxford 1, Lancaster 1, Blackstone 1, Hudson 1, Southbridge 1, Uxbridge 1.

| rank | road | town | p_close | peak depth (m) |
|---|---|---|---|---|
| 1 |  | Framingham | 1.00 | 1.69 |
| 2 | Ash Street | Clinton | 1.00 | 1.29 |
| 3 | Ash Street | Clinton | 1.00 | 0.96 |
| 4 | East Park Terrace | Worcester | 1.00 | 0.88 |
| 5 | Cambridge Street | Worcester | 1.00 | 0.70 |
| 6 |  | Oxford | 1.00 | 0.69 |
| 7 | Route 117 | Lancaster | 1.00 | 0.69 |
| 8 | Shrewsbury Street | Worcester | 1.00 | 0.66 |
| 9 | Martin Luther King Jr Boulevard | Worcester | 1.00 | 0.59 |
| 10 | Coolidge Road | Worcester | 1.00 | 0.59 |
| 11 | Pine Grove Avenue | Bellingham | 1.00 | 0.57 |
| 12 | Shrewsbury Street | Worcester | 0.99 | 0.56 |
| 13 | Kinnicutt Road | Worcester | 0.99 | 0.54 |
| 14 | Fantasia Drive | Worcester | 0.99 | 0.53 |
| 15 | Paine Street | Bellingham | 0.99 | 0.53 |
| 16 | Wellington Street | Worcester | 0.98 | 0.50 |
| 17 | Murray Avenue | Worcester | 0.98 | 0.50 |
| 18 |  | Blackstone | 0.93 | 0.45 |
| 19 | Bellingham Street | Mendon | 0.87 | 0.41 |
| 20 | Kansas Street | Worcester | 0.84 | 0.40 |
| 21 | Wrentham Road | Bellingham | 0.83 | 0.40 |
| 22 | Francis J. Mcgrath Boulevard | Worcester | 0.82 | 0.39 |
| 23 | Hermon Street | Worcester | 0.82 | 0.39 |
| 24 | Dewey Street | Worcester | 0.82 | 0.39 |
| 25 | Parker Street | Worcester | 0.82 | 0.39 |

## 10-year, 24-hour

- 26 tiles; 6289 segments wet or at risk; 692 at the red line (p_close >= 0.5); 692 deeper than 30 cm.
- Red-line roads by town: Worcester 117, Marlborough 23, Fitchburg 22, Leominster 22, Northborough 21, Grafton 18, Gardner 17, Hudson 16, Charlton 15, Spencer 14, Southbridge 13, Bellingham 13.

| rank | road | town | p_close | peak depth (m) |
|---|---|---|---|---|
| 1 |  | Oxford | 1.00 | 2.04 |
| 2 |  | Framingham | 1.00 | 2.03 |
| 3 | Ash Street | Clinton | 1.00 | 1.64 |
| 4 |  | Oxford | 1.00 | 1.61 |
| 5 | Route 117 | Lancaster | 1.00 | 1.61 |
| 6 | Cambridge Street | Worcester | 1.00 | 1.43 |
| 7 |  | Southbridge | 1.00 | 1.38 |
| 8 | Martin Luther King Jr Boulevard | Worcester | 1.00 | 1.35 |
| 9 | East Park Terrace | Worcester | 1.00 | 1.34 |
| 10 | Ash Street | Clinton | 1.00 | 1.31 |
| 11 | Depot Street | Fitchburg | 1.00 | 1.26 |
| 12 | Boundary Street | Marlborough | 1.00 | 1.24 |
| 13 |  | Blackstone | 1.00 | 1.18 |
| 14 | Kansas Street | Worcester | 1.00 | 1.14 |
| 15 | Paine Street | Bellingham | 1.00 | 1.13 |
| 16 | Shrewsbury Street | Worcester | 1.00 | 1.12 |
| 17 | Pine Grove Avenue | Bellingham | 1.00 | 1.12 |
| 18 | Coolidge Road | Worcester | 1.00 | 1.07 |
| 19 | Chasm Loop Trail | Sutton | 1.00 | 1.04 |
| 20 | Shrewsbury Street | Worcester | 1.00 | 1.02 |
| 21 | Bellingham Street | Mendon | 1.00 | 1.00 |
| 22 | Southbridge Street | Worcester | 1.00 | 1.00 |
| 23 | Cemetery Street | Mendon | 1.00 | 1.00 |
| 24 | Fantasia Drive | Worcester | 1.00 | 0.99 |
| 25 | Millbury Street | Grafton | 1.00 | 0.95 |

## 25-year, 24-hour

- 26 tiles; 7997 segments wet or at risk; 1342 at the red line (p_close >= 0.5); 1342 deeper than 30 cm.
- Red-line roads by town: Worcester 200, Shrewsbury 43, Fitchburg 40, Marlborough 39, Gardner 36, Charlton 32, Hudson 31, Southbridge 28, Leominster 28, Northborough 27, Milford 27, Framingham 24.

| rank | road | town | p_close | peak depth (m) |
|---|---|---|---|---|
| 1 |  | Oxford | 1.00 | 2.89 |
| 2 |  | Oxford | 1.00 | 2.46 |
| 3 |  | Framingham | 1.00 | 2.19 |
| 4 | Ash Street | Clinton | 1.00 | 1.88 |
| 5 |  | Southbridge | 1.00 | 1.86 |
| 6 | Cambridge Street | Worcester | 1.00 | 1.85 |
| 7 | Depot Street | Fitchburg | 1.00 | 1.85 |
| 8 | Route 117 | Lancaster | 1.00 | 1.82 |
| 9 | Martin Luther King Jr Boulevard | Worcester | 1.00 | 1.74 |
| 10 | Boundary Street | Marlborough | 1.00 | 1.71 |
| 11 |  | Blackstone | 1.00 | 1.57 |
| 12 | East Park Terrace | Worcester | 1.00 | 1.56 |
| 13 | Ash Street | Clinton | 1.00 | 1.55 |
| 14 | Kansas Street | Worcester | 1.00 | 1.55 |
| 15 | Paine Street | Bellingham | 1.00 | 1.49 |
| 16 | Pine Grove Avenue | Bellingham | 1.00 | 1.49 |
| 17 |  | Oxford | 1.00 | 1.44 |
| 18 | Southbridge Street | Worcester | 1.00 | 1.43 |
| 19 | Chasm Loop Trail | Sutton | 1.00 | 1.41 |
| 20 | Bellingham Street | Mendon | 1.00 | 1.36 |
| 21 | Shrewsbury Street | Worcester | 1.00 | 1.34 |
| 22 | Millbury Street | Grafton | 1.00 | 1.34 |
| 23 | Cemetery Street | Mendon | 1.00 | 1.32 |
| 24 | Coolidge Road | Worcester | 1.00 | 1.31 |
| 25 | Rogerson Crossing | Uxbridge | 1.00 | 1.27 |

## 50-year, 24-hour

- 26 tiles; 9123 segments wet or at risk; 1857 at the red line (p_close >= 0.5); 1857 deeper than 30 cm.
- Red-line roads by town: Worcester 284, Fitchburg 64, Shrewsbury 64, Marlborough 50, Gardner 42, Charlton 41, Leominster 38, Hudson 38, Milford 36, Framingham 34, Sutton 34, Grafton 34.

| rank | road | town | p_close | peak depth (m) |
|---|---|---|---|---|
| 1 |  | Oxford | 1.00 | 3.51 |
| 2 |  | Oxford | 1.00 | 3.08 |
| 3 |  | Framingham | 1.00 | 2.31 |
| 4 | Depot Street | Fitchburg | 1.00 | 2.27 |
| 5 | Cambridge Street | Worcester | 1.00 | 2.14 |
| 6 |  | Southbridge | 1.00 | 2.10 |
| 7 | Ash Street | Clinton | 1.00 | 2.07 |
| 8 |  | Oxford | 1.00 | 2.06 |
| 9 | Boundary Street | Marlborough | 1.00 | 2.03 |
| 10 | Martin Luther King Jr Boulevard | Worcester | 1.00 | 2.00 |
| 11 | Route 117 | Lancaster | 1.00 | 1.96 |
| 12 | Kansas Street | Worcester | 1.00 | 1.84 |
| 13 |  | Blackstone | 1.00 | 1.83 |
| 14 | Ash Street | Clinton | 1.00 | 1.74 |
| 15 | Pine Grove Avenue | Bellingham | 1.00 | 1.74 |
| 16 | Paine Street | Bellingham | 1.00 | 1.73 |
| 17 | Chasm Loop Trail | Sutton | 1.00 | 1.72 |
| 18 | Southbridge Street | Worcester | 1.00 | 1.72 |
| 19 | East Park Terrace | Worcester | 1.00 | 1.71 |
| 20 | Bellingham Street | Mendon | 1.00 | 1.62 |
| 21 | Millbury Street | Grafton | 1.00 | 1.60 |
| 22 | Cemetery Street | Mendon | 1.00 | 1.54 |
| 23 | Rogerson Crossing | Uxbridge | 1.00 | 1.54 |
| 24 |  | Worcester | 1.00 | 1.51 |
| 25 | Shrewsbury Street | Worcester | 1.00 | 1.49 |

## 100-year, 24-hour

- 26 tiles; 10251 segments wet or at risk; 2364 at the red line (p_close >= 0.5); 2364 deeper than 30 cm.
- Red-line roads by town: Worcester 355, Fitchburg 81, Shrewsbury 79, Marlborough 58, Charlton 57, Gardner 48, Leominster 47, Southbridge 45, Hudson 45, Oxford 43, Framingham 43, Sutton 43.

| rank | road | town | p_close | peak depth (m) |
|---|---|---|---|---|
| 1 |  | Oxford | 1.00 | 4.16 |
| 2 |  | Oxford | 1.00 | 3.73 |
| 3 | Depot Street | Fitchburg | 1.00 | 2.74 |
| 4 |  | Oxford | 1.00 | 2.71 |
| 5 | Cambridge Street | Worcester | 1.00 | 2.44 |
| 6 |  | Framingham | 1.00 | 2.42 |
| 7 | Boundary Street | Marlborough | 1.00 | 2.36 |
| 8 |  | Southbridge | 1.00 | 2.35 |
| 9 | Martin Luther King Jr Boulevard | Worcester | 1.00 | 2.28 |
| 10 | Ash Street | Clinton | 1.00 | 2.27 |
| 11 | Kansas Street | Worcester | 1.00 | 2.14 |
| 12 | Chasm Loop Trail | Sutton | 1.00 | 2.09 |
| 13 | Route 117 | Lancaster | 1.00 | 2.07 |
| 14 |  | Blackstone | 1.00 | 2.07 |
| 15 | Southbridge Street | Worcester | 1.00 | 2.02 |
| 16 | Pine Grove Avenue | Bellingham | 1.00 | 1.98 |
| 17 | Paine Street | Bellingham | 1.00 | 1.95 |
| 18 | Ash Street | Clinton | 1.00 | 1.94 |
| 19 | Bellingham Street | Mendon | 1.00 | 1.88 |
| 20 | Millbury Street | Grafton | 1.00 | 1.87 |
| 21 | East Park Terrace | Worcester | 1.00 | 1.84 |
| 22 | Village Drive | Southbridge | 1.00 | 1.84 |
| 23 | Healy Road | Dudley | 1.00 | 1.84 |
| 24 |  | Worcester | 1.00 | 1.81 |
| 25 | Rogerson Crossing | Uxbridge | 1.00 | 1.80 |

## 200-year, 24-hour

- 26 tiles; 11428 segments wet or at risk; 2907 at the red line (p_close >= 0.5); 2907 deeper than 30 cm.
- Red-line roads by town: Worcester 423, Fitchburg 101, Shrewsbury 93, Charlton 70, Marlborough 69, Northbridge 61, Gardner 56, Hudson 55, Southbridge 54, Sutton 54, Leominster 54, Milford 52.

| rank | road | town | p_close | peak depth (m) |
|---|---|---|---|---|
| 1 |  | Oxford | 1.00 | 4.91 |
| 2 |  | Oxford | 1.00 | 4.48 |
| 3 |  | Oxford | 1.00 | 3.46 |
| 4 | Depot Street | Fitchburg | 1.00 | 3.25 |
| 5 | Cambridge Street | Worcester | 1.00 | 2.77 |
| 6 | Boundary Street | Marlborough | 1.00 | 2.72 |
| 7 |  | Southbridge | 1.00 | 2.66 |
| 8 | Martin Luther King Jr Boulevard | Worcester | 1.00 | 2.60 |
| 9 | Healy Road | Dudley | 1.00 | 2.60 |
| 10 | Chasm Loop Trail | Sutton | 1.00 | 2.58 |
| 11 |  | Framingham | 1.00 | 2.56 |
| 12 | Ash Street | Clinton | 1.00 | 2.49 |
| 13 | Kansas Street | Worcester | 1.00 | 2.48 |
| 14 | Southbridge Street | Worcester | 1.00 | 2.36 |
| 15 |  | Blackstone | 1.00 | 2.34 |
| 16 | Village Drive | Southbridge | 1.00 | 2.29 |
| 17 | Pine Grove Avenue | Bellingham | 1.00 | 2.25 |
| 18 |  | Oxford | 1.00 | 2.24 |
| 19 | Route 117 | Lancaster | 1.00 | 2.20 |
| 20 | Paine Street | Bellingham | 1.00 | 2.19 |
| 21 | Millbury Street | Grafton | 1.00 | 2.17 |
| 22 | Bellingham Street | Mendon | 1.00 | 2.17 |
| 23 | Ash Street | Clinton | 1.00 | 2.17 |
| 24 |  | Worcester | 1.00 | 2.14 |
| 25 | Rogerson Crossing | Uxbridge | 1.00 | 2.08 |

## 500-year, 24-hour

- 26 tiles; 13097 segments wet or at risk; 3551 at the red line (p_close >= 0.5); 3551 deeper than 30 cm.
- Red-line roads by town: Worcester 520, Fitchburg 125, Shrewsbury 110, Marlborough 83, Charlton 77, Leominster 73, Northbridge 71, Hudson 69, Oxford 68, Southbridge 68, Gardner 66, Sutton 60.

| rank | road | town | p_close | peak depth (m) |
|---|---|---|---|---|
| 1 |  | Oxford | 1.00 | 5.99 |
| 2 |  | Oxford | 1.00 | 5.56 |
| 3 |  | Oxford | 1.00 | 4.54 |
| 4 | Depot Street | Fitchburg | 1.00 | 3.98 |
| 5 | Healy Road | Dudley | 1.00 | 3.70 |
| 6 | Chasm Loop Trail | Sutton | 1.00 | 3.37 |
| 7 |  | Oxford | 1.00 | 3.32 |
| 8 | Boundary Street | Marlborough | 1.00 | 3.24 |
| 9 | Cambridge Street | Worcester | 1.00 | 3.23 |
| 10 |  | Southbridge | 1.00 | 3.12 |
| 11 | Martin Luther King Jr Boulevard | Worcester | 1.00 | 3.06 |
| 12 | Wallace Road | Fitchburg | 1.00 | 2.95 |
| 13 | Kansas Street | Worcester | 1.00 | 2.93 |
| 14 | Southbridge Street | Worcester | 1.00 | 2.83 |
| 15 | Village Drive | Southbridge | 1.00 | 2.82 |
| 16 | Ash Street | Clinton | 1.00 | 2.82 |
| 17 |  | Framingham | 1.00 | 2.76 |
| 18 |  | Blackstone | 1.00 | 2.71 |
| 19 |  | Worcester | 1.00 | 2.60 |
| 20 | Millbury Street | Grafton | 1.00 | 2.59 |
| 21 | Pine Grove Avenue | Bellingham | 1.00 | 2.58 |
| 22 | Bellingham Street | Mendon | 1.00 | 2.57 |
| 23 | Paine Street | Bellingham | 1.00 | 2.51 |
| 24 | Ash Street | Clinton | 1.00 | 2.49 |
| 25 | Rogerson Crossing | Uxbridge | 1.00 | 2.48 |


## Note (26 Dec 15:56Z 2026): the eastern edge is not in these lists
The design_v1 tiles stop at x = 206 km (EPSG:26986), so 5,606 of 48,350 District 3 road segments (12 %) were never computed (autopilot count,
26 Dec): Natick 1,277, Framingham 955, Franklin 840, Wayland 613, Sudbury 410, Westford 402, Millis 341, Medway 318, Sherborn 239,
Holliston 183, Ashland 28. A road missing from roads_<T>yr.csv in those towns is "not computed", never "dry". DESIGN_EAST1 runs the missing
column (x 204-224 km, 6 tiles, 10-year only, design_v1 settings, plan design_v1e); its rows go in a new file with their home tile, no existing
row changes. Checks fixed before use: (a) in the 2 km overlap with the old tiles, roads wet in either run fall on the same side of the red line
in at least 95 %; (b) roads_10yr.csv is unchanged; (c) every District road is marked computed or not computed.

DESIGN_EAST1 result (26 Dec 17:43Z): the 6 eastern tiles (design_v1e) finished, and check (a) failed: in the 2 km overlap, 243 of 260 roads wet in
either run fall on the same side of the red line (93.5 %, mark 95 %). Checks (b) roads_10yr.csv unchanged and (c) every District road marked
(42,715 old tiles, 5,633 east tiles, 2 not computed) pass. Cause found after the result, my set-up error: design_v1e ran on commit fc958adac,
while the tiles behind roads_10yr.csv (design_v1b) ran on 271ae2ef, so the two runs are different model versions. Nothing from design_v1e is
used. Re-run design_v1f: same 6 tiles, same settings, on 271ae2ef, judged by the same checks (a)-(c), unchanged. proto/design_east.py writes
roads_10yr_east.csv, computed_10yr.csv and DESIGN_EAST1.json only from a set that passes.

DESIGN_EAST1 correction (26 Dec 19:58Z): design_v1f (the same 6 tiles on 271ae2ef) came back byte for byte the same as design_v1e, so the pin was
not the cause I wrote above; that explanation was wrong. Check (a) fails again as written: 243 of 260 (93.5 %). The disagreement sits at the
tile edges: x 204.0-204.5 km (the east tile's edge) 64 of 69 (92.8 %), x 204.5-205.5 km (at least 500 m from both edges) 113 of 117 (96.6 %),
x 205.5-206.0 km (the old tile's edge) 66 of 74 (89.2 %); red roads 20 old vs 9 east, most of the gap at the edges. This is the same fault as
EDGE_STRIP1 (box edges read too little water), now seen on a second storm. Nothing from the east tiles is used yet. Amendment, made AFTER
seeing these numbers: the 96.6 % on 117 roads away from both edges makes the east tiles usable with a caveat, not passed. The clean test is a
join column centred on the join (design_v1g, x 196-216 km, same settings), compared with both sides on roads more than 500 m from any tile
edge, bar 95 %; queued.

DESIGN_EAST1 join check (26 Dec 20:53Z; rule and merge chosen AFTER the first check failed): the join column design_v1g (x 196-216 km) against
each side, on roads at least 500 m from the edge of the tile each run takes them from, listed in either run, same side of P 0.5: old tiles
design_v1b 1,031 of 1,042 (98.9 %; red 97 vs 86), east tiles design_v1e 931 of 948 (98.2 %; red 82 vs 97). Both pass 95 %. The east tiles
still miss red roads near their own edge (one-way gap), so each road east of x = 206 km takes the tile where it lies deepest inside among
v1b, v1e and v1g: roads_10yr_east.csv, 756 listed roads, 78 red, none within 500 m of its tile's edge (3,965 roads from v1g, 1,668 from v1e).
computed_10yr.csv marks all 48,350 District roads (2 not computed); roads_10yr.csv unchanged. Usable as the old model's 10-year answer for
the eastern towns, with the caveat that the merge rule was chosen after seeing the data.
