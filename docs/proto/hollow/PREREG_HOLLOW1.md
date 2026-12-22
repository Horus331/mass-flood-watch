# HOLLOW1: roads in deep closed hollows (written 22 Dec 2026 15:22Z, before any run)

Why: DESIGN3 check (a) failed on Ash Street, Clinton. ASH1 showed the cause: the road sits in a 5 m closed hollow behind an embankment, with
no crossing in the crossing list, deeper than the model's 4 m depression-breaching cap (LF_BREACH_MAX=4), so local 2-year runoff alone
fills it to 1.2 m. If many scored roads sit in hollows like this, the design list (and possibly the forecast) carries a whole class of
false closures, or real ones that only drains prevent. This is a read-only count. Nothing in the model, the gate, the lists or the scoring
changes from HOLLOW1 before the 24 Dec storm is scored.

## What is computed (proto/hollow1.py, GitHub Actions, reads only)

- Elevation: HF data/dem10 averaged to 20 m over the bounding box of all scored road segments (docs/graph_segments.json) plus 3 km.
- Crossings opened as the model does by default (open_crossings: a 3x3-cell notch at every crossing in docs/network/crossings_all.json,
  cut to the lowest ground within 2 cells; the LF_NOTCH_FIX outlet path is not drawn). No channel burn, no breaching: this is the ground
  the breaching then works on, so a hollow deeper than 4 m here is one the model leaves closed (up to the channel burn, which is not drawn;
  see limits).
- Closed hollows: depression fill (grayscale reconstruction) of that grid; a hollow is a connected set of cells filled by more than 5 cm;
  its depth is spill level minus floor.
- A road segment is "in a deep hollow" if its lowest cell is filled by 30 cm or more, the hollow is deeper than 4 m, and no crossing lies
  within 50 m of the segment.
- For each listed segment: town, road, segment id, hollow depth, hollow area, the ground that drains into it (steepest descent on the
  notched grid), and the water depth on the segment if 30 mm of runoff from that ground pools in the hollow (the ASH1 arithmetic).

## Checks (decided now)

- (a) Sanity: Ash Street, Clinton (25330 or 25331) is on the list. If not, the method misses the case it was built for: stop and say why.
- (b) Count and share of scored segments on the list. Over 1 % of segments: the 20 m grid is making false hollows (smoothing over
  culverts and channels), so the 1 m terrain is needed before any outlet rule is considered.
- (c) Of the listed segments, the share with a written flood record: a placed report within 100 m (docs/proto/events/sites.csv,
  coordinate quality exact / segment / approx, frozen final-test storms left out) or the same road in the same town in the town hazard
  plans' repeat-flood list (known_sites/townplans_recurring.csv). Under 10 %: treat the listed hollows as elevation-map artefacts and
  flag those roads in the design list as "closed hollow, unverified", not as an outlet rule. 10 % or more: they flood for real often enough
  that the design list keeps them, with the flag, and the outlet question goes to the drainage work (MISS1).
- (d) None of the 38 frozen final-test storms (FROZEN_FINAL.json) is read, and the locked storms are not in the events files.

## Limits

The model burns river channels into the grid before breaching; this count does not, so a hollow on a river with no crossing in the list
can appear here and not in the model. Each listed hollow therefore also reports how much ground drains into it: one with a large drainage
area (over 5 km2) is most likely a river valley the channel burn opens, and is counted apart in check (b).
