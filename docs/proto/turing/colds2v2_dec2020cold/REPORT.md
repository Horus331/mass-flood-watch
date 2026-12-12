# Road-closure prototype: dec2020cold_proto_colds2v2_dec2020cold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2020-12-25T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 2,918 |
| Expected closures (sum of probabilities) | 30.9 |
| Segments with closure probability >= 50% | 17 (13.2 km) |
| Further segments that may close (stream reaches the road crest) | 11 (7.5 km) |
| Culverts overtopped / surcharged | 64 / 0 of 780 |
| Road segments cut off from hospitals | 96 |
| Worst added trip time to a hospital | 19.0 min |
| Heaviest hour of rain | 9.1 mm |
| Flood model run time | 713 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 34% of random points (any day).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Oxford | 0.73 m of water at peak; over 30 cm for 6.5 h; 30 cm reached 12.0 h into the storm; worst hour 9 mm (14% of the storm); water beside the road 0.03 m above its crest (design freeboard 0.30 m; P 0.99); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.36); road sag 1.8 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 9 mm; catchment 475.3 ha) (P 0.36); a culvert within 100 m is overtopped |
| 2 | 1.00 | (unnamed) | Oxford | 0.60 m of water at peak; over 30 cm for 11.0 h; 30 cm reached 7.5 h into the storm; worst hour 8 mm (13% of the storm); a culvert within 100 m is overtopped |
| 3 | 0.97 | Route 12 | Dudley | 0.49 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 8 mm (13% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.97 | Route 12 | Oxford | 0.48 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 8 mm (12% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.93 | (unnamed) | Southbridge | 0.44 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 6 mm (12% of the storm); a culvert within 100 m is overtopped |
| 6 | 0.92 | Dresser Hill Road | Southbridge | 0.44 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 5.5 h into the storm; worst hour 6 mm (12% of the storm); water beside the road 0.26 m below its crest (design freeboard 0.30 m; P 0.62); fast water: depth x speed 0.56 m2/s (small cars unstable from 0.3); runoff beside / along the road at 1.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.81); a culvert within 100 m is overtopped |
| 7 | 0.92 | State Street | Oxford | 0.44 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 7.0 h into the storm; worst hour 7 mm (12% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.89 | (unnamed) | Southbridge | 0.42 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 5.5 h into the storm; worst hour 6 mm (12% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.76 | Ramp-Depot Rd Eb To Rt 395 Nb | Oxford | 0.37 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 6.5 h into the storm; worst hour 6 mm (12% of the storm); a culvert within 100 m is overtopped |
| 10 | 0.76 | Depot Road | Oxford | 0.37 m of water at peak; over 30 cm for 12.0 h; 30 cm reached 6.5 h into the storm; worst hour 6 mm (12% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.66 | Manchaug Road | Sutton | 0.34 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 6.5 h into the storm; worst hour 6 mm (11% of the storm); runoff beside / along the road at 0.8 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.25); a culvert within 100 m is overtopped |
| 12 | 0.65 | (unnamed) | Webster | 0.34 m of water at peak; over 30 cm for 2.0 h; 30 cm reached 16.5 h into the storm; worst hour 8 mm (13% of the storm); water beside the road 0.05 m above its crest (design freeboard 0.30 m; P 0.99); runoff beside / along the road at 0.5 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.10) |
| 13 | 0.61 | Midstate Trail | Douglas | 0.33 m of water at peak; over 30 cm for 11.5 h; 30 cm reached 6.0 h into the storm; worst hour 7 mm (12% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21); a culvert within 100 m is overtopped |
| 14 | 0.59 | Sandersdale Road | Charlton | 0.32 m of water at peak; over 30 cm for 12.5 h; 30 cm reached 6.0 h into the storm; worst hour 7 mm (13% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.55 | (unnamed) | Oxford | 0.31 m of water at peak; over 30 cm for 1.0 h; 30 cm reached 17.5 h into the storm; worst hour 9 mm (13% of the storm); water beside the road 0.19 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.46); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
