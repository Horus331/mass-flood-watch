# Research notes: street flooding in District 3, 2012–2017

About 40 minutes of searching on 2026-12-13. The output is 24 road-level rows in `news_2012_2017.csv`. Every row comes from a page I opened. The quotes were copied from the text that the fetch tool returned. That tool cuts long sentences into fragments, so some quotes are only part of a sentence (for example, the Aug 15 2015 Framingham street lists).

## Storms with rows
| Date | Towns / roads | Source |
|---|---|---|
| 2012-07-18 | Natick Route 9 at Route 27; Framingham Speen Street (near the Natick Mall) | Natick Patch; WX1BOX storm-report log |
| 2013-07-23 | Shrewsbury Route 9 westbound; Framingham Route 9 eastbound at Concord Street; Littleton Route 2 between I-495 and Newtown Road; Northbridge Cottage Street | RightWeather storm-report list (NWS reports with times) |
| 2013-09-01 | Framingham Route 9 at Route 126; Speen Street at Cochituate Road | Framingham Patch |
| 2015-04-24 | Bellingham Newland Avenue (not rain: a beaver dam was demolished; flagged in the note column) | CBS Boston |
| 2015-08-15 | Framingham: Routes 9/126, Route 9 at Temple Street, Route 135, Kendall, Pearl, Bishop, Lawrence, Thompson and Sader streets, Union Avenue, Route 30 | Framingham Patch; CBS Boston |
| 2015-09-30 | Worcester Southgate Street (under a bridge); Framingham Route 9 at Route 126 | Boston 25; CBS Boston |

## Storms searched with no District 3 road-level hit
- **Oct 29 2012 (Sandy):** inland closures were from trees and wires, not flooding. The NWS Sandy summary (weather.gov/media/box/science/Sandy_summary_BOX.pdf) lists only wind for Worcester and Middlesex counties. The Sudbury police post of Oct 30 2012 names no roads.
- **Jun 7 2013 (Andrea):** CBS Boston warned Worcester residents but named no roads.
- **Mar 30 2014:** named roads were all outside District 3 (Chelmsford, Waltham, New Bedford, Westwood).
- **Aug 31 2014:** WX1BOX says flash flooding hit North Brookfield, Brookfield, Worcester and Shrewsbury, but names no roads. The linked storm reports were blocked (see below).
- **Oct 23 2014, Dec 9 2014, Jan 10 2016:** no District 3 roads named.
- **May 31 2015:** CBS says cars were stuck on flooded side streets in Sudbury, but no street is named.
- **Jul 13 2017:** only Waltham and Somerville are named.
- **Oct 24–25 and Oct 29–30 2017:** only places outside District 3 are named. In Leominster, a father and son were rescued from a flooded car in the Whitney Field mall parking lot, not on a road, so I left it out. The Worcester Mill Street wall collapse was structural, not flooding.
- I skipped Aug 21–23 2015 and Oct 21–22 2016 as instructed. Pages for those dates did turn up and are listed below for whoever has those storms.

## Sources that worked
- **Patch** (patch.com/massachusetts/<town>): the best source for 2012–2015. Its town sites (Framingham, Natick, Westborough, Sudbury, Wayland, Milford, Marlborough) post scanner and police flood reports with times.
- **CBS Boston "flooding" tag archive** (cbsnews.com/boston/tag/flooding/5/ through /8/): a dated list of every WBZ flooding story from 2011 to 2018. This was the most efficient way to find in-slice articles.
- **RightWeather** (rightweather.com/2013/07/rain-totals-storm-reports-from-july-23-2013/): a copy of NWS storm reports with times. Other dates may exist on that site.
- **WX1BOX SKYWARN** (wx1box.org): storm-report logs such as `/wp-content/uploads/2012/07/storm_reports_7_18_12.txt`, and monthly archives at wx1box.org/YYYY/MM/. Most 2013–2017 posts link to NWS storm reports on kamala.cod.edu, which was blocked.
- **Boston 25 News** (boston25news.com): older articles have numeric IDs and are readable.

## Blocked, paywalled or not useful
- **mesonet.agron.iastate.edu** (Iowa Environmental Mesonet NWS storm-report archive): this session's network does not allow it. This is the single best dataset (see below).
- **ncei.noaa.gov and ncdc.noaa.gov Storm Events:** blocked by the network for bulk files, and the site blocks automated reading of its search pages. Single event pages do open (eventdetails.jsp?id=...).
- **kamala.cod.edu** (archived NWS products): the site blocks automated reading.
- **wx1box.org/local/8_31_14_storm.txt:** the fetch failed.
- **Telegram & Gazette, MetroWest Daily News, Milford Daily News, Sentinel & Enterprise:** search did not surface any of their 2012–2017 articles. Their archives seem poorly indexed or paywalled, so I could not read them.
- **Web search in general:** results lean heavily toward 2018 and later. Year words in the query barely help, so tag and archive pages work better.

