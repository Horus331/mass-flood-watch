# How much of District 3 has mapped storm drains (14 Dec 2026)

## 25 Dec 2026 update: search of the 38 towns not checked on 14 Dec
Web search and town pages only; nothing downloaded, nobody contacted. No anonymous public pipe layer was found in any of them.
- Behind a password (Central MA Regional Stormwater Coalition viewer): Charlton, Dudley, Hopedale, Oxford, Paxton, Rutland,
  Southborough, Uxbridge, West Boylston. Getting these is a data request, Mo's to send.
- Public web viewer, service address not readable from the sandbox: Medway, Maynard, Sudbury, Wayland (Wayland shows catch basins
  and manholes only; pipes are staff-only). To read in a browser later (PIPES_VIEWERS1).
- PDF map only: Harvard (made by the Montachusett regional planning commission, Nov 2023), Millis; Stow lists an outfall map.
- Nothing found: the other 22 (Ashburnham, Ashby, Berlin, Blackstone, Bolton, Boxborough, Boylston, Brookfield, Douglas,
  East Brookfield, Groton, Holliston, Hubbardston, Leicester, Millville, North Brookfield, Oakham, Sherborn, Shirley, Sutton,
  Townsend, Upton).
Coverage stays as below. A drainage estimate learned from the 13 mapped towns did not pass its test (`DRAIN_EST2.md`).

Roads in the model: 18073 km in 101 towns (District 3 and the edges of its boxes). Towns with at least half their road length near a mapped pipe: 17.

- Road length within 30 m of a mapped pipe: **22.0%**
- Road length within 30 m of a mapped catch basin: **21.4%**

Bar for wiring pipes into the model (set before any pipe test): 50 % of District 3 road length near a pipe, and 50 % in every held-out storm box. Met: **no**.

## Held-out storm boxes

| box | road km | near pipe | near catch basin |
| --- | --- | --- | --- |
| aug2018b_holden | 1467 | 43% | 18% |
| aug2019_oxford | 1861 | 0% | 29% |
| aug2020b_worcester | 2491 | 1% | 41% |
| aug2023_metrowest | 2145 | 36% | 14% |
| aug2023b_millbury | 2271 | 0% | 36% |
| aug2026_leominster | 1425 | 62% | 47% |
| jul2019_spencer | 1854 | 0% | 36% |
| jul2021_worcester | 1889 | 0% | 33% |
| jul2021b_worcester | 2415 | 8% | 44% |
| jul2023_worcester | 1949 | 13% | 44% |
| jul2023b_worcester | 2068 | 22% | 50% |
| jul2023c_fitchburg | 1414 | 50% | 47% |
| jul2023d_hubbardston | 659 | 20% | 8% |
| jun2020_northbridge | 1391 | 8% | 7% |
| jun2020b_gardner | 923 | 29% | 25% |
| may2018_shrewsbury | 2631 | 15% | 47% |
| sep2018_fitchburg | 1106 | 44% | 38% |
| sep2018b_gardner | 801 | 27% | 25% |
| sep2018m_milford | 1679 | 6% | 6% |
| sep2018w_shrewsbury | 2012 | 38% | 40% |
| sep2019_northbridge | 1571 | 7% | 7% |
| sep2021_worcester | 2179 | 12% | 48% |
| sep2022_webster | 823 | 21% | 24% |

## Towns with drain data

| town | road km | near pipe | near catch basin |
| --- | --- | --- | --- |
| Ashland | 181 | 85% | 87% |
| Boylston | 126 | 38% | 0% |
| Brimfield | 38 | 5% | 5% |
| Clinton | 122 | 9% | 0% |
| Dunstable | 90 | 0% | 24% |
| Fitchburg | 395 | 80% | 79% |
| Framingham | 545 | 96% | 1% |
| Gardner | 252 | 79% | 78% |
| Holden | 284 | 76% | 2% |
| Hopedale | 64 | 8% | 8% |
| Hopkinton | 313 | 1% | 5% |
| Hudson | 214 | 3% | 4% |
| Leominster | 395 | 90% | 87% |
| Lunenburg | 199 | 6% | 6% |
| Marlborough | 390 | 94% | 94% |
| Mendon | 114 | 85% | 84% |
| Northborough | 223 | 81% | 81% |
| Paxton | 89 | 14% | 2% |
| Pepperell | 210 | 67% | 67% |
| Princeton | 166 | 75% | 0% |
| Rutland | 221 | 31% | 0% |
| Southborough | 203 | 4% | 5% |
| Sterling | 248 | 56% | 0% |
| Sturbridge | 316 | 59% | 57% |
| Upton | 162 | 2% | 3% |
| Webster | 193 | 75% | 85% |
| West Boylston | 140 | 84% | 7% |
| Westborough | 280 | 72% | 91% |
| Westford | 392 | 72% | 79% |
| Worcester | 1091 | 2% | 94% |

Made by `proto/pipes_coverage.py` from `data/drainage/*` (public town layers, provenance.json in each folder).
