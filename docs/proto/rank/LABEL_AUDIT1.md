# LABEL_AUDIT1: the practice answer key re-read with the frozen label rules (31 Dec 2026)

Found by the autopilot (31 Dec 19:00Z) and checked at the source: proto/events_build.py load_lsr() keeps every NWS local storm report
whose type is not rain as 'nws_flood' (`flood = 'FLOOD' in kind or ('RAIN' not in kind)`), so wind and snow reports became flood labels;
SeeClickFix requests reached the key as "curated label" with src_class official; and some named-crossing reports were pinned kilometres
from their crossing. This is the same fault LABELS_OPEN_AUDIT.md found on 25 Dec for the rebuild's key. That file's Amendments 1-2 (frozen
25 Dec, applied to the rebuild's open key by proto/rank/learn1_key.py) are used here unchanged: one rule, one version, no new reading.

Scope: the 40 official sites behind the practice number 11 / 40 (base_v1, with the 15 start-in-rain storms from bw0_v1). Open storms only;
no held-out, sealed or frozen-38 label file is read. No label file is changed. Script: proto/label_audit1.py; rows: label_audit1/rows.csv.

## Result (old and new side by side; no earlier mark moves)
| practice key | official sites | 3 % hits | red-line hits |
|---|---|---|---|
| as scored until now | 40 | 11.0 | 1 |
| frozen rules A1-A2 | 14 | 2.0 | 0 |

- Out of the official point key: 26 rows. 10 SeeClickFix-linked rows go to crowd (A1a: beavers at a bridge, a dead raccoon, leaves on a
  catch basin, a drain lid and others); 6 NWS wind or snow reports drop (A1b); 10 have no point both blind readers agree on (A2 road only,
  among them EV20150531-004 Bent Road and the 2 Mar 2018 Sudbury closures).
- Re-placed by the two blind readers (A2 moved, matched again within 30 m of the road lines learn1_key.py uses): 9. The 3 hits among them
  are lost at the true crossing: EV20150531-003 and EV20150929-003 (Route 9 at Route 126, stored 3 km west; the second was the only red-line
  hit), EV20180814-001 and EV20240625-004. Hits at moved rows are read as yes / no (any road of the new place in the top 3 %).
- 4 approximate rows were never shown to the readers and stay as stored (one of them is a hit, EV20240109-004).
- So the 11 / 40 practice number was mostly made of non-floods and wrong pins. On a true key the model finds 2 of 14 official places at 3 %.
  Small counts; read as a warning about the practice set, not as a new rate.

## The held-out 26.8 % (33 / 123)
Checked from code and file names only, no label contents: the 123 sites are the published labels (98) plus 25 written-record sites from
proto/data/audit_<storm>.csv (docs/proto/audit/DATA_REASSESS.md). proto/labels_audit.py builds those from the event database's sites.csv,
which proto/events_build.py writes, through the same load_lsr rule. So part of the held-out key may hold non-flood NWS reports too.
Correction (31 Dec 20:05Z, from the autopilot's 20:00Z note): that check has already been done. The rebuild read the 23 sealed storms
once, on 31 Dec 11:12Z, on both keys (rebuild branch, flood/results/sealed_look.json and flood/rules/sealed.md). As the autopilot reports
it, not re-opened here: the old model gives 26.8 % on the old key of 123 and about 36 % on the clean key of 69 places read by two blind
readers. 26.8 % stays the registered number for the old key, with the clean number beside it. Nothing there is opened or scored again.

## Still to do (fixed now)
1. The 4 unreviewed rows: the rebuild's blind readers already placed them (its open_clean key), so their answers are used, no new reading.
2. The NWS type rule goes into proto/events_build.py as an opt-in for any new key (the old key stays reproducible).
3. Storm tiers and the frozen 38 were picked with the same event database. Before anything is ever scored on the 38, the same text rule
   is applied to their labels by a blind reader, with no scores in view. Not done now.
4. Every practice result from here is shown on both keys, and split by reporter (official vs city-app reports), because one total mixes
   two different things. No 3 % gain or loss is claimed from the key change; 26.8 % stays the registered number on the old key.

## Which key is quoted (31 Dec 20:05Z)
The rebuild also re-read the open key (flood/truth/open_clean.json, 53 places in 33 storms). Its rule keeps city-app reports (311) as
places; this file's frozen A1a sends SeeClickFix-linked rows to crowd. Both are kept for now and always named: 'frozen A1-A2 practice key'
for this file, 'rebuild open_clean' for the other. The autopilot adds (KEY_MIX1, after the fact): on open_clean 38 of 53 places are
city-app reports, 35 of them in Fitchburg and Worcester; the old model finds 5.2 of those 38 and 3 of the 15 official ones at 3 %.

## Steps 1 and 2 done (31 Dec 22:10Z)
- Step 1: the 4 rows the frozen readers never saw take the rebuild readers' answer (open_clean, place kind only, saved in
  label_audit1/rebuild_readers_4.json): EV20150531-001 and EV20221222-003 are road only, EV20180814-003 and EV20240109-004 are not in that
  key. All 4 leave the point key. Rows moved to the same crossing in one storm now count as one place, as the key builder does.
- Frozen A1-A2 practice key, final: 7 official places in the practice storms; the old model finds 1 of 7 at 3 % (EV20160729-002), red-line
  0. The old key gave 11 of 40 and 1. Too few places for any rate: the practice set can no longer judge a change on official places alone.
- Step 2: opt-in EVENTS_NWS_FLOOD_ONLY=1 in proto/events_build.py load_lsr: only FLOOD / FLASH FLOOD types become flood reports, rain
  reports stay rain totals, every other type is left out. Default unchanged, so the old key stays reproducible.
- What follows: practice results are shown on the old key, the frozen key and the rebuild's open_clean (53 places, official and city-app
  apart), with length x cars and the two fair scores beside (OFFICIAL_POOL1, from the rebuild).

