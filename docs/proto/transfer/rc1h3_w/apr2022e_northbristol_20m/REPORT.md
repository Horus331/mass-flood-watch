# Road-closure prototype: apr2022e_transfer_apr2022e_northbristol_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2022-04-08T02:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 10,365 |
| Expected closures (sum of probabilities) | 17.7 |
| Segments with closure probability >= 50% | 1 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 5 (1.3 km) |
| Culverts overtopped / surcharged | 7 / 0 of 489 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 23.7 mm |
| Flood model run time | 1373 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.85 | River Road | Mattapoisett | 0.40 m of water at peak; over 30 cm for 16.0 h; 30 cm reached 2.5 h into the storm; worst hour 17 mm (54% of the storm) |
| 2 | 0.39 | New Bedford Road | Rochester | 0.27 m of water at peak; worst hour 17 mm (53% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.28 | (unnamed) | Rochester | 0.24 m of water at peak; worst hour 19 mm (56% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.12 | Route 105 | Rochester | 0.18 m of water at peak; worst hour 18 mm (60% of the storm); water beside the road 0.21 m below its crest (design freeboard 0.30 m; P 0.73); a culvert within 100 m is overtopped |
| 5 | 0.11 | Acushnet Road | Mattapoisett | 0.18 m of water at peak; worst hour 19 mm (55% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.07 | Dexter Lane | Rochester | 0.15 m of water at peak; worst hour 19 mm (55% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.06 | Route 6 | Dartmouth | 0.15 m of water at peak; worst hour 17 mm (59% of the storm) |
| 8 | 0.04 | Purchase Street | New Bedford | 0.12 m of water at peak; worst hour 16 mm (52% of the storm); water beside the road 0.41 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.4 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.52); road sag 0.5 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 16 mm; catchment 4.3 ha) (P 0.88) |
| 9 | 0.04 | Purchase Street | New Bedford | 0.12 m of water at peak; worst hour 19 mm (56% of the storm); water beside the road 0.35 m above its crest (design freeboard 0.30 m; P 1.00) |
| 10 | 0.04 | Deane Street | New Bedford | 0.12 m of water at peak; worst hour 19 mm (56% of the storm); water beside the road 0.35 m above its crest (design freeboard 0.30 m; P 1.00) |
| 11 | 0.03 | Manchester Lane | Acushnet | 0.12 m of water at peak; worst hour 15 mm (45% of the storm) |
| 12 | 0.03 | Hartley Road | Rochester | 0.12 m of water at peak; worst hour 19 mm (62% of the storm) |
| 13 | 0.03 | Route 105 | Rochester | 0.11 m of water at peak; worst hour 21 mm (59% of the storm) |
| 14 | 0.03 | Logan Street | New Bedford | 0.11 m of water at peak; worst hour 14 mm (48% of the storm) |
| 15 | 0.03 | Logan Street | New Bedford | 0.11 m of water at peak; worst hour 14 mm (48% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
