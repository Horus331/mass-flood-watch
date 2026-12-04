# Road-closure prototype: sep2022e_transfer_sep2022e_woburn_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2022-09-05T01:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 19,468 |
| Expected closures (sum of probabilities) | 41.0 |
| Segments with closure probability >= 50% | 9 (1.6 km) |
| Further segments that may close (stream reaches the road crest) | 15 (5.7 km) |
| Culverts overtopped / surcharged | 25 / 0 of 706 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 38.6 mm |
| Flood model run time | 767 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Anna Road | Woburn | 0.94 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 24 mm (43% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.90 | Lexington Street | Woburn | 0.43 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 9.0 h into the storm; worst hour 31 mm (55% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.70 | Mill Street | Reading | 0.35 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 35 mm (57% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.70 | Mill Street | Reading | 0.35 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 35 mm (57% of the storm) |
| 5 | 0.59 | Old Cambridge Road | Woburn | 0.32 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 9.5 h into the storm; worst hour 28 mm (51% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.58 | Ramp-US 3 | Burlington | 0.32 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 12.0 h into the storm; worst hour 15 mm (40% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.58 | Ramp | Burlington | 0.32 m of water at peak; over 30 cm for 4.0 h; 30 cm reached 12.0 h into the storm; worst hour 15 mm (40% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.52 | Sylvester Avenue | Winchester | 0.31 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 14.5 h into the storm; worst hour 29 mm (69% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.50 | Sylvester Avenue | Winchester | 0.30 m of water at peak; worst hour 30 mm (69% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.24 | Highland Avenue | Winchester | 0.23 m of water at peak; worst hour 12 mm (53% of the storm) |
| 11 | 0.21 | Presidential Way | Woburn | 0.22 m of water at peak; worst hour 32 mm (51% of the storm) |
| 12 | 0.21 | Presidential Way | Woburn | 0.22 m of water at peak; worst hour 31 mm (50% of the storm) |
| 13 | 0.21 | (unnamed) | Woburn | 0.22 m of water at peak; worst hour 31 mm (50% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.21 | Ramp | Woburn | 0.22 m of water at peak; worst hour 31 mm (51% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.21 | Ramp | Woburn | 0.22 m of water at peak; worst hour 32 mm (52% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
