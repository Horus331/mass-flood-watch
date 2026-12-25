# How much of District 3 has mapped storm drains (first count 14 Dec 2026, updated 25 Dec 2026)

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

Roads in the model: 18073 km in 101 towns (District 3 and the edges of its boxes). Towns with at least half their road length near a mapped pipe: 30.

- Road length within 30 m of a mapped pipe: **37.1%**
- Road length within 30 m of a mapped catch basin: **35.7%**

Bar for wiring pipes into the model (set before any pipe test): 50 % of District 3 road length near a pipe, and 50 % in every held-out storm box. Met: **no**.

## Held-out storm boxes

| box | road km | near pipe | near catch basin |
| --- | --- | --- | --- |
| aug2018b_holden | 1467 | 62% | 25% |
| aug2019_oxford | 1861 | 40% | 64% |
| aug2020b_worcester | 2491 | 48% | 58% |
| aug2023_metrowest | 2145 | 44% | 23% |
| aug2023b_millbury | 2271 | 44% | 61% |
| aug2026_leominster | 1425 | 66% | 50% |
| jul2019_spencer | 1854 | 42% | 59% |
| jul2021_worcester | 1889 | 43% | 64% |
| jul2021b_worcester | 2415 | 57% | 58% |
| jul2023_worcester | 1949 | 56% | 52% |
| jul2023b_worcester | 2068 | 70% | 55% |
| jul2023c_fitchburg | 1414 | 59% | 55% |
| jul2023d_hubbardston | 659 | 20% | 8% |
| jun2020_northbridge | 1391 | 25% | 25% |
| jun2020b_gardner | 923 | 29% | 25% |
| may2018_shrewsbury | 2631 | 59% | 54% |
| sep2018_fitchburg | 1106 | 44% | 38% |
| sep2018b_gardner | 801 | 27% | 25% |
| sep2018m_milford | 1679 | 21% | 20% |
| sep2018w_shrewsbury | 2012 | 46% | 49% |
| sep2019_northbridge | 1571 | 18% | 20% |
| sep2021_worcester | 2179 | 63% | 59% |
| sep2022_webster | 823 | 24% | 39% |

## Towns with drain data

| town | road km | near pipe | near catch basin |
| --- | --- | --- | --- |
| Acton | 287 | 87% | 82% |
| Ashland | 181 | 85% | 87% |
| Auburn | 264 | 3% | 3% |
| Ayer | 119 | 1% | 8% |
| Bellingham | 229 | 82% | 80% |
| Berlin | 111 | 4% | 3% |
| Boxborough | 98 | 2% | 85% |
| Boylston | 126 | 38% | 1% |
| Brimfield | 38 | 5% | 5% |
| Charlton | 327 | 27% | 45% |
| Clinton | 122 | 78% | 80% |
| Douglas | 212 | 16% | 22% |
| Dunstable | 90 | 0% | 24% |
| Fitchburg | 395 | 80% | 79% |
| Framingham | 545 | 96% | 1% |
| Gardner | 252 | 79% | 78% |
| Groton | 264 | 0% | 49% |
| Harvard | 243 | 0% | 43% |
| Holden | 284 | 77% | 2% |
| Hopedale | 64 | 85% | 90% |
| Hopkinton | 313 | 2% | 5% |
| Hudson | 214 | 89% | 89% |
| Lancaster | 219 | 4% | 3% |
| Leicester | 185 | 2% | 73% |
| Leominster | 395 | 90% | 87% |
| Littleton | 213 | 66% | 87% |
| Lunenburg | 199 | 72% | 63% |
| Marlborough | 390 | 94% | 94% |
| Maynard | 105 | 1% | 85% |
| Medfield | 161 | 92% | 1% |
| Mendon | 114 | 86% | 85% |
| Millbury | 210 | 81% | 86% |
| Millis | 117 | 78% | 80% |
| Northborough | 223 | 81% | 81% |
| Oxford | 255 | 0% | 72% |
| Paxton | 89 | 15% | 2% |
| Pepperell | 210 | 67% | 67% |
| Princeton | 166 | 75% | 0% |
| Rutland | 221 | 31% | 0% |
| Sherborn | 114 | 3% | 2% |
| Shirley | 128 | 0% | 7% |
| Southborough | 203 | 61% | 66% |
| Sterling | 248 | 56% | 0% |
| Sturbridge | 316 | 59% | 57% |
| Sutton | 242 | 0% | 72% |
| Upton | 162 | 2% | 3% |
| Walpole | 29 | 6% | 0% |
| Webster | 193 | 75% | 85% |
| West Boylston | 140 | 84% | 7% |
| Westborough | 280 | 72% | 91% |
| Westford | 392 | 72% | 79% |
| Worcester | 1091 | 93% | 94% |

Made by `proto/pipes_coverage.py` from `data/drainage/*` (public town layers, provenance.json in each folder).
