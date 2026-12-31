# How much of District 3 has mapped storm drains (first count 14 Dec 2026, updated 25 Dec 2026)

## 31 Dec 2026: Townsend and Clinton from the planning commission's map server (this is the newest; where it differs from the parts below, use this one)
**Near a mapped pipe: 53.2 % of road length (22 % on the morning of 25 Dec), 30.1 % by the length that really lies along one. Near a catch basin: 61.5 %. Whole-town pipe maps: 44 of the 77 District 3 towns.**
**Neither layer is in this repository.** The viewer opens after its terms are accepted (the user did so on 31 Dec), and they give no permission to republish, so both are kept privately and only the shares counted from them are here.
`pipes_coverage.py` reads the private copy when `PIPES_PRIVATE` points to it; without it the counts come out lower (Clinton from its 2018 plan drawing, Townsend as before).
- **Townsend** (surveyed 2016): 1,090 pipes, 23.7 km, size filled on 1,088, material on almost all; 896 catch basins and inlets, 153 manholes, 153 outfalls, 238 culverts, 70 swales. No inverts.
  `Unknown` = Yes on 232 pipes: the service does not say what is unknown, so treat those pipes with care.
- **Clinton**: 2,038 pipes, 52.9 km, size on 97 %, material and some build years. No inverts. The 2018 plan drawing in `data/drainage/clinton/` stays as the public version; its basins agree with the private layer to 1.3 m (median).
Checks against the state's own inlets, median distance where one lies within 30 m: Townsend 1.6 m, Clinton 2.6 m.
Culverts and swales are no longer counted as pipes in `pipes_coverage.py` for these two towns (Townsend's swale layer, Clinton's `CULVERT` = Y).

## 26 Dec 2026: third search
**Near a mapped pipe: 52.6 % of road length (50.1 % on 25 Dec). Near a catch basin: 61.0 % (59.0 %). Whole-town pipe maps: 43 of the 77 District 3 towns (35 on 25 Dec).**
**Read this share with care: it counts a whole road segment once any part of it lies within 30 m of a pipe. By the length that really lies within 30 m it is 29.9 %**
(`along_pipe` in `PIPE_COVERAGE.json`). In the best mapped cities that stricter share is about 70 %, so 100 % is not the ceiling to expect.

How: `proto/pipes_bulk.py` read the towns' own sites and the EPA and MassDEP permit files and kept only page numbers and counts (`docs/proto/drains/bulk/`):
17,896 documents, about 435,000 pages. Pages that looked like drain maps were opened and placed with `proto/pipes_pdf_register.py`.

New whole-town maps, geometry only, **no sizes**:
- **Sudbury** (June 2023 map in the 2023 stormwater program plan): 2,111 pipe pieces, 92.7 km (the town reports over 50 miles), 3,159 basins.
- **Ayer** (November 2020 systemwide map): 1,677 pieces, 44.3 km, 1,306 basins, private ones included.
- **Boylston** (January 2026 map in the 2026 program): 675 pieces, 17.0 km, 546 basins.
- **Blackstone** (2022 map in the 2024 plan): 188 pieces, only 12.3 km for 608 basins, so many of its pipes are not on the map yet.
- **Sterling**: the town's drain lines appear on a public hydrography map of the Nashua basin that states no licence. The lines are NOT copied here; only which
  roads have one near is kept (`PIPE_NASHUA.json`, `near_segments`). The same map also adds roads in Westminster (still counted as part mapped).
- **Recount, no new data**: Holden, Princeton and West Boylston. The state DCR Wachusett survey held since 14 Dec covers 89 to 94 % of their roads.
  DCR's "Estimated Stormwater Flowline" and "Stormwater Ditch" lines are no longer counted as pipes.
- Pieces only: Southbridge (five sites, 3.3 km), Dudley (two study areas, 1.6 km).

Checks: median distance from the state's own inlets (MassDOT) to the nearest basin on the new maps, where one lies within 30 m: Ayer 2.2 m, Blackstone 4.3, Sudbury 4.5,
Boylston 7.1 (Bellingham, placed on 25 Dec: 4.3).

Sizes: `PIPE_STREET_SIZES.json`, 328 drain runs with size and length read off published street plans in ten towns. These are DESIGNS, not surveys, and are not in the layers.
Charlton: 74 outfalls with position, 56 with pipe size (`data/drainage/charlton/pdf_outfall_sizes.geojson`).

Not taken: Shrewsbury's site refuses automated readers. Townsend's whole map and Clinton's sizes are on the planning commission's viewer behind "I agree to the above terms".
Wayland's drain pipes are marked staff only. EPA's site refused 905 of the older annual reports. Nothing was estimated.


