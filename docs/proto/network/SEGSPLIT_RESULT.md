# Segment-length check: result (2 Dec 2026)

Method frozen before any number: `SEGSPLIT_PREREG.md` (b910ad105b) with amendment 1 (cd2c04318f, definitions fixed after the first Part 1 run
showed links join segments mid-way; no Part 2 number had been computed). Code `proto/segsplit.py`. Reporting only; nothing live changes.

## One line for a slide
Closing a whole inventory segment overstates lost access only modestly: splitting closed segments at their flooded stretch lowers the
residents losing timely access by 5 % (Sept 2023) and 7 % (Sept 2021), because most of the lost access comes from closures cutting off
routes for people on dry roads, not from the closed segments themselves.

## Part 1. What a segment is (District 3, 44,999 inventory segments in the box) — `segsplit_ends.json`
- Median length 193 m, 90th percentile 989 m.
- **Segments do not always end at intersections.** 21 % of the links between segments touch a segment more than 20 m from its ends
  (a side road joining in the middle); 28 % of segments have at least one such side road, and **78 % of segments longer than 1 km do**.
- At segment ends: 31 % are junctions (2 or more roads meet), 49 % continuations (the road goes on under a new segment, no turn), 21 % dead
  ends or box edges.
- Consequence for the model: the network node is the whole segment, so closing it also cuts every side road that joins it in the middle.

## Part 2. Whole-segment removal vs split at the flooded stretch (storm peak, District runs) — `segsplit_<run>.json`

| | Sept 2023 (calibration storm, 8.0 h) | Sept 2021 (held-out storm, 14.5 h) |
|---|---|---|
| Closed segments / km | 70 / 49.3 km | 252 / 183.9 km |
| Share of closed length inside a flooded stretch | 26 % | 17 % |
| Residents losing timely access, any service: whole → split | 79,962 → 76,231 (−4.7 %) | 340,097 → 314,691 (−7.5 %) |
| Hospital (30 min) | 26,058 → 22,888 | 66,488 → 52,223 |
| Fire (8 min) | 41,307 → 37,005 | 225,705 → 200,688 |
| Police (4 min) | 27,953 → 27,478 | 106,677 → 103,037 |
| Residents living on closed segments who lose access: whole → split | 1,260 → 752 | 9,417 → 5,946 |
| of them on closed segments > 1 km | 159 → 17 | 3,469 → 2,153 |

- **Check:** the whole-removal numbers equal the published cascade at the same frame exactly (any service and each service), so both
  variants use the deployed access rules.
- "Isolated" is also in the JSON files under this check's definition (it counts residents on closed segments); it is not comparable with
  the published cascade's isolated count and is not used here.
- Only a quarter (Sept 2023) and a sixth (Sept 2021) of the closed road length is actually under 30 cm or more of water; the rest of each
  closed segment is dry road between the flooded stretch and a junction.

## Caveats
- The flooded stretch uses the whole-storm peak depth grid and total depth, so stretches are if anything too long; the reduction is a
  lower bound.
- One frame per storm (the one with the most closed segments).
- The split network keeps the model's other rules (facilities snapped to segments, a facility on a closed segment is not a source).
