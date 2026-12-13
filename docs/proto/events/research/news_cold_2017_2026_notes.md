# Cold-season (Oct-Apr) flooding research, Oct 2017 - Apr 2026, MassDOT District 3

Output: `news_cold_2017_2026.csv`, 63 road-level rows. Every row comes from a page opened in this session and has a verbatim quote.

Caveat: page text came through a summarising fetch tool, so a few quotes are trimmed sentence fragments (still verbatim, never paraphrased). Re-check a quote against the page before citing it in a publication.

## Storms covered and what turned up

| Storm | Rows | Main sources |
|---|---|---|
| Jan 12-13 2018 thaw / rain | 5 | NWS LSRs (Natick, Wayland, Bellingham, Ashburnham, Rutland) |
| Mar 2 2018 nor'easter | 7 | Sudbury Patch road list (subheading says closures were due to flooding). LSR window was cut off by the tool's length limit (see below) |
| Apr 16 2018 | 6 | NWS LSRs (Shrewsbury, Westborough, Sterling, Hopkinton, Framingham/I-95) |
| Nov 3 2018 | 4 | NWS LSRs (Framingham Rt 9, Franklin I-495 ramp, Blackstone, Shrewsbury) |
| Nov 13 2018 Sudbury River | 1 | Patch, Wayland Police warning only (kind=other) |
| Oct 16-17 2019 bomb cyclone | 0 | Reports were almost all wind. LSR file cut off; no District 3 flood roads found |
| Nov 23 2020 | 1 | Framingham Patch (Rt 9 at Rt 126) |
| Dec 25 2020 | 3 | NWS LSRs (Bellingham, Sutton, Oxford) |
| Oct 26-27 2021 nor'easter | 0 | LSRs for 18Z-06Z: wind only |
| Nov 12 2021 | 0 | Only mPING reports with no road named (Framingham, Bolton) |
| Dec 23 2022 | 1 | LSR (Fitchburg, John Fitzgerald Hwy) |
| Apr 28 - May 1 2023 | 0 | LSR window empty |
| Dec 10-11 2023 | 0 | LSR: no flood types |
| Dec 18-21 2023 (rain + snowmelt, then Sudbury and Charles River flooding) | 20 | Town of Wayland, Sudbury DPW and Medway notices; T&G via Yahoo; Community Advocate; Wayland Patch |
| Jan 10 2024 | 7 | T&G via Yahoo, Boston 25, MySouthborough, NWS LSRs (Sturbridge, Worcester Rt 20) |
| Jan 13 2024 | 0 | LSRs: wind and coastal only |
| Mar 9-10 2024 | 0 | LSRs: snow and coastal only |
| Apr 3-6 2024 | 2 | Wayland Patch, Apr 6 (Sudbury River). LSR file cut off |
| Oct 20 2025 | 5 | WX1BOX SKYWARN PDF (Ashland, Westford, Fitchburg, Uxbridge, Worcester) |
| Oct 12-14 2025 nor'easter | 0 | WX1BOX PDF: no District 3 flood reports |
| Nov 30 2022, Mar 23 2026 | 0 | WX1BOX PDFs: trees/wind and snow/rain totals only |
| Jan 2026 | 0 | Mass.gov hydrologic report says there were no flood warnings or storm reports that month |
| Feb 4 2022, Jan 2023, Dec 2024, Mar/Apr 2025, winter 2026 (beyond above) | not reached | Ran out of time |

## Useful sources
- **NWS Local Storm Reports via Iowa Environmental Mesonet GeoJSON** (best structured source). URL pattern: `https://mesonet.agron.iastate.edu/geojson/lsr.php?wfos=BOX&sts=YYYY-MM-DDTHH:MMZ&ets=...`. Remarks often name a road and cross street, with a UTC time. In the CSV, times are converted to local and the UTC time is kept in the note.
  - Limit: the fetch tool stops at 120,000 characters. Windows over about 12 hours in big wind storms (Mar 2018, Oct 2019, Oct 2021, Apr 2024) were cut off, and their flood reports may be in the unread part.
  - Fix: pull these directly with curl/python. The host `mesonet.agron.iastate.edu` is blocked for curl in this sandbox but works through WebFetch.
