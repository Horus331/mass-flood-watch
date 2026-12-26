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

## Amendment 1 (25 Dec 12:51Z, from the autopilot's 12:45Z read; still before any LEARN1 rule or run)
Checked at the source: EV20261207-004 ("Dead Raccoon next to storm drain", Worcester) sits in proto/data/labels_*.csv with source "curated
label", src_class official, and a seeclickfix.com link. proto/storm_archive.py writes SeeClickFix items to labels_arc*_auto.csv with a word
filter that accepts "storm drain" or "catch basin" alone, events_build.load_curated reads them as "curated label", and events_import.OFFICIAL
includes "curated label". So 311 requests can enter as official. EV20220805-001 is an NWS report of "TSTM WND DMG" (trees down) stored as flooded.

The fallback rule (point 3 above) becomes, for any key built here or shared with the rebuild:
- (a) A row's source is its original source, read from its link: a seeclickfix.com link makes it SeeClickFix and crowd whatever its source
  column says, and it goes through the SeeClickFix rule.
- (b) An NWS report counts only if its event type names flooding or heavy rain (FLOOD, FLASH FLOOD, HEAVY RAIN).
- (c) Water-main breaks and leaks are out: text matching "water main", "main break", "water line", "broken pipe", "hydrant" or "leak".
- (d) Closures with no cause in their text (EV20180302-001 to -007, Sudbury, 2 Mar 2018, a day with a wind storm) stay in the main key but
  are flagged; LEARN1 also reports the result without them.
- Every dropped row is listed with id and reason; no row is deleted; the old key must still give 219 sites / 24.8 hits.
- The held-out labels get the same rule by script only, counts printed, no score looked at until the LEARN1 rules are committed; the clean-key
  baseline for the held-out set is computed inside the one 5-7 Jan run, beside 33/123 on the old key.
This goes to the rebuild task with the shared key; one version.

Exploratory re-read on cleaned open labels (autopilot 12:45Z, to reproduce): model 10.4 -> 16.7 %, traffic alone 14.0 -> 25.0 %,
static + traffic 13.0 -> 18.5 %, equal3 18.5 -> 27.2 %, flooded before then traffic 31.3 -> 31.5 % (200 sites -> 92). The model did not get
better; the count lost non-floods. Not comparable with 26.8 % or the 32 % line.

## Amendment 2 (25 Dec 13:50Z, LABEL_PLACE1, from the autopilot's 13:45Z read; before any rescoring and before the LEARN1 rules)
Checked at the source: proto/events_build.py place_roads() places a named-road report at the road's centre vertex ("road centre vertex",
coord approx) when no named crossing lies within 80 m and the report has no point; the scorer then matches that point at 30 m. The autopilot
counts 22 of 45 matched official labels in the 58 open storms as such midpoints (18 more than 1 km from the stored point) and 26 of 38 official
sites in the rebuild's draft key. Example to reproduce: the Route 9 label of ev20150531/ev20150929 sits about 2.9 km from the Route 126
crossing its own text names, because the two roads' vertices are 134 m apart in the network.

Rule for the shared key (one version, with the rebuild task):
1. Every official label placed by "road centre vertex", and every "exact" label whose two names turn out to be the same physical road, is
   re-placed from its own text only, in this order: named crossing (limit 150 m, with route and street-name aliases taken from the road
   network), house number, named landmark. Model output is not looked at while placing.
2. Text with no usable point: the label becomes "road only", leaves the main point-scored key and is listed with its reason. Beside the main
   result, a road-level score (any segment of that road in that town) against a chance baseline of same-town roads with a similar segment count.
3. Two blind readers on every re-placed label; at least 90 % within 150 m of each other, else the disagreeing labels go to "road only".
4. Checks: the old key still gives 219 sites / 24.8 hits; every moved or dropped row is listed with old and new coordinates; the Route 9 x
   Route 126 label lands within 150 m of that crossing.
5. Rows whose text says the road was a detour or open (for example ev20100318 Landham Rd and Powdermill Rd; ev20180302 Route 20 "open to
   Westbound traffic") are out, with reason.
6. Held-out labels: by script only, the count of midpoint and approx labels is printed now; the same frozen rule is applied inside the one
   5-7 Jan run, beside 33/123 on the old key. No held-out score before the LEARN1 rules are committed.
Not shown by this: that the model is better than thought (6 of 22 midpoint labels hit at the stored point, 11 of 22 anywhere on the road;
too few to claim anything).

## Result of Amendments 1-2 on the rebuild's open key (26 Dec 17:12Z)
Applied by proto/rank/learn1_key.py: 90 sites -> 65 (official 38 -> 13). 9 rows dropped (NWS snow and wind reports), 11 moved, 14 "road only",
7 flagged. Detail and the readers' agreement: docs/proto/rank/LEARN1_PREREG.md, "Key built".
