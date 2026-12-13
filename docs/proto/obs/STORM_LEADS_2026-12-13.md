# Storm search leads, 13 Dec 2026 (hand-over to the District 3 flood-event database work)

Started by the Mass Flood Watch model work, then handed to the flood-event database task (coordinator, 13 Dec 10:36Z). Leads only:
claims below come from web pages read by a research helper on 13 Dec, not checked again here. Nothing here is a label yet.

## Report pulls (GitHub Actions, `obs_catalog.yml discover`)
- 2024-2026: `catalog/lsr_ma_flood_2024_2026.csv` (166 rows), `catalog/stormevents_ma_flood_2024_2026.csv` (78 rows), run 49099118168.
- 1996-2013: first run 49099116271 fetched but failed to push (race with the other run); dispatched again 13 Dec ~10:50Z. Output will be
  `catalog/lsr_ma_flood_1996_2013.csv` (IEM LSR; few before ~2003) and `catalog/stormevents_ma_flood_1996_2013.csv` (NOAA Storm Events).
- Already present: 2014-2026 files; the summer catalogue (`CATALOG.md`) and the cold catalogue (`CATALOG_COLD.md`, 9 storms, labelled
  with 1 to 11 road sites each).

## Storms worth a look (helper's reading; "V" = read on a page)
- **March 2010** (13-16 and 28-31 Mar, FEMA DR-1895, cold season): the strongest pre-2014 candidate. USGS OFR 2010-1315
  (https://pubs.usgs.gov/of/2010/1315/pdf/ofr2010-1315-508-rev.pdf) has 293 high-water marks at 152 sites named by bridge street, about 30
  in District 3 (Assabet, upper Sudbury, Nashua, Otter River). These are river levels at bridges, not confirmed road overtopping.
  Clinton report (https://www.mass.gov/doc/clinton-report/download): Route 70 and Vale St photos.
- **October 2005** (7-16 Oct, DR-1614, Worcester state of emergency): thin street data (Worcester council minutes, 2 streets).
- **April 2007** (15-17 Apr, DR-1701), **April 2004** (DR-1512, Smiths Pond Dam, Leominster), **December 2008** (mostly ice): few or no streets.
- **Irene, 28 Aug 2011**: Route 20 in Sturbridge and Charlton (state police list).
- **18 Dec 2023** and **9-10 / 13 Jan 2024**: rain on snow, no street-level source found; check the 2014+ report pulls.
- **3 Aug 2026** Leominster/Fitchburg: Granite St, Helena St, Route 2 (CBS Boston). Check it is in the aug2026 labels.
- March 2001 (before hourly radar rain), May 2006 (North Shore), Oct 2011 (snow), Feb 2013 and Jan 2015 (blizzards): weak for inland roads.

## Rain for replays
- Stage IV hourly (NCAR/EOL dataset 21.093): from 2002 (helper read 2001-12-31 12Z to 2025-07-31). The only hourly gridded option before Oct 2014.
- MRMS in the IEM mtarchive: from October 2014. MRMS MultiSensor Pass2 on AWS: from 14 Oct 2020 (helper listed the bucket).
- The model has only been run on MRMS. A pre-2014 storm needs a Stage IV rain path and its own check against MRMS on an overlap storm first.

## Locked storms
`PROTOCOL.md` locked storms (aug2015, aug2018, aug2020, jul2018, oct2016 / oct2016cold) stay locked: not run, not read, not relabelled.
