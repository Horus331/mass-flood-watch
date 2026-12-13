# Flood research notes, 1996-2005 (MassDOT District 3)

Output: `news_1996_2005.csv`, 22 road-level rows. Every row is taken from a page that was opened, with a verbatim quote.

## Storms covered (rows)
- **2003-08-12, summer flash flood** (Northborough, Westborough, Rutland): 6 rows
- **2005-07-06, flash flood** (Route 9 at Route 126; the LSR lists it as Natick): 1 row
- **2005-10-14/15, October 2005 flood** (Worcester, Douglas, Framingham, Northbridge, Leominster, Milford, Southbridge, Hopedale, Dudley, Blackstone): 15 rows. One of these comes from Worcester City Council minutes (Massasoit Road area).
- **2005-10-25, nor'easter** (Leominster, Commercial Road): 1 row

## Storms searched with no road-level D3 rows found
- Oct 20-21 1996 nor'easter: USGS National Water Conditions (oct96_cov) names only Arlington and Tyngsborough evacuations, outside D3.
- Jun 12-15 1998: the USGS fact sheet FS-110-98 names no roads.
- Sep 1999 (Floyd), Mar 2001 and Jun 2003: none found. The free web has almost no road-level text from before 2002.
- LSR archive checks with no D3 road names: Mar-Jun 2005 (the Apr 2005 floods were only in RI/coastal areas), Sep 2004 (Ivan), Apr 2004 (streams only), Sep 2002-May 2003.
- 2004-07-08, Leominster: the LSR reads "STREET FLOODING IN DOWNTOWN AREA" but names no road, so it was not added.

## Sources
**Best: NWS Boston/Taunton Local Storm Reports (LSRs) archived by Iowa Environmental Mesonet (IEM).**
- AFOS text archive: `https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?pil=LSRBOX&sdate=YYYY-MM-DD&edate=YYYY-MM-DD&limit=200&fmt=text`. This holds raw LSR products starting **Sep 2002**; nothing exists for 1996-2001 ("Could not Find"). Times are local.
- LSR GeoJSON: `https://mesonet.agron.iastate.edu/geojson/lsr.php?sts=YYYYMMDDHHMM&ets=YYYYMMDDHHMM&wfos=BOX`. This one is compact and parsed, with city, county, type and remark, and times in UTC. Its database is sparse before mid-2005 and fuller after that. Use it for 2005 onward, and use AFOS text for 2002-2005.
- Many LSRs name the road, so this is the most productive source. **The same endpoints should give many rows for 2006-2024.**

**Useful:** Worcester City Council minutes are online at `worcesterma.gov/agendas-minutes/city-council/YYYY/YYYYMMDD.htm`. The 2005-10-18 minutes cover the Oct 14-16 2005 state of emergency and mention the Massasoit Rd, Dunkirk St sewer backups and washed-out private streets. Minutes from other storm weeks may hold more.

**Blocked or not usable:**
- NCEI Storm Events Database (`ncei.noaa.gov/stormevents`): the detail pages are rendered with JavaScript and come back empty, and the bulk CSV host is blocked from the shell. **This is the key dataset for 1996-2001**, because its event narratives often name roads. It needs a different access route.
- NOAA Storm Data monthly PDFs (`weather.gov/media/pub/pdf/sdata/MMYYYY.pdf`): the fetch tool cuts text at 120k characters, before the Massachusetts section. weather.gov is also blocked from the shell.
- Town annual reports on archive.org, e.g. Rutland 1996 (`annualreport1996rutl`): the 120k cutoff falls before the highway department section. Very few 1996-2001 reports for D3 towns are digitized; a Boston Public Library collection search found only Rutland 1996.
- Telegram & Gazette, Sentinel & Enterprise and MetroWest Daily News for 1996-2005: no free article text came up in web search. Their archives are paywalled (NewsBank/ProQuest) and were not used.
- Boston Globe: newspapers.com page OCR is freely visible, but searches surfaced only 1997 coastal storm pages.
- Hazard mitigation plans from the regional planning commission (cmrpc.org) for Southbridge and Leominster list chronic flood spots such as Wall St, Lebanon St and Maria Ave in Southbridge. They do not tie roads to dated 1996-2005 events.

## Datasets that list historical flood locations
- IEM LSR archive, 2002 to present: see the URLs above.
- NCEI Storm Events Database, 1996 to present, with narratives: https://www.ncei.noaa.gov/stormevents/ . The bulk CSVs are at https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/ (`StormEvents_details-ftp_v1.0_dYYYY_*.csv.gz`). They were blocked from here but are worth getting.
- FEMA disaster declarations for these years: DR-1142 (Oct 1996), DR-1224 (Jun 1998) and DR-1614 (Oct 2005).
- Local hazard mitigation plans from the regional planning commission: chronic flood locations, mostly undated.

## Cautions
- Route 9 at Route 126 is physically in Framingham, but the LSR lists Natick. The row keeps Natick and notes this.
- The Leominster Adams St and Milford Dilla St rows record a brook or river over its banks at that street, not confirmed water on the road, so their kind is `other`.
- The Westborough LSR remark "PROACHING CENTERDALE - ROAD CLOSED" is a garbled copy from a Rhode Island entry and was left out.
