# Road-closure prototype: oct2017bcold_proto_colds3v2_oct2017bcold

Flood model: LISFLOOD-FP 8.2 (acceleration (local inertial, Bates et al. 2010) on CPU (OpenMP)), 20 m grid, storm from 2017-10-29T21:00Z.

| Result | Value |
| --- | --- |
| Road segments in the area | 6,630 |
| Expected closures (sum of probabilities) | 61.2 |
| Segments with closure probability >= 50% | 35 (29.5 km) |
| Further segments that may close (stream reaches the road crest) | 38 (23.7 km) |
| Culverts overtopped / surcharged | 106 / 0 of 914 |
| Road segments cut off from hospitals | 324 |
| Worst added trip time to a hospital | 22.7 min |
| Heaviest hour of rain | 14.5 mm |
| Flood model run time | 472 s |

## Checks against what happened

- Storm-day flood reports in the area: 2; water >= 10 cm within 100 m of 50% of them, vs 49% of random points (any day).
- Segments flagged impassable are 0.0x as likely as an average segment to have a report within 200 m.
- MassDOT repeating flood sites in the area: 7; 1 have a segment within 150 m at P >= 0.5 (share of all segments at P >= 0.5: 0.5%).

## Top segments

| # | P(close) | Road | Town | Why |
| --- | --- | --- | --- | --- |
| 1 | 1.00 | (unnamed) | Framingham | 1.84 m of water at peak; over 30 cm for 10.0 h; 30 cm reached 8.5 h into the storm; worst hour 12 mm (17% of the storm); water beside the road 1.57 m above its crest (design freeboard 0.30 m; P 1.00); runoff beside / along the road at 1.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.80); road sag 2.9 m deep (drains sized for the 10-yr hour, 43 mm; peak hour here 12 mm; catchment 15.3 ha) (P 1.00) |
| 2 | 0.99 | (unnamed) | Holliston | 0.53 m of water at peak; over 30 cm for 9.0 h; 30 cm reached 9.5 h into the storm; worst hour 12 mm (16% of the storm); runoff beside / along the road at 0.7 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.21); a culvert within 100 m is overtopped |
| 3 | 0.97 | Fiske Mill Road | Milford | 0.49 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 9.5 h into the storm; worst hour 13 mm (16% of the storm); a culvert within 100 m is overtopped |
| 4 | 0.94 | Middlesex Street | Millis | 0.46 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 12 mm (17% of the storm) |
| 5 | 0.93 | Orchard Street | Millis | 0.45 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 12 mm (16% of the storm) |
| 6 | 0.93 | Route 135 | Natick | 0.45 m of water at peak; over 30 cm for 13.0 h; 30 cm reached 1.5 h into the storm; worst hour 11 mm (17% of the storm); a culvert within 100 m is overtopped |
| 7 | 0.93 | Route 135 | Natick | 0.45 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 11.5 h into the storm; worst hour 11 mm (16% of the storm); runoff beside / along the road at 0.9 m/s: shoulder / edge may wash out (gravel / loam erodes from ~1 m/s; P 0.28); a culvert within 100 m is overtopped |
| 8 | 0.92 | Hopping Brook Road | Holliston | 0.44 m of water at peak; over 30 cm for 8.5 h; 30 cm reached 10.0 h into the storm; worst hour 12 mm (16% of the storm); a culvert within 100 m is overtopped |
| 9 | 0.90 | (unnamed) | Hopedale | 0.43 m of water at peak; over 30 cm for 7.0 h; 30 cm reached 11.5 h into the storm; worst hour 12 mm (15% of the storm); water beside the road 0.07 m below its crest (design freeboard 0.30 m; P 0.94); a culvert within 100 m is overtopped |
| 10 | 0.88 | Lowland Street | Holliston | 0.41 m of water at peak; over 30 cm for 5.5 h; 30 cm reached 11.5 h into the storm; worst hour 11 mm (15% of the storm); a culvert within 100 m is overtopped |
| 11 | 0.85 | Bridge Street | Southborough | 0.41 m of water at peak; over 30 cm for 9.5 h; 30 cm reached 9.0 h into the storm; worst hour 12 mm (17% of the storm); a culvert within 100 m is overtopped |
| 12 | 0.85 | Pond Street | Milford | 0.41 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 13 mm (16% of the storm); water beside the road 0.35 m below its crest (design freeboard 0.30 m; P 0.38); a culvert within 100 m is overtopped |
| 13 | 0.82 | (unnamed) | Holliston | 0.39 m of water at peak; over 30 cm for 5.0 h; 30 cm reached 11.0 h into the storm; worst hour 12 mm (16% of the storm); a culvert within 100 m is overtopped |
| 14 | 0.82 | Village Street | Medway | 0.39 m of water at peak; over 30 cm for 7.5 h; 30 cm reached 11.0 h into the storm; worst hour 12 mm (16% of the storm) |
| 15 | 0.81 | Fisher Street | Holliston | 0.39 m of water at peak; over 30 cm for 6.0 h; 30 cm reached 12.5 h into the storm; worst hour 12 mm (16% of the storm); culvert (Hopping Brook): headwater 1.46 m vs road crest 2.22 m, 8.6 m3/s |

Closure probability (depth): Phi((peak depth - 0.30) / 0.10), physics prior v0. A physics prior from published thresholds, not calibrated on observed closures.