## Practice results on three keys, by reporter (KEY_COMPARE1, 1 Jan 00:20Z; proto/key_compare1.py, label_audit1/key_compare1.json)
Old model (base_v1, the 15 start-in-rain storms from bw0_v1, 62 storms), places hit at 3 % (yes / no), beside the plain list length x cars:

| key | reporter | places | old model | length x cars |
|---|---|---|---|---|
| old | official | 40 | 11 | 16 |
| old | crowd | 195 | 13 | 24 |
| frozen A1-A2 | official | 7 | 1 | 5 |
| rebuild open_clean | official | 15 | 3 | 10 |
| rebuild open_clean | city app | 38 | 4 | 1 |

- On official places the plain list of long, busy roads beats the old model on every key. The old model is ahead only on city-app
  reports on the clean key (4 against 1), nearly all in Fitchburg and Worcester. Matches the rebuild's own reading (3 of 15 official).
- The rebuild's two fair scores (similar traffic, by length) are defined there (traffic_groups.json) and are not recomputed here.
- Post hoc, small counts, roads repeat across storms. No score changes; 26.8 % stays the registered number on the old key.

## The two fair scores (1 Jan 01:30Z; same script, as the rebuild's flood/score.py hits(); traffic groups copied from the rebuild)
Old model against length x cars, hits at 3 %: all roads / similar traffic (top 3 % inside each traffic group) / by length (top 3 % of
road length). Ties broken at random five times and averaged, so the 'all roads' column can differ a little from the yes / no table above.

| key | reporter | places | old model | length x cars |
|---|---|---|---|---|
| old | official | 40 | 11.0 / 7.2 / 6.6 | 16.0 / 7.2 / 5.0 |
| old | crowd | 195 | 13.4 / 13.0 / 6.2 | 24.0 / 31.0 / 6.0 |
| frozen A1-A2 | official | 7 | 1.0 / 0.8 / 0.0 | 5.0 / 2.0 / 0.0 |
| rebuild open_clean | official | 15 | 3.4 / 3.8 / 2.0 | 10.0 / 4.0 / 2.0 |
| rebuild open_clean | city app | 38 | 4.2 / 5.2 / 2.2 | 1.0 / 10.0 / 0.0 |

- On the fair scores the old model is level with length x cars on official places (7.2 and 7.2 among similar traffic on the old key,
  3.8 and 4.0 on open_clean; by length 6.6 against 5.0 and 2.0 against 2.0). It loses on all roads. So the old model's water adds no
  clear skill over traffic and length on official floods. The rebuild reports its own ranking +18 among similar traffic and +27 by length
  over length x cars on its official keys; that is where the water helps, not in the old model.
- Post hoc, small counts, universes differ slightly from the rebuild's. No score changes; 26.8 % stays the registered number.

## Gained, lost and overlap (1 Jan 03:05Z; same script, all-roads column)
| key | reporter | places | both | old model only | length x cars only |
|---|---|---|---|---|---|
| old | official | 40 | 6.0 | 5.0 | 10.0 |
| old | crowd | 195 | 4.0 | 9.4 | 20.0 |
| frozen A1-A2 | official | 7 | 1.0 | 0.0 | 4.0 |
| rebuild open_clean | official | 15 | 3.0 | 0.4 | 7.0 |
| rebuild open_clean | city app | 38 | 0.0 | 4.2 | 1.0 |
- The two top 3 % lists share only 484 of 8,738 roads (5.5 %) over the 62 storms, yet on the old key 6 of the old model's 11 official
  hits are also in the plain list. On the clean keys almost every official place the old model finds, the plain list finds too; its own
  finds are city-app reports. No verdict changes.

