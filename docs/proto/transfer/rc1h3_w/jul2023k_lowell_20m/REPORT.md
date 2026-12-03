# Road-closure prototype: jul2023k_transfer_jul2023k_lowell_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-07-21T15:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 16,863 |
| Expected closures (sum of probabilities) | 43.0 |
| Segments with closure probability >= 50% | 2 (0.4 km) |
| Further segments that may close (stream reaches the road crest) | 51 (9.0 km) |
| Culverts overtopped / surcharged | 40 / 1 of 906 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 50.2 mm |
| Flood model run time | 1195 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.79 | Turnpike Road | Chelmsford | 0.38 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 10.5 h into the storm; worst hour 32 mm (58% of the storm); water beside the road 0.15 m above its crest (design freeboard 0.30 m; P 1.00) |
| 2 | 0.71 | North Billerica Road | Tewksbury | 0.36 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 9.0 h into the storm; worst hour 49 mm (80% of the storm); culvert (Marginal Brook): headwater 88.42 m vs road crest 1.22 m, 1.9 m3/s |
| 3 | 0.39 | Felton Street | Lowell | 0.27 m of water at peak; worst hour 47 mm (75% of the storm) |
| 4 | 0.39 | Felton Street | Lowell | 0.27 m of water at peak; worst hour 47 mm (74% of the storm); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.33); a culvert within 100 m is overtopped |
| 5 | 0.31 | Acton Street | Lowell | 0.25 m of water at peak; worst hour 46 mm (73% of the storm); water beside the road 0.45 m below its crest (design freeboard 0.30 m; P 0.16); a culvert within 100 m is overtopped |
| 6 | 0.29 | Douglas Road | Lowell | 0.24 m of water at peak; worst hour 45 mm (73% of the storm); water beside the road 0.30 m above its crest (design freeboard 0.30 m; P 1.00) |
| 7 | 0.28 | Summer Street | Chelmsford | 0.24 m of water at peak; worst hour 31 mm (54% of the storm) |
| 8 | 0.26 | Frasier Lane | Tewksbury | 0.23 m of water at peak; worst hour 41 mm (78% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.22) |
| 9 | 0.25 | River Road | Tewksbury | 0.23 m of water at peak; worst hour 38 mm (72% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.24 | Pinnacle Street | Tewksbury | 0.23 m of water at peak; worst hour 28 mm (68% of the storm) |
| 11 | 0.23 | Route 110 | Chelmsford | 0.23 m of water at peak; worst hour 28 mm (46% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.21 | Ramp | Tewksbury | 0.22 m of water at peak; worst hour 47 mm (80% of the storm); water beside the road 0.40 m above its crest (design freeboard 0.30 m; P 1.00); road sag 1.4 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 47 mm; catchment 13.7 ha) (P 1.00) |
| 13 | 0.19 | Woburn Street | Lowell | 0.21 m of water at peak; worst hour 46 mm (74% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.18 | Moore Street | Lowell | 0.21 m of water at peak; worst hour 42 mm (65% of the storm); water beside the road 0.01 m above its crest (design freeboard 0.30 m; P 0.98); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 41 mm; catchment 10.1 ha) (P 0.20) |
| 15 | 0.17 | (unnamed) | Dracut | 0.21 m of water at peak; worst hour 35 mm (70% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
