# Road-closure prototype: apr2018e_transfer_apr2018e_farmhill_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-04-16T12:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 24,721 |
| Expected closures (sum of probabilities) | 40.0 |
| Segments with closure probability >= 50% | 2 (0.1 km) |
| Further segments that may close (stream reaches the road crest) | 4 (1.1 km) |
| Culverts overtopped / surcharged | 8 / 0 of 687 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 10.1 mm |
| Flood model run time | 1248 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Mill Street | Arlington | 0.62 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 8 mm (16% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.99 | Highland Avenue | Winchester | 0.55 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 13.0 h into the storm; worst hour 8 mm (15% of the storm) |
| 3 | 0.27 | Ramp-US 3 | Burlington | 0.24 m of water at peak; worst hour 8 mm (16% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.27 | Ramp | Burlington | 0.24 m of water at peak; worst hour 8 mm (16% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.11 | Shawsheen Road | Bedford | 0.18 m of water at peak; worst hour 9 mm (17% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.11 | Mill Street | Reading | 0.18 m of water at peak; worst hour 8 mm (16% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.11 | Page Road | Bedford | 0.18 m of water at peak; worst hour 9 mm (17% of the storm) |
| 8 | 0.11 | Page Road | Bedford | 0.18 m of water at peak; worst hour 9 mm (17% of the storm) |
| 9 | 0.11 | Mill Street | Reading | 0.18 m of water at peak; worst hour 8 mm (16% of the storm) |
| 10 | 0.09 | Lexington Street | Woburn | 0.17 m of water at peak; worst hour 8 mm (16% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.09 | Anna Road | Woburn | 0.16 m of water at peak; worst hour 8 mm (15% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.04 | Sylvester Avenue | Winchester | 0.13 m of water at peak; worst hour 8 mm (16% of the storm) |
| 13 | 0.04 | I-93 | Medford | 0.13 m of water at peak; worst hour 9 mm (18% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.24); road sag 1.6 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 9 mm; catchment 25.1 ha) (P 0.15) |
| 14 | 0.04 | Sylvester Avenue | Winchester | 0.12 m of water at peak; worst hour 8 mm (16% of the storm) |
| 15 | 0.04 | Route 28 | North Reading | 0.12 m of water at peak; worst hour 8 mm (16% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
