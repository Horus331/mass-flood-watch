# Open-storm labels: how many show water on the road? (25 Dec 2026, check of the rebuild audit's finding)

Scope: the 231 labels matched to road segments in the 58 OPEN_RANK_CHECK storms (the sites behind RANK1, PAST1, MISS1 and VOL1 step 2).
No held-out or 24 Dec label was read. Script: inline check, logged in the working notes; raw text from docs/proto/obs/round3/scf_flood_d3.csv
and the 2008-2017 SeeClickFix file.

- 176 of the 231 are SeeClickFix requests; 96 of those are of type "Storm Drains", almost all in Fitchburg.
- The loader (proto/events_build.py load_scf) drops only "catch basin" requests without the word flood; "Storm Drains" requests are kept
  whatever they say. Confirmed.
- Of the 161 SeeClickFix labels whose request text was found, 102 have no word about water (flood, water, puddle, pond, overflow, backed up,
  standing and similar): 76 "Storm Drains" (collapsing basins, missing lids, repairs) and 26 other types (washouts, potholes). 15 were not found
  in the raw files.
- So about 102 of 231 open labels (44 %) carry no sign that water was on the road. Every open-storm result so far, RANK1 and PAST1 included,
  was scored on them, and the Fitchburg repeat spots that drive PAST1 are largely these requests.

Handling in LEARN1 (fixed now, before its rules are written or anything is trained):
1. LEARN1 uses ONE answer key shared with the rebuild task (its step 0), not a second cleaning made here.
2. Main result: labels with evidence of water or closure only. Beside it: the same run on the old labels, and the old headline 33/123 rebuilt
   unchanged, so the cleaning effect is shown and not hidden.
3. If the shared key is not ready by 27 Dec 18Z, the fallback rule is: a SeeClickFix label counts only if its request type names flooding or
   its summary or description has a water word from the list above; every other source is kept as now. The list is frozen in this file.
4. RANK1 and PAST1 are re-read on the cleaned key once it exists, as descriptive checks only.
