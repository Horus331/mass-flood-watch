# Road-closure prototype: jan2018e_transfer_jan2018e_newbedford_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-01-12T18:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 10,200 |
| Expected closures (sum of probabilities) | 19.6 |
| Segments with closure probability >= 50% | 1 (0.2 km) |
| Further segments that may close (stream reaches the road crest) | 4 (1.3 km) |
| Culverts overtopped / surcharged | 10 / 0 of 482 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 16.0 mm |
| Flood model run time | 2373 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.81 | Reed Road | Westport | 0.39 m of water at peak; over 30 cm for 14.0 h; 30 cm reached 14.5 h into the storm; worst hour 13 mm (15% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.46 | Union Avenue | Westport | 0.29 m of water at peak; worst hour 13 mm (15% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.33 | Route 177 | Westport | 0.26 m of water at peak; worst hour 13 mm (15% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.26 | Route 6 | Westport | 0.23 m of water at peak; worst hour 14 mm (16% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.12 | Old Bedford Road | Westport | 0.18 m of water at peak; worst hour 14 mm (15% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.12 | Route 6 | Dartmouth | 0.18 m of water at peak; worst hour 12 mm (15% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.11 | Drift Road | Westport | 0.18 m of water at peak; worst hour 12 mm (15% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.11 | Drift Road | Westport | 0.18 m of water at peak; worst hour 12 mm (15% of the storm) |
| 9 | 0.07 | Gifford Road | Westport | 0.15 m of water at peak; worst hour 14 mm (15% of the storm) |
| 10 | 0.06 | Flag Swamp Road | Dartmouth | 0.15 m of water at peak; worst hour 13 mm (14% of the storm) |
| 11 | 0.06 | Flag Swamp Road | Dartmouth | 0.15 m of water at peak; worst hour 13 mm (14% of the storm) |
| 12 | 0.06 | Mosher Street | New Bedford | 0.14 m of water at peak; worst hour 11 mm (16% of the storm); water beside the road 0.08 m above its crest (design freeboard 0.30 m; P 0.99) |
| 13 | 0.04 | Chase Road | Dartmouth | 0.13 m of water at peak; worst hour 12 mm (16% of the storm) |
| 14 | 0.04 | North Hixville Road | Dartmouth | 0.12 m of water at peak; worst hour 13 mm (15% of the storm) |
| 15 | 0.04 | Route 88 | Westport | 0.12 m of water at peak; worst hour 14 mm (16% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
