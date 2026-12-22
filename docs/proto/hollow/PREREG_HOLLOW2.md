# HOLLOW2: do the deep-hollow roads explain any misses? (written 22 Dec 2026 15:47Z, before any count)

Read-only overlap count, no runs, no Turing time. Inputs: the 216 segments of HOLLOW1.csv (geometry from docs/graph_segments.json) and
the sites of MISS1 (docs/proto/case/MISS1.json: 70 storm runs, 392 sites, 70 caught at 3 %, 322 missed; development and open storms only,
held-out, new-16, locked and frozen final-test storms are refused by the same code), each placed at its label coordinates.

## Count

- A site "touches a hollow" if any of its label points is within 100 m of any point of a HOLLOW1 segment.
- Rates: misses touching / all misses; caught touching / all caught; all sites touching / all sites. Same for the Sep 2023 Leominster
  storm alone (86 sites, 53 misses) and for the misses MISS1 calls "street" (no stream or culvert nearby; 232).

## Checks (decided now)

- (a) 5 or fewer misses touch a hollow: hollows are not a miss cause. The HOLLOW1 flag stays a design-list note only; nothing queued.
- (b) Misses touch hollows at twice or more the rate of caught sites (and more than 5 misses touch): queue a ranking test with "closed
  hollow" as a ranking input, tuned on tuning storms only and judged once on the held-out storms against 32 % at 3 %, with the red-line
  rate and the share of roads flagged beside it. Pre-registered separately before anything runs.
- Neither: reported as is; nothing queued.

## 24 Dec forward test

Nothing in the frozen PREREG changes. As a note for scoring afterwards only: list which of the 216 roads lie in the s1 rain footprint
(the District towns over the gate in the issue cycle's ensemble, or, before the issue cycle, the ECMWF upper-case towns at 50 mm or more).
