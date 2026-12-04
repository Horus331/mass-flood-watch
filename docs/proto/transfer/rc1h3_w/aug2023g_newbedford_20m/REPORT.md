# Road-closure prototype: aug2023g_transfer_aug2023g_newbedford_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2023-08-08T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 10,307 |
| Expected closures (sum of probabilities) | 44.2 |
| Segments with closure probability >= 50% | 6 (1.5 km) |
| Further segments that may close (stream reaches the road crest) | 92 (17.8 km) |
| Culverts overtopped / surcharged | 44 / 0 of 474 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 68.3 mm |
| Flood model run time | 1239 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.98 | Reed Road | Westport | 0.50 m of water at peak; over 30 cm for 10.5 h; 30 cm reached 8.0 h into the storm; worst hour 63 mm (98% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.82 | River Road | Mattapoisett | 0.39 m of water at peak; over 30 cm for 16.0 h; 30 cm reached 2.5 h into the storm; worst hour 19 mm (71% of the storm) |
| 3 | 0.66 | Chase Road | Dartmouth | 0.34 m of water at peak; over 30 cm for 3.5 h; 30 cm reached 8.5 h into the storm; worst hour 59 mm (88% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.65 | Mosher Street | New Bedford | 0.34 m of water at peak; over 30 cm for 2.5 h; 30 cm reached 10.5 h into the storm; worst hour 33 mm (64% of the storm); water beside the road 0.27 m above its crest (design freeboard 0.30 m; P 1.00); road sag 0.5 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 32 mm; catchment 6.6 ha) (P 0.66) |
| 5 | 0.59 | Route 6 | Dartmouth | 0.32 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 9.5 h into the storm; worst hour 54 mm (94% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.59 | Route 6 | Dartmouth | 0.32 m of water at peak; over 30 cm for 1.5 h; 30 cm reached 9.5 h into the storm; worst hour 53 mm (92% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.49 | Russells Mills Road | Dartmouth | 0.30 m of water at peak; worst hour 49 mm (81% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.49 | Union Avenue | Westport | 0.30 m of water at peak; worst hour 59 mm (97% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.46 | Purchase Street | New Bedford | 0.29 m of water at peak; worst hour 25 mm (51% of the storm); water beside the road 0.55 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.79); road sag 0.5 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 25 mm; catchment 4.3 ha) (P 0.99) |
| 10 | 0.43 | (unnamed) | Rochester | 0.28 m of water at peak; worst hour 34 mm (91% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.39 | Elm Street | Dartmouth | 0.27 m of water at peak; worst hour 48 mm (80% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.38 | Glen Road | Westport | 0.27 m of water at peak; worst hour 46 mm (99% of the storm); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.41); a culvert within 100 m is overtopped |
| 13 | 0.37 | Chase Road | Dartmouth | 0.27 m of water at peak; worst hour 56 mm (90% of the storm); water beside the road 0.04 m above its crest (design freeboard 0.30 m; P 0.99); a culvert within 100 m is overtopped |
| 14 | 0.37 | Logan Street | New Bedford | 0.27 m of water at peak; worst hour 25 mm (51% of the storm) |
| 15 | 0.37 | Logan Street | New Bedford | 0.27 m of water at peak; worst hour 25 mm (50% of the storm); water beside the road 0.07 m above its crest (design freeboard 0.30 m; P 0.99); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.40); road sag 1.8 m deep (underpass, drains sized for the 50-yr hour, 58 mm; peak hour here 25 mm; catchment 25.2 ha) (P 0.91) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