- **Town notices**: wayland.ma.us storm updates, medwayma.gov notices, sudbury.ma.us DPW posts. Precise, with cross streets and times.
- **Patch** (Framingham, Natick, Wayland, Sudbury): free, often embeds police or fire posts.
- **Worcester Telegram & Gazette articles republished on Yahoo News**: free full text.
- **Community Advocate** (communityadvocate.com) and **MySouthborough** (mysouthborough.com): free local sites.
- **WX1BOX** (Eastern MA ARES SKYWARN) report PDFs at `wx1box.org/wp-content/uploads/YYYY/MM/reports_M_D_YY.pdf`. Very detailed, street-level. The PDFs list times only, so the date comes from the file name. PDFs exist mostly for 2022-2026; earlier events have only blog posts.

## Blocked, paywalled or low-yield sources
- **NCEI Storm Events Database**: `ncdc.noaa.gov/stormevents` blocks robots for WebFetch, and `ncei.noaa.gov` is blocked for curl here. This is the most important dataset not yet used (see below).
- **Direct curl** to town sites (wayland.ma.us) and mesonet: blocked by the sandbox proxy. WebFetch works.
- **telegram.com, metrowestdailynews.com, milforddailynews.com**: paywalled. Use the Yahoo/AOL republications instead.
- **WebSearch with domain filters** (yahoo/aol/telegram/masslive): returned HTTP 400 from the proxy.
- **TV station roundups** (CBS Boston, NBC Boston, Boston 25, WHDH): mostly name Boston-area and coastal roads, rarely District 3 roads.
- **Search results in general**: dominated by the Sept 2023 Leominster flood and summer storms. Cold-season items need date-specific or town-specific searches.

## Datasets that list historical flood locations
1. **NCEI Storm Events Database**: flood and flash-flood events with narrative text that often names roads.
   - Bulk CSVs: https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/ (host needs allowing in this sandbox).
   - Search UI: https://www.ncdc.noaa.gov/stormevents/
2. **NWS LSR archive (IEM)**: https://mesonet.agron.iastate.edu/lsr/
   - GeoJSON endpoint above; IEM also offers shapefile/CSV download (`cgi-bin/request/gis/lsr.py`, which returned a zip).
   - Best next step: download all BOX LSRs Oct 2017 - Apr 2026 and filter type FLOOD / FLASH FLOOD in Worcester, Middlesex and Norfolk counties.
3. **NWS river gauge flood-impact statements** (roads flooded at given stages), e.g. Squannacook River at West Groton: https://water.noaa.gov/gauges/wgtm3 and https://www.weatherforyou.com/rivers-lakes/impacts/impacts.php?lid=WGTM3 (Turnpike Rd and Barker Hill Rd in Townsend; Squannacook Terrace).
   - Pairing these stages with USGS peak-flow history gives road-flooding dates.
4. **Town Hazard Mitigation Plans and MVP reports**: list repetitive road-flooding locations.
   - Sturbridge HMP: https://cmrpc.org/wp-content/uploads/2024/02/Sturbridge-HMP-Final-Plan.pdf
   - mass.gov hazard reports for Framingham, Groton and Southborough: https://www.mass.gov/doc/framingham-report/download , https://www.mass.gov/doc/groton-report/download , https://www.mass.gov/doc/southborough-report/download
5. **Mass.gov monthly Hydrologic Conditions reports**, e.g. https://www.mass.gov/doc/2026-january-hydrologic-conditions/download. They say whether any flood warnings or storm reports occurred that month, which makes them a quick screen for months worth searching.
6. **WX1BOX SKYWARN report PDFs**: https://wx1box.org (monthly archives such as /2023/12/).

## Rows to double-check
- 2018-04-16 "Framingham, I-95 southbound to Exit 15B": I-95 does not pass through Framingham.
- 2024-01-10 Worcester "Route 20 at Grafton Street" from T&G: the article gives no town. An LSR confirms the location separately.
- 2018-03-02 Sudbury list: the cause comes from the article subheading ("flooding from the storm"). The storm also had strong wind.
- 2025-10-20 rows: the date comes from the WX1BOX file name.
- Millbury (Route 146, McCracken Road; Dec 2023 and Jan 2024) was skipped because Millbury is not in the given District 3 list.
