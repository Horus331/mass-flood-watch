# Why the District 3 radar run misses reported sites (30 Nov 2026)

District coverage plan (a). Descriptive readout only: nothing was changed or tuned. Sites: the 29 held-out sites of
`docs/proto/forecast/DISTRICT_MAP_PREREG.md`. Runs: the seven live-settings District radar runs (`dm_<storm>_ref`). Table:
`MISSES_TABLE.md` (built by `python proto/site_diag.py report`; per-site values in `docs/proto/turing/dm_*_ref/site_diag.json`).

**Caveat stated first:** the 29 sites are the held-out test set. Looking at them here does not tune anything, but any fix proposed
from this note must be tested on labels this note has not seen (new storms in the forward test, or new town and DPW records), or the
test must say plainly that the sites were inspected.

## In plain words (for Mo)
- The model catches 3 of the 29 sites. The radar did see the rain at the missed sites (18–107 mm); the model's soil-loss step
  passes almost none of it on at those road cells. The misses fall into three groups, and none of them is fixed by more computing power.
- **Group 1, water close by but not on the road (8 sites).** The model floods a spot 20–160 m away, usually a stream or a low area
  next to the road, but the road segment itself stays below 30 cm. Most of these sites have only approximate locations in the reports.
- **Group 2, a dry road on a slope (15 sites).** The model has almost no water within 120 m. Most of these sites are not low spots:
  12 of the 15 sit 1–9 m above the lowest ground within 60 m. On these streets the water that people report comes out of the drainage
  system (the reports say "clogged storm drain" and "pouring out of the manholes"). The model has no pipes, so it cannot produce it.
  This is what the drainage work (SWMM_PLAN.md) is built for.
- **Group 3, cannot be checked (2 sites).** No coordinates, or no readout at the reported location.
- **What does not explain it:** more runoff from pavement. That was tested on 9 storms in November (`docs/proto/urban/DCIA.md`): depth
  at the missed sites rose by at most 6 cm.

## 1. Counts
| Group | Sites | Rule (fixed before the counts were made) |
|---|---|---|
| Caught (P ≥ 0.5) | 3: JUL2021-02, SEP2021-04, SEP2021-06 | as scored in DISTRICT_MAP_PREREG.md |
| 1. Water close by, not on the segment | 8: JUL2021-01, JUL2021-06, SEP2021-01, SEP2021-02, AUG2023b-01, AUG2023b-03, AUG2026-02, AUG2026-04 | ≥ 30 cm within 160 m, segment P < 0.5 |
| 1b. Shallow water on the segment | 1: AUG2023-02 (Marlborough, 0.23 m, P 0.25) | 0.15–0.30 m at the site |
| 2. Dry | 15: JUL2021-03, JUL2021-05, SEP2021-07, SEP2022-01…04, JUL2023-01…05, AUG2023-01, AUG2023-04, AUG2026-03 | < 0.16 m within 120 m |
| 3. Not checkable | 2: AUG2023-03, AUG2026-01 | no coordinates (AUG2026-01) / no readout at the location (AUG2023-03) |

JUL2021-01 and JUL2021-06 are the same location (two reports).

## 2. What the dry sites have in common
- **Rain excess (what the solver receives after the soil loss) is near zero:** 13 of the 15 dry sites get under 1.3 mm over the whole
  storm, although the radar had 18–107 mm there (section 3).
- **Not low spots:** 12 of the 15 dry sites sit more than 1 m above the lowest ground within 60 m (median 1.9 m; JUL2023-03,
  Worcester, 9.3 m). Surface water would run off these streets in the model whatever the loss.
- **Reports name the drainage:** SEP2022-01 Southbridge "clogged storm drain"; AUG2026-04 Fitchburg "pouring out of the manholes"
  (group 1); the Marlborough city list (`docs/proto/marlborough/`) names undersized pipes and junction surcharge.
- **Locations:** 14 of the 29 sites have approximate coordinates (town-level or "on X road"); 9 of the 15 dry sites are approximate.

## 3. Radar rain at the sites (`docs/proto/turing/dm_*_ref/site_rawrain.json`; MRMS Pass2, the run's own hours, nearest 0.01°)
**The radar saw real rain at the missed sites; the loss model removed it.**
- Dry sites (group 2): radar storm totals 18–107 mm (median 50 mm), wettest hour 13–75 mm. Rain excess reaching the solver at the
  same cells: 0–1.3 mm at 13 of 15. Examples: SEP2022-03/04 Webster, Route 12: radar 99 mm, 75 mm in one hour, excess 0.0 mm;
  SEP2021-07 West Boylston: 107 mm, excess 0.0 mm; AUG2023-01 Hopkinton: 50 mm (21 mm in an hour), excess 0.0 mm.
- JUL2023 (Holden, East Brookfield, Worcester): 18–31 mm, 15–22 mm in an hour: a short burst, excess 0–1 mm.
- Group 1 sites: 48–103 mm; excess 0–27 mm. Caught sites: 50–107 mm; excess 3.5–45 mm.
- So the rain was there; at a road cell the model passes almost none of it on. With CN × 0.88, a cell on HSG A soil with little NLCD
  imperviousness has CN near 32 (initial loss about 100 mm), so even 100 mm gives no runoff; the hourly 2 mm loss takes the rest.
  Roads are paved, but at 20 m the NLCD imperviousness of a road cell is often low (a two-lane road fills a third of a cell).
- **Site cells (readout `miss_cells_1`, inputs only, `docs/proto/turing/miss_cells/site_cells.json`; 19 of 28 sites read, 9 failed to
  build inputs):** **11 of 19 road cells have 0 % impervious in NLCD**, and 4 have CN about 32 (HSG A sand × 0.88), so 100 mm gives no
  runoff. JUL2023-05 (94 % impervious, CN 85) is the other case: a 22 mm burst is mostly taken by the initial loss and the 2 mm/h.
  Mechanism confirmed for most dry sites: NLCD (30 m) does not see the road. Test pre-registered: `docs/proto/imp/PREREG.md` (1 m
  C-CAP impervious in place of NLCD, CN × 0.88 kept).
- Caution: more pavement runoff alone was tested (DCIA, `urban/DCIA.md`) and raised depth at missed sites by ≤ 6 cm on its storms,
  because these sites are not low spots (section 2). Runoff that cannot pond on a slope must be routed somewhere: in reality into the
  drains, which surcharge downstream. So the loss and the drainage questions are linked, and the drainage coupling is the test of both.

## 4. What follows (proposals; each needs its own pre-registration and Mo's OK)
1. **Drainage (group 2):** the pipe-network coupling, development check queued (Marlborough, `drainnet_dev`), test on Fitchburg storms.
   Pipe maps exist for Marlborough, Fitchburg, Westborough, Gardner (no sizes) and the Wachusett watershed towns (sizes on 1.4 %);
   most District towns need the CMRSWC request.
2. **Road vs nearby water (group 1):** a readout of the deepest water within the road's own footprint vs within 60 m was already
   tested at crossings (crest-relative rule, Leominster recall 0.385 → 0.08), so a wider match is not proposed. Better locations
   (town and DPW records) are the fix for the approximate ones.
3. **Labels:** without exact locations, 14 of 29 sites cannot separate a near miss from a hit; the forward test and the town requests
   are where exact locations come from.
