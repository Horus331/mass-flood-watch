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
