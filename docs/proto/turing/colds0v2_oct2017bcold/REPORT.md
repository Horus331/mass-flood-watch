# Road-closure prototype: oct2017bcold_proto_colds0v2_oct2017bcold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2017-10-29T21:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 6,630 |
| Expected closures (sum of probabilities) | 24.0 |
| Segments with closure probability >= 50% | 3 (2.7 km) |
| Further segments that may close (stream reaches the road crest) | 12 (8.0 km) |
| Culverts overtopped / surcharged | 32 / 0 of 914 |
| Road segments cut off from hospitals | 211 |
| Worst added trip time to a hospital | 14.7 min |
| Heaviest hour of rain | 14.5 mm |
| Flood model run time | 745 s |

## Checks against what happened

- Storm-day flood reports in the area: 2; water >= 10 cm within 100 m of 0% of them, vs 20% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 7; 0 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.0%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 1.39 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 12 mm (17% of the storm); water beside the road 1.13 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.41); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 0.72 | (unnamed) | Holliston | 0.36 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 12 mm (16% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.14) |
| 3 | 0.68 | Fiske Mill Road | Milford | 0.35 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 10.5 h into the storm; worst hour 13 mm (16% of the storm) |
| 4 | 0.46 | Hopping Brook Road | Holliston | 0.29 m of water at peak; worst hour 12 mm (16% of the storm); a culvert within 100 m is overtopped |
| 5 | 0.45 | Route 135 | Natick | 0.29 m of water at peak; worst hour 11 mm (16% of the storm); runoff beside / along the road at 0.6 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.20); a culvert within 100 m is overtopped |
| 6 | 0.36 | Route 135 | Natick | 0.26 m of water at peak; worst hour 11 mm (17% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.27 | (unnamed) | Hopedale | 0.24 m of water at peak; worst hour 12 mm (15% of the storm); a culvert within 100 m is overtopped |
| 8 | 0.22 | Middlesex Street | Millis | 0.22 m of water at peak; worst hour 12 mm (17% of the storm) |
| 9 | 0.22 | Orchard Street | Millis | 0.22 m of water at peak; worst hour 12 mm (16% of the storm) |
| 10 | 0.22 | Silver Hill Road | Milford | 0.22 m of water at peak; worst hour 12 mm (16% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.21 | (unnamed) | Holliston | 0.22 m of water at peak; worst hour 12 mm (16% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.21 | Dilla Street | Milford | 0.22 m of water at peak; worst hour 12 mm (16% of the storm); a culvert within 100 m is overtopped |
| 13 | 0.20 | Pinewood Road | Milford | 0.22 m of water at peak; worst hour 12 mm (16% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.20 | Courtland Street | Holliston | 0.22 m of water at peak; worst hour 12 mm (16% of the storm); water beside the road 0.27 m below its crest (design freeboard 0.30 m; P 0.58); a culvert within 100 m is overtopped |
| 15 | 0.20 | Pond Street | Milford | 0.22 m of water at peak; worst hour 13 mm (16% of the storm); a culvert within 100 m is overtopped |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
