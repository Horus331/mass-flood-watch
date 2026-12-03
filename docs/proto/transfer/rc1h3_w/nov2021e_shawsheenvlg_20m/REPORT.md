# Road-closure prototype: nov2021e_transfer_nov2021e_shawsheenvlg_20m

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2021-11-12T14:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 12,445 |
| Expected closures (sum of probabilities) | 25.1 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 4 (0.4 km) |
| Culverts overtopped / surcharged | 12 / 0 of 1053 |
| Road segments cut off from hospitals | 0 |
| Worst added trip time to a hospital | 0.0 min |
| Heaviest hour of rain | 28.7 mm |
| Flood model run time | 1076 s |


## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.44 | Enmore Street | Andover | 0.28 m of water at peak; worst hour 19 mm (56% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.44 | Enmore Street | Andover | 0.28 m of water at peak; worst hour 19 mm (56% of the storm) |
| 3 | 0.44 | Linwood Street | Andover | 0.28 m of water at peak; worst hour 19 mm (55% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.23 | Sutton Street | Lawrence | 0.23 m of water at peak; worst hour 23 mm (64% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.21 | River Road | Topsfield | 0.22 m of water at peak; worst hour 15 mm (39% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.21 | Fuller Lane | Boxford | 0.22 m of water at peak; worst hour 15 mm (39% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.18 | Curtis Street | Methuen | 0.21 m of water at peak; worst hour 21 mm (68% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.18 | Bicknell Avenue | Methuen | 0.21 m of water at peak; worst hour 21 mm (68% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.16 | Lockwood Lane | Boxford | 0.20 m of water at peak; worst hour 12 mm (36% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.16 | Lockwood Lane | Boxford | 0.20 m of water at peak; worst hour 12 mm (36% of the storm) |
| 11 | 0.16 | Sutton Street | Lawrence | 0.20 m of water at peak; worst hour 23 mm (64% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.13 | Route 125 | North Andover | 0.19 m of water at peak; worst hour 21 mm (59% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.10 | Chippy Lane | Methuen | 0.17 m of water at peak; worst hour 24 mm (66% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.10 | Josephine Avenue | Lawrence | 0.17 m of water at peak; worst hour 25 mm (69% of the storm); water beside the road 0.06 m above its crest (design freeboard 0.30 m; P 0.99) |
| 15 | 0.08 | Pinnacle Street | Tewksbury | 0.16 m of water at peak; worst hour 16 mm (53% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
