# Flood/road-closure research notes: 2006-2011 slice (MassDOT District 3)

Output: `news_2006_2011.csv` (113 road-level rows, all District 3 towns, every row tied to a page that was opened, with a verbatim quote).

## Storms / windows searched
| Window | Result in D3 |
|---|---|
| May 13-16 2006 Mother's Day flood | Searched NWS LSRs + news (Wikipedia, WBUR, roadsbridges, firehouse). All named roads were in NE Mass (Methuen, Melrose, Tewksbury, Route 1 etc.) - **no D3 road rows found**. |
| Jun-Aug 2006 thunderstorms | 2 rows (Worcester Southbridge St, Bellingham Wrentham Rd) |
| Apr 15-18 2007 Patriots Day nor'easter | NWS summary + LSRs: only coastal / NH roads named - **no D3 rows** |
| Jul 29 2007 flash flood | Westminster Rte 31, Princeton Mount Wachusett Rd |
| Feb 13 & Mar 8 2008 rain | Natick Rte 30; Uxbridge Blackstone St / Lower Mendon St |
| Jul 1 & Aug 7/10/15 2008 storms | Worcester Rte 20 underpass, Shrewsbury Rte 9, Hopkinton Spring St washout, Sudbury Maynard Rd, Hudson Main St, Blackstone River St |
| Sep 6-7 2008 (remnants of Hanna) | Milford Stonybrook Rd washout, Worcester Cambridge St underpass, Westborough Warren St |
| Dec 11-12 2008 rain/ice storm | Northbridge Sutton Ave, Grafton Rtes 140/122A, Mendon Bellingham St bridge |
| Jun 27 2009, Jul 2/7/8/17-18/24 2009 | 25 rows - Worcester, Shrewsbury, Westborough, Northborough, Leominster, Fitchburg, Framingham, Hopkinton, Grafton, Oxford |
| Feb 25-26 2010 | Leominster Rte 2 at Rte 12 |
| Mar 13-15 2010 flood (DR-1895) | Pepperell, Natick, Framingham, Holliston, Leominster, Brookfield, Wayland, Clinton culvert |
| Mar 18-23 2010 (prolonged Sudbury River flood) | Sudbury & Wayland Rtes 20/27/117, Concord Rd, Lincoln Rd; Hudson Brook St |
| Mar 29-31 2010 flood | Wayland (Rte 27, Rte 20, Pelham Island Rd, River Rd, Water Row, Sherman Bridge Rd), Littleton Rte 119, Holliston, Bellingham, Millis Rte 109, Leominster |
| Jul 19 2010 | Fitchburg John Fitzgerald Hwy / Rte 12, Leominster Rte 12 |
| Sep 30-Oct 1 2010 | Southbridge Rtes 131 & "109" (probably 169) |
| Mar 6-8 2011 rain/snowmelt | Lancaster Rte 117 + Center Bridge Rd, Hubbardston (3 roads), Westminster Whitmanville Rd, Fitchburg, Leominster, Hudson, Holliston |
| Jun 1 2011, Aug 19 2011 | Worcester Rte 122 interchange, Holden Rte 122A |
| Aug 28 2011 Irene | Sturbridge & Charlton Rte 20 closed (flooding); Mass Pike Framingham and I-84 Sturbridge (downed trees, kind=other). No D3 washouts found - Irene's MA damage was in Berkshire/Franklin (FEMA DR-4028 covers only those counties). |
| Sep 8 2011 (remnants of Lee) | Worcester (Canton St, Lamartine St, Rte 20 at Grafton St, Roxbury St, Cambridge St, Quinsigamond Ave), Sturbridge & Charlton Rte 20, Oakham Rte 148, Northbridge Rte 122 |
| Oct 2011 / Oct 29 2011 snowstorm | LSRs checked: no D3 flood rows |

Gaps: the LSR feed via WebFetch is capped at ~120,000 characters (~240 reports) per request, so summer windows of 2006, 2007, 2008, 2010 and 2011 were only partly read. Shorter windows (1-2 weeks) would likely add more rows.

## Sources
**Best by far: NWS Local Storm Reports (LSRs) via the Iowa Environmental Mesonet archive.** Free, no login, covers 2006-2011 (and later), each report has a time, town, lat/lon and a remark that often names the road. Query pattern used (WFO BOX = Boston/Norton office; times are UTC):
`https://mesonet.agron.iastate.edu/geojson/lsr.php?sts=YYYYMMDDHHMM&ets=YYYYMMDDHHMM&wfos=BOX`
(also used with `&type=F`, which the API ignores). ~90 of the 113 rows come from this feed. Times in the CSV were converted UTC -> America/New_York; the original UTC time is kept in `note`. Raw-text LSR products are also at `https://mesonet.agron.iastate.edu/api/1/nwstext/<product id>` (e.g. 202307220354-KBOX-NWUS51-LSRBOX). The CSV/shapefile download (`/cgi-bin/request/gis/lsr.py`) came back as binary through WebFetch.