## REPEAT_KEY1 on the practice keys (1 Jan 13:10Z; proto/repeat_key1.py, label_audit1/repeat_key1.json; marks set by the autopilot before reading)
Share of places whose longest road has a 15 cm hollow in the 2 m ground (the rebuild's dips), against 40 roads of the same HUC12 basin,
same kind (numbered or not) and length within a third, none in a key; one-sided p from 10,000 draws.

| key | reporter | places used | with a hollow | expected | p |
|---|---|---|---|---|---|
| old | official | 39 | 17 | 14.0 | 0.19 |
| old | crowd | 181 | 47 | 57.0 | 0.96 |
| rebuild open_clean | official | 15 | 11 | 5.7 | 0.003 |
| rebuild open_clean | city app | 38 | 17 | 12.7 | 0.09 |
- Mark (1) does not hold (the checked official places sit in hollows about twice as often as their controls, p 0.003; city-app places only
  weakly, p 0.09), so the item closes with these numbers and MEASURE.md is not changed. On the old key neither reporter shows it, which
  fits its many non-flood rows. The headline measure does not change.

## DESIGN_VS_STORM1 (1 Jan 16:10Z; proto/design_vs_storm1.py, label_audit1/design_vs_storm1.json; descriptive, no mark)
The old model's fixed 10-year design map (DESIGN1, roads_10yr.csv; unlisted roads dry) against its own storm runs, top 3 % per storm:

| key | reporter | places | storm run | fixed 10-year map | length x cars | storm only | map only |
|---|---|---|---|---|---|---|---|
| old | official | 40 | 11.0 | 13.0 | 16.0 | 3.0 | 5.0 |
| old | crowd | 195 | 13.4 | 19.0 | 24.0 | 10.0 | 15.6 |
| rebuild open_clean | official | 15 | 3.4 | 6.0 | 10.0 | 0.4 | 3.0 |
| rebuild open_clean | city app | 38 | 4.2 | 7.0 | 1.0 | 3.2 | 6.0 |
- The storm's own rain does not help the old model: its fixed map finds more places than its storm runs on every key. In the rebuild the
  storm run beats its fixed map on Sep 2023 (13 won, 3 lost). Descriptive; nothing changes on the live site; 26.8 % untouched.
- Won / lost and a range (1 Jan 17:05Z, same script; 95 % range redrawing whole storms): fixed map minus storm run, per 100 places:
  old key official +5.0 (-4.5 to +15.4; map only 5, storm only 3); clean key official +17.3 (-2.5 to +41.3; 3 against 0.4); old key crowd
  +2.9 (-1.9 to +7.6; 15.6 against 10.0); city app +7.4 (-9.1 to +19.6; 6.0 against 3.2). Every range includes 0: can't tell. The map is
  never behind, but nothing in the ranking changes on this.

## Ranges for every row (1 Jan 21:05Z; key_compare1.json 'model minus list per100'; 95 % range redrawing whole storms)
Old model minus length x cars, per 100 places: all roads / similar traffic / by length. A row counts as different only when its range
leaves out 0 (marks proposed by the autopilot 21:00Z and used here).

| key | reporter | all roads | similar traffic | by length |
|---|---|---|---|---|
| old | official | -12.5 (-32.4 to +5.3) | 0.0 (-14.9 to +14.1) | +4.0 (-11.4 to +16.9) |
| old | crowd | **-5.4 (-10.7 to -0.6)** | **-9.2 (-15.2 to -2.9)** | +0.1 (-2.5 to +2.8) |
| frozen A1-A2 | official | **-57.1 (-85.7 to -28.6)** | -17.1 (-66.7 to +26.7) | 0.0 |
| rebuild open_clean | official | **-44.0 (-68.8 to -18.6)** | -1.3 (-41.3 to +32.1) | 0.0 (-26.7 to +28.6) |
| rebuild open_clean | city app | +8.4 (-2.5 to +22.5) | -12.6 (-25.0 to +1.1) | +5.8 (0.0 to +15.2) |
- Different (bold): on all roads the plain list is ahead of the old model on the two checked official keys and on the old crowd rows.
  Among similar traffic and by length no official row can be told apart: the old model is level with traffic there, not ahead.
- Nothing live changes; no held-out storm opened; 26.8 % stays the registered number. LABEL_AUDIT1 step 4 is done.

## DESIGN_VS_STORM2 (2 Jan 2027 00:10Z, report only; proto/design_vs_storm2.py, design_vs_storm2.json)

Layout written first: same count (top 3 %) and each one's own closed-road count, length x cars at each count. Practice storms, open only.
Over 62 storms the storm runs close 121 roads in all; the 10-year map closes 5,122 of the same storms' roads (about 1.8 %).

| key / reporter | places | 3 %: storm / map / L x C | own count: storm (121) / L x C | own count: map (5,122) / L x C |
|---|---|---|---|---|
| old / official | 40 | 11.0 / 13.0 / 16.0 | 1.0 / 1.0 | 9.0 / 8.0 |
| open_clean / official | 15 | 3.4 / 6.0 / 10.0 | 0 / 0 | 3.0 / 7.0 |
| old / crowd | 195 | 13.4 / 19.0 / 24.0 | 0 / 0 | 8.0 / 10.0 |
| open_clean / city app | 38 | 4.2 / 7.0 / 1.0 | 0 / 0 | 3.0 / 0 |

Reading: at their own counts the map is far ahead of the storm runs only because the storm runs close almost nothing; at the map's count
length x cars finds about as many official places (8 vs 9, 7 vs 3). The rebuilt 10-year map (roads_10yr_v3.csv, HELPER_AGE1) gives the
same map columns (13 / 9; 6 / 3; 19 / 8; 7 / 3). No mark; nothing changes.
