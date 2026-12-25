# How much of District 3 has mapped storm drains (first count 14 Dec 2026, updated 25 Dec 2026)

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

Roads in the model: 18073 km in 101 towns (District 3 and the edges of its boxes). Towns with at least half their road length near a mapped pipe: 41.

- Road length within 30 m of a mapped pipe: **50.1%**
- Road length within 30 m of a mapped catch basin: **59.0%**

Bar for wiring pipes into the model (set before any pipe test): 50 % of District 3 road length near a pipe, and 50 % in every held-out storm box. Met: **no**.

## Held-out storm boxes

| box | road km | near pipe | near catch basin |
| --- | --- | --- | --- |
| aug2018b_holden | 1467 | 66% | 49% |
| aug2019_oxford | 1861 | 54% | 74% |
| aug2020b_worcester | 2491 | 62% | 74% |
| aug2023_metrowest | 2145 | 66% | 64% |
| aug2023b_millbury | 2271 | 59% | 76% |
| aug2026_leominster | 1425 | 70% | 65% |
| jul2019_spencer | 1854 | 51% | 70% |
| jul2021_worcester | 1889 | 55% | 73% |
| jul2021b_worcester | 2415 | 65% | 72% |
| jul2023_worcester | 1949 | 59% | 66% |
| jul2023b_worcester | 2068 | 73% | 69% |
| jul2023c_fitchburg | 1414 | 62% | 65% |
| jul2023d_hubbardston | 659 | 27% | 35% |
| jun2020_northbridge | 1391 | 69% | 74% |
| jun2020b_gardner | 923 | 38% | 46% |
| may2018_shrewsbury | 2631 | 71% | 72% |
| sep2018_fitchburg | 1106 | 51% | 53% |
| sep2018b_gardner | 801 | 35% | 44% |
| sep2018m_milford | 1679 | 61% | 71% |
| sep2018w_shrewsbury | 2012 | 66% | 73% |
| sep2019_northbridge | 1571 | 57% | 67% |
| sep2021_worcester | 2179 | 67% | 70% |
| sep2022_webster | 823 | 35% | 52% |

## Towns with drain data

| town | road km | near pipe | near catch basin |
| --- | --- | --- | --- |
| Acton | 287 | 87% | 86% |
| Ashburnham | 217 | 1% | 12% |
| Ashby | 114 | 0% | 30% |
| Ashland | 181 | 86% | 88% |
| Auburn | 264 | 18% | 41% |
| Ayer | 119 | 12% | 39% |
| Barre | 61 | 0% | 25% |
| Bellingham | 229 | 82% | 84% |
| Berlin | 111 | 4% | 27% |
| Blackstone | 118 | 0% | 13% |
| Bolton | 151 | 0% | 29% |
| Boxborough | 98 | 2% | 85% |
| Boylston | 126 | 46% | 27% |
| Brimfield | 38 | 38% | 53% |
| Brookfield | 84 | 1% | 29% |
| Carlisle | 24 | 0% | 12% |
| Charlton | 327 | 37% | 55% |
| Chelmsford | 141 | 6% | 46% |
| Clinton | 122 | 78% | 81% |
| Concord | 88 | 3% | 22% |
| Douglas | 212 | 16% | 25% |
| Dudley | 183 | 1% | 20% |
| Dunstable | 90 | 0% | 29% |
| East Brookfield | 62 | 2% | 34% |
| Fitchburg | 395 | 80% | 81% |
| Framingham | 545 | 96% | 31% |
| Franklin | 365 | 93% | 95% |
| Gardner | 252 | 79% | 84% |
| Grafton | 248 | 84% | 85% |
| Groton | 264 | 1% | 52% |
| Harvard | 243 | 24% | 77% |
| Holden | 284 | 77% | 28% |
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
| Maynard | 105 | 83% | 85% |
| Medfield | 161 | 92% | 22% |
| Medway | 163 | 58% | 60% |
| Mendon | 114 | 86% | 87% |
| Milford | 268 | 82% | 89% |
| Millbury | 210 | 80% | 86% |
| Millis | 117 | 78% | 80% |
| Millville | 52 | 2% | 13% |
| Natick | 325 | 89% | 88% |
| New Braintree | 41 | 0% | 27% |
| Norfolk | 57 | 6% | 8% |
| North Brookfield | 134 | 0% | 11% |
| Northborough | 223 | 85% | 87% |
| Northbridge | 188 | 2% | 15% |
| Oakham | 103 | 0% | 11% |
| Oxford | 255 | 71% | 80% |
| Paxton | 89 | 24% | 42% |
| Pepperell | 210 | 67% | 68% |
| Princeton | 166 | 75% | 19% |
| Rutland | 221 | 34% | 50% |
| Sherborn | 114 | 4% | 24% |
| Shirley | 128 | 8% | 27% |
| Shrewsbury | 384 | 24% | 35% |
| Southborough | 203 | 64% | 81% |
| Southbridge | 173 | 0% | 25% |
| Spencer | 235 | 1% | 23% |
| Sterling | 248 | 56% | 38% |
| Stow | 140 | 1% | 19% |
| Sturbridge | 316 | 73% | 78% |
| Sudbury | 293 | 1% | 15% |
| Sutton | 242 | 0% | 80% |
| Templeton | 80 | 19% | 52% |
| Townsend | 188 | 2% | 23% |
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
| Westminster | 242 | 31% | 41% |
| Weston | 67 | 32% | 41% |
| Winchendon | 29 | 5% | 29% |
| Worcester | 1091 | 93% | 94% |
| Wrentham | 61 | 1% | 43% |

Made by `proto/pipes_coverage.py` from `data/drainage/*` (public town layers, provenance.json in each folder).