## Datasets that list historical flood locations
1. **NWS Local Storm Reports (LSRs), Boston/Norton office (BOX).** Every flood or flash-flood report since about 2005 has a time, town, latitude/longitude and a free-text remark, often naming the road. This is the best source for road-level history in 2012–2017. It is a CSV/shapefile download at https://mesonet.agron.iastate.edu/request/gis/lsrs.phtml (pick the WFO BOX and a date range). It was blocked here, so the host would need to be allowed or the file downloaded by hand.
2. **NOAA Storm Events Database** (https://www.ncdc.noaa.gov/stormevents/, bulk CSVs at https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/). It has Flash Flood and Flood events by county with event narratives that often name roads. Worcester and Middlesex counties are in it. It was blocked here.
3. **NSSL Unified Flash Flood Database** (https://inside.nssl.noaa.gov/flash/database/), which combines Storm Events and LSR records.
4. **Hazard mitigation plans and MVP reports.** These list flood-prone roads but usually without dates. Examples:
   - Sturbridge HMP: https://cmrpc.org/wp-content/uploads/2024/02/Sturbridge-HMP-Final-Plan.pdf (US-20 near Empire Village, Cooper Road and Hamilton Road, Champeaux Road, Stallion Hill Road)
   - Westborough HMP: https://cmrpc.org/westborough-ma-hazard-mitigation-plan-narrative-final
   - MVP reports for Rutland, Northborough, Hopkinton, Framingham and Franklin: https://www.mass.gov/doc/rutland-report/download, https://www.mass.gov/doc/northborough-report/download, https://www.mass.gov/doc/hopkinton-report/download, https://www.mass.gov/doc/framingham-report/download, https://www.mass.gov/doc/franklin-hmp-update-report/download
5. **EPA MS4 annual reports by town** (for example https://www3.epa.gov/region1/npdes/stormwater/assets/pdfs/ma/reports/2017/Southbridge17.pdf). These sometimes mention drainage and flooding problems. I did not check them.

## Pages found outside my date slice (for other slices; I did not add these to the CSV)
- 2009-07-08 Southborough: Parkerville Road; Main Street at Parkerville Road; Boston Road (mysouthborough.com/?p=7501)
- 2011-09-08 Worcester: Route 20 shut down, under water (cbsnews.com/boston/news/heavy-rains-cause-significant-flooding-in-worcester)
- 2015-08-21 (reserved storm) Natick/Wellesley: Route 9 east from the Natick line (boston25news.com/news/photos-flooding-in-natick/7353692)
- 2016-10-21 (reserved storm) Worcester: Route 290 east and west closed; Leominster: Route 2 (cbsnews.com/boston/news/flash-flood-warning-central-mass-worcester); Natick: Route 9 (patch.com/massachusetts/natick/route-9-flooded)
- 2018-03-02 Sudbury: Goodman's Hill Road, Hudson Road, Old Sudbury Road, Plympton Road at Water Row, Willis Road (patch.com/massachusetts/sudbury/several-roads-closed-sudbury-map-video)
- 2018-06-28 Framingham: Route 9, closed eastbound at the Pike and westbound at Temple Street (patch.com/massachusetts/framingham/route-9-flooded-closed-both-directions)
- 2018-07-17 Natick: Route 9 between Speen Street and Route 27 (patch.com/massachusetts/natick/route-9-floods-out-closed-natick); Worcester: I-290 from Hope Avenue to College Square (patch.com/massachusetts/worcester/flooding-causes-delays-closures-i-290-worcester)
- 2018-07-18 Worcester: Pelham Street (boston25news.com/news/severe-weather-leaves-several-roads-flooded-throughout-worcester-county/792274888)
- 2018-07-26 Grafton to Northborough: I-290 eastbound left lane (patch.com/massachusetts/grafton/i-290-traffic-crawling-due-flooding)
- 2020-11-23 Framingham: Route 9 at the Route 126 overpass (patch.com/massachusetts/framingham/flooding-closes-route-9-framingham-massdot)
- 2021-07-09 Framingham: Route 9 at Route 126 (patch.com/massachusetts/framingham/route-9-framingham-blocked-flooding)
- 2021-08-19 Worcester: Seaver Street; Route 20 near the Route 122 overpass (whdh.com/news/flash-flooding-in-mass-leaves-dozens-of-motorists-stranded-in-submerged-cars/)
- 2023-12-20 and 2024-04-06 Wayland: River Road and Pelham Island Road (patch.com/massachusetts/wayland/2-wayland-roads-closed-due-flooding, patch.com/massachusetts/wayland/flooding-forces-closure-wayland-roads)
- 2024-01-10 Medway: Milford Street from West Street to Summer Street (townofmedway.org/node/204106); Sudbury: Concord Road north and Water Row being watched for high water (patch.com/massachusetts/sudbury/sudbury-police-issue-update-flooding)

Route 9 at Route 126 in Framingham floods again and again (2013, 2015 twice, 2018, 2020, 2021). MassDOT says the catch basins there cannot handle heavy rain.
