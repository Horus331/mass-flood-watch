# Road-closure prototype: ev20150531_proto_aqueduct1_c2

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on GPU (cuda)), 20 m grid, storm from 2015-05-31T07:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 4,460 |
| Expected closures (sum of probabilities) | 33.3 |
| Segments with closure probability >= 50% | 27 (22.1 km) |
| Further segments that may close (stream reaches the road crest) | 12 (11.6 km) |
| Culverts overtopped / surcharged | 33 / 2 of 1011 |
| Road segments cut off from hospitals | 69 |
| Worst added trip time to a hospital | 11.5 min |
| Heaviest hour of rain | 0.0 mm |
| Flood model run time | 103 s |

## Checks against what happened

- Storm-day flood reports in the area: 0; water >= 10 cm within 100 m of 0% of them, vs 15% of random points (any day).
- MassDOT repeating flood sites in the area: 2; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.6%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | Route 117 | Lancaster | 0.72 m of water at peak; over 30 cm for 20.8 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm) |
| 2 | 1.00 | Boundary Street | Marlborough | 0.79 m of water at peak; over 30 cm for 3.9 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.19); a culvert within 100 m is overtopped |
| 3 | 1.00 | Water Street | Clinton | 0.59 m of water at peak; over 30 cm for 4.5 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm) |
| 4 | 1.00 | (unnamed) | Clinton | 0.59 m of water at peak; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 5 | 1.00 | Route 62 | Berlin | 0.57 m of water at peak; over 30 cm for 0.3 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); runoff beside / along the road at 1.3 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.72); culvert (Unnamed Tributary): headwater 4.84 m vs road crest 1.52 m, 9.0 m3/s |
| 6 | 0.99 | (unnamed) | Berlin | 0.52 m of water at peak; over 30 cm for 0.4 h; 30 cm reached 0.3 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 0.42 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.56) |
| 7 | 0.99 | Crosby Road | Berlin | 0.52 m of water at peak; worst hour 0 mm (0% of the storm); water beside the road 2.50 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.12); a culvert within 100 m is overtopped |
| 8 | 0.98 | Route 62 | Berlin | 0.51 m of water at peak; over 30 cm for 0.4 h; 30 cm reached 0.3 h into the storm; worst hour 0 mm (0% of the storm); runoff beside / along the road at 1.1 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.56) |
| 9 | 0.97 | (unnamed) | Berlin | 0.50 m of water at peak; worst hour 0 mm (0% of the storm); water beside the road 0.12 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 10 | 0.97 | Barnes Hill Road | Berlin | 0.49 m of water at peak; over 30 cm for 0.2 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 0.80 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |
| 11 | 0.95 | Hudson Street | Northborough | 0.46 m of water at peak; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.92 | South Street | Berlin | 0.44 m of water at peak; over 30 cm for 3.6 h; 30 cm reached 0.8 h into the storm; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.92 | South Street | Berlin | 0.44 m of water at peak; over 30 cm for 3.4 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 4.41 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.63); a culvert within 100 m is overtopped |
| 14 | 0.89 | Hudson Street | Northborough | 0.42 m of water at peak; over 30 cm for 0.2 h; 30 cm reached 0.2 h into the storm; worst hour 0 mm (0% of the storm); a culvert within 100 m is overtopped |
| 15 | 0.89 | Ramp-Solomon Pond Rd To Rt 290 Eb | Northborough | 0.42 m of water at peak; over 30 cm for 0.5 h; 30 cm reached 0.1 h into the storm; worst hour 0 mm (0% of the storm); water beside the road 0.53 m above its crest (design freeboard 0.30 m; P 1.00); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
