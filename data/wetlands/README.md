# Wetlands of MassDOT District 3: today, and what was wetland before (29 Dec 2026)

For the second version of the model. Nothing here feeds the frozen ranking, the live forecast or the live site. The sealed storms and their keys were not opened.

## What is held
| File | What it is |
|---|---|
| `former_wetland_8m.tif` | Wetland on an old map, dry on today's maps. 1 low, 2 medium, 3 high confidence (`RULE.md`) |
| `former_wetland_evidence_8m.tif` | Which source says so, as bits: 1 marsh 1885-87, 2 marsh 1935-46, 4 wet soil or swamp deposit, 8 artificial fill on the geology map, 16 loss recorded by the state, 32 soil named "wet substratum" |
| `today_wetland_8m.tif` | 1 wetland (state map), 2 wetland on the federal map only, 3 water (state), 4 water (federal only) |
| `wet_soil_and_fill_8m.tif` | Bits: 1 hydric soil, 2 very poorly drained, 4 swamp deposit, 8 artificial fill (geology), 16 urban land or made soil, 32 wet substratum, 64 soil that floods, 128 river deposits |
| `old_marsh_8m.tif` | The traced old maps: 1 marsh symbol on sheets surveyed 1885-87, 2 on sheets of 1935-46 |
| `roads.csv` | Metres of each road piece (number in `docs/graph_segments.json`) on former wetland, near today's wetland, on wet soil |
| `towns.csv` | Every figure by town, square km and road km |
| `old_map_sheets.csv` | All 56 old sheets: scale, survey year, how far each was moved, the error left over, address |
| `RULE.md`, `reading.txt` | The rule of the road test, written first, and the one reading |

Grid: EPSG:26986, squares of 8 m, same corner in all files.

## Coverage
District 3 is 77 towns by MassDOT's own list (mass.gov, Highway District 3 Office). `docs/data.json` marks only 73: Acton, Ayer, Medfield and Millbury carry another district there. All 77 are in these files.
- Today's wetlands, state and federal: 77 of 77. Wet soils: 77 of 77. An old sheet of both ages: 77 of 77.
- The 1885-87 sheets draw a marsh in only 47 of the 77 towns. In the other 30 the surveyors drew brooks and no swamps, so anything filled there before about 1940 is not seen. This matters most in places built up early, such as Worcester.
- Former wetland, high and medium confidence: 76 square km, 283 km of road, 1.7 % of the road length (high alone 96 km, 0.6 %). Low confidence, not counted: another 235 km.

## How the old sheets were read
1. Each sheet was put on the grid by its own printed corners, then lined up with today's ponds and marshes. Left-over error, middle / worst tenth: 8 m / 18 m on the 1935-46 sheets, 50 m / 115 m on the 1885-87 sheets.
2. The marsh symbols were found by a small classifier trained on 758 map signs labelled by eye, inside areas a texture model marked as marsh.
3. Checked by eye. Of random blue marks that were marsh signs, 85 % (1935-46) and 65 % (1885-87) are inside the tracing; of other blue marks 2 % and 0 % are. These marks were also used in the training, so expect it to be a little worse. Of the 1935-46 marsh, 84 % lies on something wet today (wetland, water, hydric soil, swamp or river deposit); 23 % of the District does.
4. The result was laid beside both old sheets in Hopkinton, Framingham, Westford, Franklin, Westminster and Maynard. It sits on the old marsh in all six.

## The road test: NOT SHOWN
Rule and pass mark were saved before any flood place was set against the layer (commit 5a3e251). One reading, on the 73 towns held at the time.
| Flood places already open | On former wetland | Similar roads | Ratio (95 % range) |
|---|---|---|---|
| Dated reports, 281 places in 68 storms | 8.5 % | 8.4 % | 1.01 (0.53 to 1.55) |
| Towns' own lists, 118 places in 25 towns | 11.0 % | 9.7 % | 1.14 (0.57 to 2.06) |

Pass mark: 1.5 or more on the dated reports with its range above 1. In plain words: roads on filled wetland were not reported flooded more often than roads of the same length, traffic and town. Twice as often is ruled out by the dated reports; a small difference is not.
- High confidence squares alone: 0.55 (0.00 to 1.22), 4 places. The made-up layer moved 3 km: 1.08 on average, so the matching is sound.
- Beside the list by length and cars it adds nothing: +0.010 (-0.013 to +0.030) and -0.004 per place.
- One storm stands out: September 2023, 9 of 86 places against 3.9 % for similar roads (2.7 times). In all other storms together it is 0.74. One storm out of 68, seen afterwards, is a thing to watch and not a result.
- Afterwards, with the four added towns: 0.98 (0.50 to 1.53) and 1.16 (0.58 to 2.09). Same answer.
- Seen beside it, not planned as a test: on the towns' own lists, roads within 30 m of TODAY'S wetland are named 1.25 times as often (1.08 to 1.43); on the dated reports there is no difference (0.95).
- Why it can differ from the Boston study: that one counted flood claims of buildings, mostly cellars. A cellar feels high groundwater; a road built up on fill does not.

## Known errors
- State wetlands were read from air photos of 1990 to 2005; the state says they are for planning only and drops wetlands under a quarter acre. A new statewide map is in the works and not published.
- "Former" can also mean "missed by today's maps", above all in woods. It is not proof that somebody filled the land.
- Old ponds that are dry today are not separated from marsh.
- The state's record of wetland losses stops in 2012.

## Not held
- Harvard Forest's 1830 map of land cover (HF122, free, CC0): its server is closed to this machine. The page does not mention wetlands, so the gain is unknown.
- The traced historic wetlands of the MAPC and Tufts study: no public download found.
- Town maps in library collections (Leventhal, State Library): not searched sheet by sheet; they would be needed for land filled before 1885, as in Worcester.