Other useful sources:
- Sudbury Police Dept website archive, March 2010 posts (road closures/detours): https://sudbury.ma.us/police/2010/03/ and /2010/04/
- Wayland eNews road-closure updates, March 30-31 2010: https://www.waylandenews.com/2010/03/30/road-closure-update/
- NWS Boston "March 2010 Floods" summary PDF: https://www.weather.gov/media/box/science/March_2010_Floods.pdf
- CBS Boston (WBZ) State Police road reports during Irene: https://www.cbsnews.com/boston/news/tropical-storm-irene-mass-state-police-road-reports/
- NECN story pages (no dates on the pages; dates were inferred - see row notes): Lancaster Route 117 (March 2011), Worcester / TS Lee (Sept 2011)

Low-yield or no D3 content: NWS Patriots Day 2007 PDF, FEMA DR-4028 PDF, WBUR 2006/2010/2011 stories, roadsbridges.com, firehouse.com, Wikipedia 2006 flood (all NE Mass), USGS March 2010 report pages (only fetched via search results).

Town annual reports (Westford 2007, Townsend 2006, Douglas 2006, Boxborough 2006) fetched through WebFetch: no flood/road passages in the first 100k characters. They are long PDFs; WebFetch reads them only in pieces, so this method is slow.

## Blocked / not reachable
- Direct downloads (curl) are blocked by this session's network proxy for: ncei.noaa.gov (Storm Events bulk CSVs), archives.lib.state.ma.us (State Library town reports), cmsarchive.civicplus.com, littletonma.org, uptonma.gov, ashlandmass.com and other town sites.
- NCEI Storm Events search URL was refused by WebFetch (URL too long). Individual event pages (`https://www.ncdc.noaa.gov/stormevents/eventdetails.jsp?id=...`) do open.
- WebSearch restricted to telegram.com was rejected by the search proxy (HTTP 400). Telegram & Gazette, Sentinel & Enterprise, Lowell Sun and MetroWest Daily News archives for 2006-2011 did not show up in open web search. No paywalled pages were used.
- mass.gov Framingham MVP report download failed (client error).

## Datasets that list historical flood locations
1. **NWS Local Storm Reports via the Iowa Environmental Mesonet (IEM)** - the URL pattern is above. This is the best single source for 2006 onward.
2. **NCEI Storm Events Database** - flood and flash-flood event narratives by county. Bulk CSVs are at https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/ (files `StormEvents_details-ftp_v1.0_dYYYY_c2026....csv.gz`). Downloading them was blocked here; it is worth getting them from an unblocked machine.
3. **NWS/NOAA flood impact statements per river gauge** - lists of roads that flood at given stages. Example, the Nashua River at East Pepperell (Route 119/111 in Pepperell; Fitchs Bridge Rd, Long Hill Rd, Rte 225 in Groton): https://www.weatherforyou.com/rivers-lakes/impacts/impacts.php?lid=DNSM3. The same data is on water.noaa.gov gauge pages, e.g. MAYM3 (Assabet at Maynard), SAXM3 (Sudbury at Saxonville), WGTM3 (Squannacook at West Groton).
4. **MVP / Community Resilience Building reports on mass.gov** - lists of flood-prone streets by town. Example, Clinton 2019 (Vale St, Green St, Branch St, Wittig Ct, Elm St, Larch St, Water St; Counterpane Brook culvert flooded in 2010; Route 70 in 2010): https://www.mass.gov/doc/clinton-report/download. Other towns follow the same pattern (e.g. https://www.mass.gov/doc/groton-report/download).
5. **USGS March-April 2010 flood high-water reports** for central and eastern MA: https://pubs.usgs.gov/of/2010/1315/pdf/ofr2010-1315-508-rev.pdf and https://www.usgs.gov/index.php/publications/elevation-march-april-2010-flood-high-water-selected-river-reaches-central-and-eastern
6. **2018 MA State Hazard Mitigation Plan, Appendix B** (historical events): https://www.mass.gov/doc/2018-statewide-hazard-mitigation-and-climate-adaptation-plan-appendix-b/download (not read)

## Leads outside this slice (for other agents)
Patch Framingham: Aug 15 2015 (Rte 9/126, Rte 135, Kendall/Pearl/Bishop/Lawrence St, Union Ave, Rte 30); Sep 1 2013 (Rte 9 at Rte 126, Speen St at Cochituate Rd); Jun 28 2018 (Rte 9 at the Pike/Temple St). Patch Sudbury Mar 2 2018 (Goodman's Hill Rd, Hudson Rd, Old Sudbury Rd, Plympton Rd at Water Row, Willis Rd). Patch Wayland Apr 6 2024 (Pelham Island Rd, River Rd).

## Caveats
- Rows with dates inferred (not printed on the page) are marked in `note`: the two NECN Lancaster rows (March 2011, inferred from a Burlington VT record-snowfall reference and confirmed by a Mar 7 2011 Lancaster LSR) and the NECN Lee rows (Thursday = 2011-09-08).
- Sudbury police rows dated 2010-03-18 come from detour instructions; the closure is implied by the detour.
- Several LSR remarks have typos as written: "WILLIAMVILLE", "LARMARTINE", "ROUTE 2O", "COTITHUATE", "ROUTES 131 AND 109" (Southbridge has Rte 169, not 109).
- Millbury LSRs were left out (Millbury is not on the town list given). Towns just outside District 3 (Barre, Hardwick, Phillipston, Templeton, Royalston, Wrentham, Acton, Chelmsford) were left out too.
