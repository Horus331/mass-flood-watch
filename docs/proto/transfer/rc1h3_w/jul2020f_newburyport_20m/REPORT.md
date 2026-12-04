# Road-closure prototype: jul2020f_transfer_jul2020f_newburyport_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2020-07-23T12:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 4,788 |
| Expected closures (sum of probabilities) | 8.6 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 0 (0.0 km) |
| Culverts overtopped / surcharged | 5 / 0 of 453 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 30.7 mm |
| Flood model run time | 1146 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.20 | Glen Street | Rowley | 0.22 m of water at peak; worst hour 17 mm (55% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.18 | Glen Street | Rowley | 0.21 m of water at peak; worst hour 17 mm (55% of the storm) |
| 3 | 0.18 | Glen Street | Rowley | 0.21 m of water at peak; worst hour 17 mm (55% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.13 | Route 1 | Rowley | 0.19 m of water at peak; worst hour 16 mm (54% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.10 | Scotland Road | Newbury | 0.17 m of water at peak; worst hour 26 mm (55% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.08 | Boston Road | Newbury | 0.16 m of water at peak; worst hour 26 mm (50% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.07 | Larkin Road | Newbury | 0.15 m of water at peak; worst hour 28 mm (59% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.05 | Indian Hill Street | West Newbury | 0.14 m of water at peak; worst hour 25 mm (54% of the storm) |
| 9 | 0.04 | Green Street | Newbury | 0.13 m of water at peak; worst hour 26 mm (50% of the storm) |
| 10 | 0.04 | Malcolm Hoyt Road | Newburyport | 0.12 m of water at peak; worst hour 26 mm (58% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.10) |
| 11 | 0.04 | Malcolm Hoyt Road | Newburyport | 0.12 m of water at peak; worst hour 26 mm (57% of the storm) |
| 12 | 0.03 | School Street | Newbury | 0.12 m of water at peak; worst hour 24 mm (56% of the storm) |
| 13 | 0.03 | Meadowview Road | Georgetown | 0.11 m of water at peak; worst hour 30 mm (56% of the storm) |
| 14 | 0.03 | School Street | Rowley | 0.11 m of water at peak; worst hour 13 mm (51% of the storm) |
| 15 | 0.03 | Orchard Street | Newbury | 0.10 m of water at peak; worst hour 27 mm (57% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