Looked at last, for a later version: Westminster's November 2021 map (`pdf_maps/westminster_22_p197`) has the same 434 pipe pieces as the one held and more catch basins; not placed yet.
Merge this branch by squash. The rebuild's first version is frozen, so these layers are for its second version.

## 25 Dec 2026, fourth update: second, deeper search (this is the newest; where it differs from the parts below, use this one)
**Near a mapped pipe: 50 % of road length (22 % on the morning of 25 Dec). Near a catch basin: 59 % (21 %). Towns at least half mapped: 41 of 101.**
Of the 77 District 3 towns, 22 have a full GIS pipe map and 13 more have a whole-town pipe map read from a public plan, without sizes (Uxbridge has some).
42 have no whole-town pipe map.

New layers:
- **MassDOT Stormwater Asset Database** (`massdot_roads/`, public domain): drains on state roads. 15,502 pipes among 18,582 conveyances, about 90 % with a
  size; 51,165 inlets; 46,263 manholes (keep `Utility` = Drainage); 8,850 outfalls. Coverage of state roads is not complete.
- **Grafton** (4,140 pipes, size on 78 %, no inverts) and **Maynard** (1,839 pipes, size on 94 %): found inside the towns' public web maps.
- **Devens** (3,571 lines; parts of Ayer, Harvard and Shirley). Lines marked abandoned, removed or proposed are left out of the coverage.
- **Uxbridge** (`proto/pipes_uxbridge.py`): the town's 2018 drain atlas, 102 sheets at about 1 in = 262 ft. 2,705 pipe pieces, 40 km, 275 with size and
  material (`diam_in`, `material`), 1,591 catch basins with the town's numbers (the town counted 1,673), 272 manholes.
- **Pipes and basins from plans**: Natick, Franklin, Milford, Hopkinton, Westminster (part), Oxford (12 sheets), Medway (35 sheets, two memos).
- **Read by colour from map pictures** (`proto/pipes_pdf_raster.py`): Upton and Rutland (pipes, basins), Holliston (basins). Symbols that hide each other are
  counted once, so basin counts are low (Holliston 705 of about 2,390 reported).
- Leicester's basins now come from a 2022 report in place of the older sheet.

Checks:
- Two independent Oxford maps (2008, placed by roads; 2024, placed by stored corners) put the same basins 2.3 m apart (median).
- `proto/pipes_check_massdot.py` compares basins with MassDOT's own inlets: 41 to 95 % within 5 m in 17 of 21 towns, 1 to 3 % by chance.
  **Weak: Hopkinton 33 %, Holliston 23 %, Westminster 16 %, Upton 4 %.** Harvard was off by a constant 17 m and was moved by it.
- Uxbridge basins lie 2.2 m (median) from the MassDOT inlets they match.

