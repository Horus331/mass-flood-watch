# FLAT_GUESS1: a flat guess as a standing comparator for the March 2010 marks

Written 30 Dec 2026, 21:00Z, before any number below was computed. Scoring only: no model setting, run, threshold or earlier verdict changes.

## The guess
- For each surveyed mark: guess water level = lowest lidar ground within 60 m of the mark + one fixed depth.
- The ground is the `lowest_m` field the rebuild already wrote per mark (flood/results/marks2010/marks_*.json on the rebuild branch,
  read through `flood.checks.marks.table`, so one row per mark, the same 64 marks with a surveyed height above 0).
- The fixed depth is the **median** of (mark height - lowest ground) over the marks on all **other** rivers (one river left out at a time),
  so no mark's own height sets its guess.

## Checks (all three must hold for the comparator to be added)
1. The same marks as the rebuild's table: every mark with a surveyed height, none dropped or added.
2. Leave-one-river-out holds for every mark (the depth used for a river's marks never includes that river).
3. No change to any earlier registered verdict: HWM2010.md's old-engine numbers and the rebuild's marks result stay as written; the
   comparator is printed beside them.

## Output
- Mean absolute error, median error and share within 0.5 m for the flat guess, for each river and overall, beside the old engine
  (HWM2010.json, its own 62 marks and the shared marks) and the rebuild (as its own table gives it).
- Written as an addendum at the end of docs/proto/depth/HWM2010.md and as docs/proto/depth/FLAT_GUESS1.json.
