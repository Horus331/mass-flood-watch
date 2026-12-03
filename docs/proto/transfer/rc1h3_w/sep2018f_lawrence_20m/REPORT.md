# Road-closure prototype: sep2018f_transfer_sep2018f_lawrence_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2018-09-18T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 11,886 |
| Expected closures (sum of probabilities) | 38.4 |
| Segments with closure probability >= 50% | 4 (0.8 km) |
| Further segments that may close (stream reaches the road crest) | 18 (3.0 km) |
| Culverts overtopped / surcharged | 42 / 1 of 1019 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 30.3 mm |
| Flood model run time | 1459 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.98 | Enmore Street | Andover | 0.50 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 16 mm (27% of the storm) |
| 2 | 0.98 | Linwood Street | Andover | 0.50 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 16 mm (27% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.98 | Enmore Street | Andover | 0.50 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 16 mm (28% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.53 | Whittier Court | Andover | 0.31 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 9.0 h into the storm; worst hour 18 mm (30% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.41 | Route 125 | North Andover | 0.28 m of water at peak; worst hour 16 mm (27% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.36 | River Road | Topsfield | 0.27 m of water at peak; worst hour 25 mm (42% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.36 | Fuller Lane | Boxford | 0.26 m of water at peak; worst hour 25 mm (41% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.34 | Curtis Street | Methuen | 0.26 m of water at peak; worst hour 15 mm (25% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.34 | Bicknell Avenue | Methuen | 0.26 m of water at peak; worst hour 15 mm (25% of the storm); water beside the road 0.44 m below its crest (design freeboard 0.30 m; P 0.17); a culvert within 100 m is overtopped |
| 10 | 0.32 | Boston Street | Peabody | 0.25 m of water at peak; worst hour 23 mm (46% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.32 | Boston Street | Peabody | 0.25 m of water at peak; worst hour 23 mm (46% of the storm) |
| 12 | 0.28 | Lockwood Lane | Boxford | 0.24 m of water at peak; worst hour 21 mm (36% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.28 | Lockwood Lane | Boxford | 0.24 m of water at peak; worst hour 21 mm (36% of the storm) |
| 14 | 0.28 | Winter Street | Georgetown | 0.24 m of water at peak; worst hour 20 mm (30% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.28 | Winter Street | Georgetown | 0.24 m of water at peak; worst hour 20 mm (30% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
