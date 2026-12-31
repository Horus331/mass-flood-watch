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
LABELS_OPEN_AUDIT.md already fixes what happens: the same frozen rule is applied to the held-out labels by script inside the one 5-7 Jan
run, beside 33 / 123 on the old key, with no held-out score looked at before. Nothing is done to it here.

## Still to do (fixed now)
1. The 4 unreviewed rows go to two blind readers with the existing tool (proto/rank/place_tool.py), text only, no scores in view.
2. The NWS type rule goes into proto/events_build.py as an opt-in for any new key (the old key stays reproducible).
3. Storm tiers and the frozen 38 were picked with the same event database. Before anything is ever scored on the 38, the same text rule
   is applied to their labels by a blind reader, with no scores in view. Not done now.
4. Every practice result from here is shown on both keys. No 3 % gain or loss is claimed from the key change; 26.8 % stands as the
   registered number until the 5-7 Jan run reports both.