Looked at and not used: Sudbury's public viewer shows every drain with flow direction but is "all rights reserved" and view only; Oxford's open copies of
unnamed origin (the town's own published plan is used instead); the Charles River Flood Model's trunk drains (no licence given); Shrewsbury's site
refuses automated readers; reports of Wayland, Auburn, Southbridge and Groton hold no drain map; Northbridge's 2018 sheet and Sterling's 2003 sheet
are grey scans.

## 25 Dec 2026, third update: open GIS layers found by searching every public map server
`proto/pipes_discover.py` listed all public ArcGIS services over District 3 (`PIPE_DISCOVERY.json`, `PIPE_DISCOVERY_SERVERS.json`); publisher and terms of
each are in `PIPE_SOURCES.json`. No terms forbid use. Staff names and free-text notes were not kept.

- Worcester: 28,879 drain lines, 790 km. Width on 73 % of them, upstream invert on 44 %, downstream on 49 %.
- Littleton: 3,047 mains, diameter on 78 %. Medfield: 3,604 lines, diameter on 93 %, no catch basins. Southborough: 1,816 pipes, size on 70 % of its lines.
- Millis: 1,490 pipes, diameter on 39 %. Hudson: 5,147 pipes, size on 8 %. Millbury: 2,262 pipes, almost no sizes, upstream invert on 36 %.
- Maynard: 1,613 inlets, manholes and outfalls, no pipes. Shrewsbury: the UMass Chan campus only.
- Left alone though readable: Oxford, Medway and Wayland. Those towns keep their own drain map closed, and the open copies do not name a publisher. They
  are requests, not downloads.
- **Near a mapped pipe: 22.0 % of road length on the morning of 25 Dec, 37.1 % now. Near a catch basin: 21.4 % before, 35.7 % now. Towns at least half
  mapped: 17 before, 30 now.** Full GIS pipe maps held: 20 of the 77 District 3 towns.
- Worcester's city map server no longer answers and Natick's is closed.

## 25 Dec 2026, second update: pipes read from public PDF maps
Fifteen towns publish a drainage map as a PDF whose lines and symbols are still drawn objects, not a picture. They were read and placed on the
ground by `proto/pipes_pdf_register.py` (dumps in `pdf_maps/`, checks per town in `PIPE_PDF_CHECK.json`, source in each `provenance_pdf.json`).

- Pipes and catch basins kept: Acton, Bellingham, Charlton (part), Clinton, Douglas (part), Hopedale, Lunenburg.
- Catch basins only: Boxborough, Groton, Harvard, Leicester, Oxford (2008), Sutton.
- **Test against real GIS:** Littleton and Southborough have both a PDF and their own GIS layer. PDF pipes lie 1.1 and 1.4 m from the GIS pipes (median;
  90 % within 2.4 m), PDF catch basins 2.5 and 1.5 m. The GIS layers are used for these two towns and the PDF versions were dropped.
- Roads left out of the fit land 2.5 to 2.9 m from the model's roads (median) in 10 towns, 4.3 m in Groton (10 % of its road lines do not match) and
  6.1 m in Leicester. Acton, Hopedale and Southborough were placed by the corner coordinates stored in the PDF.
- Boxborough's map shows 1,665 basins while its EPA report says 590: treat with care.
- These maps give positions only: no pipe size, material, slope or invert. Dates run from 2008 (Oxford) to 2023 (Harvard, Hopedale).

## 25 Dec 2026, first update: search of the 38 towns not checked on 14 Dec
Web search and town pages only. No anonymous public pipe layer was found in any of them.
- Behind a password (Central MA Regional Stormwater Coalition viewer): Charlton, Dudley, Hopedale, Oxford, Paxton, Rutland, Southborough, Uxbridge,
  West Boylston. Getting the GIS files is a data request.
- Viewer checked in a browser on 25 Dec: Medway is private, Maynard's map is gone, Sudbury shows pictures only. Wayland gives files after a signed
  release form.
- A drainage estimate learned from the 13 mapped towns did not pass its test (`DRAIN_EST2.md`).

## Now

Roads in the model: 18073 km in 101 towns (District 3 and the edges of its boxes). Towns with at least half their road length near a mapped pipe: 46.

- Road length within 30 m of a mapped pipe: **53.2%**
- Road length within 30 m of a mapped catch basin: **61.5%**

Bar for wiring pipes into the model (set before any pipe test): 50 % of District 3 road length near a pipe, and 50 % in every held-out storm box. Met: **no**.

## Held-out storm boxes

| box | road km | near pipe | near catch basin |
| --- | --- | --- | --- |
| aug2018b_holden | 1467 | 70% | 52% |
| aug2019_oxford | 1861 | 54% | 74% |
| aug2020b_worcester | 2491 | 62% | 75% |
| aug2023_metrowest | 2145 | 66% | 65% |
| aug2023b_millbury | 2271 | 59% | 76% |
| aug2026_leominster | 1425 | 75% | 65% |
| jul2019_spencer | 1854 | 51% | 70% |
| jul2021_worcester | 1889 | 55% | 73% |
| jul2021b_worcester | 2415 | 66% | 73% |
| jul2023_worcester | 1949 | 59% | 66% |
| jul2023b_worcester | 2068 | 74% | 70% |
| jul2023c_fitchburg | 1414 | 67% | 68% |
| jul2023d_hubbardston | 659 | 29% | 35% |
| jun2020_northbridge | 1391 | 73% | 79% |
| jun2020b_gardner | 923 | 40% | 46% |
| may2018_shrewsbury | 2631 | 72% | 74% |
| sep2018_fitchburg | 1106 | 53% | 53% |
| sep2018b_gardner | 801 | 38% | 44% |
| sep2018m_milford | 1679 | 64% | 75% |
| sep2018w_shrewsbury | 2012 | 67% | 76% |
| sep2019_northbridge | 1571 | 58% | 69% |
| sep2021_worcester | 2179 | 67% | 71% |
| sep2022_webster | 823 | 38% | 52% |

## Towns with drain data

| town | road km | near pipe | near catch basin |
| --- | --- | --- | --- |
| Acton | 287 | 87% | 86% |
| Ashburnham | 217 | 1% | 12% |
| Ashby | 114 | 0% | 30% |
| Ashland | 181 | 86% | 88% |
| Auburn | 264 | 18% | 41% |
| Ayer | 119 | 80% | 81% |
| Barre | 61 | 0% | 25% |
| Bellingham | 229 | 82% | 84% |
| Berlin | 111 | 4% | 27% |
| Blackstone | 118 | 50% | 69% |
| Bolton | 151 | 0% | 29% |
| Boxborough | 98 | 2% | 85% |
| Boylston | 126 | 67% | 64% |
| Brimfield | 38 | 38% | 53% |
| Brookfield | 84 | 1% | 29% |
| Carlisle | 24 | 0% | 12% |
| Charlton | 327 | 37% | 55% |
| Chelmsford | 141 | 6% | 46% |
| Clinton | 122 | 77% | 81% |
| Concord | 88 | 3% | 22% |
| Douglas | 212 | 16% | 25% |
| Dudley | 183 | 5% | 20% |
| Dunstable | 90 | 0% | 29% |
| East Brookfield | 62 | 2% | 34% |
| Fitchburg | 395 | 80% | 81% |
| Framingham | 545 | 96% | 31% |
| Franklin | 365 | 93% | 95% |
| Gardner | 252 | 79% | 84% |
| Grafton | 248 | 84% | 85% |
| Groton | 264 | 1% | 52% |
| Harvard | 243 | 25% | 77% |
| Holden | 284 | 75% | 28% |
| Holliston | 193 | 1% | 73% |
| Hopedale | 64 | 86% | 91% |
| Hopkinton | 313 | 60% | 77% |
| Hubbardston | 199 | 0% | 15% |
| Hudson | 214 | 89% | 89% |
| Lancaster | 219 | 4% | 34% |
| Leicester | 185 | 5% | 78% |
| Leominster | 395 | 90% | 87% |
| Lincoln | 23 | 0% | 44% |
| Littleton | 213 | 66% | 88% |
| Lunenburg | 199 | 72% | 66% |
| Marlborough | 390 | 94% | 94% |
| Maynard | 105 | 84% | 85% |
| Medfield | 161 | 92% | 22% |
| Medway | 163 | 58% | 60% |
| Mendon | 114 | 86% | 87% |
| Milford | 268 | 82% | 89% |
| Millbury | 210 | 80% | 86% |
| Millis | 117 | 78% | 80% |
| Millville | 52 | 2% | 14% |
| Natick | 325 | 89% | 88% |
| New Braintree | 41 | 0% | 27% |
| Norfolk | 57 | 6% | 8% |
| North Brookfield | 134 | 0% | 11% |
| Northborough | 223 | 85% | 87% |
| Northbridge | 188 | 2% | 15% |
| Oakham | 103 | 0% | 11% |
| Oxford | 255 | 71% | 80% |
| Paxton | 89 | 23% | 42% |
| Pepperell | 210 | 67% | 68% |
| Princeton | 166 | 74% | 19% |
| Rutland | 221 | 32% | 50% |
| Sherborn | 114 | 4% | 24% |
| Shirley | 128 | 8% | 27% |
| Shrewsbury | 384 | 24% | 35% |
| Southborough | 203 | 64% | 81% |
| Southbridge | 173 | 8% | 25% |
| Spencer | 235 | 1% | 23% |
| Sterling | 248 | 70% | 38% |
| Stow | 140 | 1% | 19% |
| Sturbridge | 316 | 73% | 78% |
| Sudbury | 293 | 74% | 85% |
| Sutton | 242 | 0% | 80% |
| Templeton | 80 | 19% | 52% |
| Townsend | 188 | 59% | 68% |
| Tyngsborough | 85 | 2% | 34% |
| Upton | 162 | 46% | 59% |
| Uxbridge | 304 | 59% | 67% |
| Walpole | 29 | 6% | 20% |
| Warren | 14 | 0% | 7% |
| Wayland | 204 | 5% | 31% |
| Webster | 193 | 75% | 85% |
| Wellesley | 58 | 53% | 61% |
| West Boylston | 140 | 84% | 42% |
| West Brookfield | 27 | 0% | 28% |
| Westborough | 280 | 74% | 91% |
| Westford | 392 | 72% | 83% |
| Westminster | 242 | 41% | 41% |
| Weston | 67 | 32% | 41% |
| Winchendon | 29 | 5% | 29% |
| Worcester | 1091 | 93% | 94% |
| Wrentham | 61 | 1% | 43% |

Made by `proto/pipes_coverage.py` from `data/drainage/*` (public town layers, provenance.json in each folder).
