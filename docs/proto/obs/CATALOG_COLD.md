# Cold-season storm catalogue (October-April), built 12 Dec 2026

For `docs/proto/coldseason/PREREG.md`. Machine-readable: `catalog_cold.json`. Built offline by `python proto/coldseason.py catalog` from
the committed report files (`catalog/lsr_ma_flood_2014_2026.csv`, `catalog/stormevents_ma_flood_2014_2026.csv`) with the summer
catalogue's rules (reports within 10 km of the District 3 extent, a new storm after an 18 h gap, the 20 x 20 km box on a 1 km grid with the
most road reports), plus two rules written before any run: at least 3 reports inside the box, and the box centred inside District 3.
t0 = 8 h before the first report in the box; 18 h window (24 h or 36 h when reports go on longer).

| id | date | box EPSG:26986 | t0 / h | reports in box | radar | role |
|---|---|---|---|---|---|---|
| mar2014cold | 2014-03-30 | 193000,917000,213000,937000 | 05Z / 24 | 5 | IEM | held out |
| oct2014cold | 2014-10-22 | 193000,875000,213000,895000 | 18Z / 18 | 7 | IEM | held out |
| oct2016cold | 2016-10-21 | 171000,888000,191000,908000 | 14Z / 18 | 43 | IEM | **locked (= oct2016), not run** |
| oct2017cold | 2017-10-24 | 166000,878000,186000,898000 | 16Z / 24 | 8 | IEM | held out |
| oct2017bcold | 2017-10-30 | 193000,875000,213000,895000 | 21Z (29th) / 18 | 4 | IEM | held out |
| jan2018cold | 2018-01-12 | 193000,883000,213000,903000 | 13Z / 36 | 5 | IEM | held out (January thaw, ice jams) |
| apr2018cold | 2018-04-16 | 175000,889000,195000,909000 | 11Z / 18 | 8 | IEM | **development** |
| nov2018cold | 2018-11-03 | 190000,852000,210000,872000 | 02Z / 18 | 5 | IEM | **development** |
| dec2020cold | 2020-12-25 | 158000,860000,178000,880000 | 07Z / 18 | 4 | AWS Pass2 | held out |
| apr2021cold | 2021-04-30 | 191000,905000,211000,925000 | 01Z / 18 | 14 | AWS Pass2 | held out |
| nov2021cold | 2021-11-12 | 188000,887000,208000,907000 | 11Z / 18 | 4 | AWS Pass2 | held out |

Dropped by the two rules: 4 Feb 2022 (box centred in Ludlow / Wilbraham, outside District 3), 10 Jan 2024 (2 reports).
Next: gauges, MRMS check and CFGI frost state per storm (`obs_catalog.yml` fetch with `catalog_cold.json`), then road labels for the
roads check (the reports are kept in `catalog_cold.json` with their text; geocoding as in LABELS_EXPANSION.md).
