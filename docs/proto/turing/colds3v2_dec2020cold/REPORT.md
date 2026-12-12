# Road-closure prototype: dec2020cold_proto_colds3v2_dec2020cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2020-12-25T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 2,918 |
| Expected closures (sum of probabilities) | 7.1 |
| Segments with closure probability >= 50% | 0 (0.0 km) |
| Further segments that may close (stream reaches the road crest) | 1 (0.6 km) |
| Culverts overtopped / surcharged | 15 / 0 of 780 |
| Road segments cut off from hospitals | 34 |
| Worst added trip time to a hospital | 17.6 min |
| Heaviest hour of rain | 9.1 mm |
| Flood model run time | 587 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 12% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 0.26 | Ramp-Depot Rd Eb To Rt 395 Nb | Oxford | 0.24 m of water at peak; worst hour 6 mm (12% of the storm); a culvert within 100 m is overtopped |
| 2 | 0.24 | Depot Road | Oxford | 0.23 m of water at peak; worst hour 6 mm (12% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.11 | Route 12 | Oxford | 0.18 m of water at peak; worst hour 8 mm (12% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.09 | Manchaug Road | Sutton | 0.17 m of water at peak; worst hour 6 mm (11% of the storm); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.13); a culvert within 100 m is overtopped |
| 5 | 0.09 | (unnamed) | Southbridge | 0.17 m of water at peak; worst hour 6 mm (12% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.09 | Dresser Hill Road | Southbridge | 0.16 m of water at peak; worst hour 6 mm (12% of the storm); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.34); a culvert within 100 m is overtopped |
| 7 | 0.07 | Mason Road Extension | Dudley | 0.16 m of water at peak; worst hour 8 mm (13% of the storm); water beside the road 0.44 m below its crest (design freeboard 0.30 m; P 0.17); a culvert within 100 m is overtopped |
| 8 | 0.07 | (unnamed) | Southbridge | 0.15 m of water at peak; worst hour 6 mm (12% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.07 | State Street | Oxford | 0.15 m of water at peak; worst hour 7 mm (12% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.07 | (unnamed) | Oxford | 0.15 m of water at peak; worst hour 7 mm (12% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.07 | Route 12 | Dudley | 0.15 m of water at peak; worst hour 8 mm (13% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.06 | (unnamed) | Oxford | 0.15 m of water at peak; worst hour 8 mm (13% of the storm); cut off from hospitals |
| 13 | 0.04 | Freeman Avenue | Webster | 0.12 m of water at peak; worst hour 6 mm (10% of the storm) |
| 14 | 0.03 | Ramp-Depot Rd Wb To Rt 395 Nb | Oxford | 0.12 m of water at peak; worst hour 6 mm (12% of the storm) |
| 15 | 0.03 | Midstate Trail | Douglas | 0.12 m of water at peak; worst hour 7 mm (12% of the storm) |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
