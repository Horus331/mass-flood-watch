## 25 Dec 2026, second update: pipes read from public PDF maps
Fifteen towns publish a drainage map as a PDF whose lines and symbols are still drawn objects, not a picture. They were read and placed on the
ground by `proto/pipes_pdf_register.py` (dumps in `pdf_maps/`, checks per town in `PIPE_PDF_CHECK.json`, source in each `provenance_pdf.json`).

- Pipes and catch basins: Acton, Bellingham, Charlton (part), Clinton, Douglas (part), Hopedale, Littleton, Lunenburg, Southborough.
- Catch basins only: Boxborough, Groton, Harvard, Leicester, Oxford (2008), Sutton.
- Near a mapped pipe: 22.0 % of road length before, 28.1 % after. Near a catch basin: 21.4 % before, 32.6 % after. Towns at least half mapped: 17
  before, 24 after.
- Check: roads left out of the fit land 2.5 to 2.9 m from the model's roads (median) in 10 towns, 4.3 m in Groton (10 % of its road lines do not
  match) and 6.1 m in Leicester. Acton, Hopedale and Southborough have no road lines and were placed by the corner coordinates stored in the PDF;
  on six towns with both, the two methods agree within 0.1 to 5.7 m. Catch basins sit 5 m from the road line (median), as they do in the towns' own
  GIS layers held here (5 to 7 m).
- Not good enough to lean on alone: Boxborough's map shows 1,665 basins while its EPA report says 590, and Littleton's 2,680 against 1,623. In
  Clinton, half of the state (DCR) drain lines within 100 m of a map pipe lie within 11 m of it; the two sets are not the same pipes everywhere.
- These maps give positions only: no pipe size, material, slope or invert. Sizes still have to come from the towns.
- Dates run from 2008 (Oxford) to 2023 (Harvard, Hopedale).

## 25 Dec 2026, first update: search of the 38 towns not checked on 14 Dec
Web search and town pages only. No anonymous public pipe layer was found in any of them.
- Behind a password (Central MA Regional Stormwater Coalition viewer): Charlton, Dudley, Hopedale, Oxford, Paxton, Rutland, Southborough, Uxbridge,
  West Boylston. Getting the GIS files is a data request.
- Viewer checked in a browser on 25 Dec: Medway is private, Maynard's map is gone, Sudbury shows pictures only. Wayland gives files after a signed
  release form.
- A drainage estimate learned from the 13 mapped towns did not pass its test (`DRAIN_EST2.md`).
