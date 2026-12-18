# Peer check: Woodwell's Leominster flood model beside Mass Flood Watch

Literature test 9 of "Model ideas from the literature". A side-by-side reading, not a score: Woodwell's map is a design-storm model, not
a record of flooding, so agreement shows two models see the same places, not that either is right.

## What Woodwell reports (written before any MFW output was compared)

Source: Woodwell Climate Research Center (2025), Climate Risk Assessment, Leominster, MA,
https://www.woodwellclimate.org/wp-content/uploads/2026/01/Woodwell-Climate-Risk-Assessment-Leominster-MA-2025.pdf
(read through a web-page reader on 18 Dec 2026; quotes as returned, some cut where the reader split long sentences).

Setup: LISFLOOD-FP at 3 m, the 24-hour 100-year storm (present day 7.3 in), Musgrave soil infiltration with NLCD impervious share, no
storm drains, results shown above 15 cm.
- p. 10: "All flood model results show flooding above 15 cm (~0.5 ft) as this is an average curb height"

Named places:
1. p. 4: "Pluvial flooding risk exists downstream of Rockwell Pond along Monoosnoc Brook."
2. p. 4: "Flooding around Whitney Field Mall and Commercial Road is also substantial with similar values of up to 3.3 ft (1m)."
3. p. 4: "Commercial Road along Whitney Field Mall was flooded during the September 2023 heavy rainfall event as well."
4. p. 4: "between Highway 12 (Central Street) and Mechanic Street/Leominster Connector." (part of a longer sentence)
5. p. 7: "the intersection of Highway 2 and 12, and the area around the Whitney Field Mall." (part of a longer sentence)
6. p. 3: "just south of the airport along Highway 2 and further south near the Leominster Connector." (part of a longer sentence)

## The comparison (fixed now)

For each named place, list the Leominster road segments within 150 m of it (OpenStreetMap names in the MFW road graph) and say whether
any of them is in MFW's top 3 % for:
- (a) the September 2023 storm, deployed run (inflow_v1 base, per-segment depth from `docs/proto/lit/segpd/`); and
- (b) the 100-year, 24-hour design storm (`design_v1`, the run closest in kind to Woodwell's).
Also list MFW's top-10 Leominster segments in each run that sit near none of Woodwell's places. Report agreements and differences in a
table; nothing in MFW changes because of it.

## Where each place is, for the comparison (fixed 18 Dec 2026, before reading any MFW output for Leominster)

Places are found from road names in the MFW road graph and from the stream crossings list (`docs/network/crossings_all_v2.json`);
"near" means a road point within 150 m.
1. Monoosnoc Brook below Rockwell Pond: main-stem Monoosnoc Brook crossings (not tributaries) east of the pond, whose position is
   42.5272051, -71.7682881 (USGS GNIS via geo.mytopo.com).
2 and 3. Commercial Road (Whitney Field Mall): every Commercial Road segment.
4. Central Street (Route 12) between Mechanic Street and the Leominster Connector: Route 12 segments inside the box spanned by the
   points where Mechanic Street and the Leominster Connector come nearest to Route 12, widened by 150 m.
5. Route 2 and Route 12: the centre of the ramps named "Rt 12 ... Rt 2".
6. Route 2 just south of the airport: Route 2 segments within 1.5 km of Fitchburg Municipal Airport, 42.55417, -71.75889 (Wikipedia).
Top 3 % = the run's own top 3 % of all its road segments, as in the headline.

## Result, part (a): September 2023 storm, deployed run (`proto/lit/woodwell_cmp.py` -> `WOODWELL_CMP.json`)

Top 3 % = 136 of the run's 4,542 road segments.

| Woodwell place | MFW roads within 150 m | in MFW top 3 % | best MFW rank | deepest MFW depth |
|---|---|---|---|---|
| Monoosnoc Brook below Rockwell Pond | 54 | 11 | 2 | 1.29 m |
| Commercial Road / Whitney Field Mall | 54 | 2 | 4 (Commercial Road) | 1.29 m |
| Central St (Rt 12), Mechanic St to Connector | 74 | 10 | 2 | 1.29 m |
| Route 2 and Route 12 | 16 | 5 | 33 | 0.55 m |
| Route 2 south of the airport | 54 | 5 | 33 | 0.55 m |

Every place Woodwell names has MFW roads in the top 3 % for this storm. Woodwell says Commercial Road "was flooded during the
September 2023 heavy rainfall event"; MFW puts Commercial Road 4th of 4,542 roads in that storm. Places 5 and 6 overlap (the Route 2 /
Route 12 interchange is within 1.5 km of the airport). Of MFW's ten top Leominster roads, five are near none of Woodwell's places:
Litchfield Street (1st), Kingman Drive, Route 117 (two segments) and Sack Boulevard. Woodwell's map is a 100-year design storm and
MFW's here is one observed storm, so this shows the two models see the same downtown places, not that either is right.
Part (b), the 100-year design storm, follows when design_v1 is collected.
