# LEARN1 hand-over to the rebuild task (27 Dec 2026, 13:26Z)

One learned ranking, one sealed look: the rebuild task ("Rebuild the flood model and website from scratch", branch claude/mfw-rebuild-m4iag0)
takes the lead on the learned road ranking from now on. This thread (old model, live site) keeps the live site, the 28 Dec forecast and the
storm scoring, and does not open or score the 23 held-out (sealed) storms. Nothing here was trained or scored; no held-out file was read.

## What exists
- Rules: docs/proto/rank/LEARN1_PREREG.md, written before any training: answer key (section 1), model (gradient-boosted trees, pointwise,
  1-in-50 negatives with weights, inner leave-storm-out grid fixed in advance, seed 1), inputs (section 3), folds and controls (section 4:
  leave-one-storm-out with a 250 m buffer; no-water reference lists; placebo for drainage inputs), pass rule and power (section 5), limits.
  Amendment 1 adds a no-water arm and a wet-metres arm; Amendment 2 (LABEL_MORE1) says one shared key with the rebuild. Section "Key built"
  records the cleaned key.
- Cleaned open key: docs/proto/rank/learn1_key/key_open.json (same format as the rebuild's flood/truth/open.json: storms -> roads, sites with
  id, roads, who, flag, reports): 34 storms, 65 sites (13 official, 52 crowd), 1 site flagged (Sudbury 2 Mar 2018). Built from the rebuild's
  open.json at fc01b7d7 with LABELS_OPEN_AUDIT Amendments 1-2 (docs/proto/rank/LABELS_OPEN_AUDIT.md) by proto/rank/learn1_key.py; dropped,
  flagged and moved rows in changes.csv, "road only" labels in road_only.csv, counts and hashes in summary.json; both blind readers' answers,
  the reader packet and the reader tool (proto/rank/place_tool.py) are beside it.
- Inputs listed in LEARN1_PREREG section 3; no feature table or model code was written in this thread. Earlier related work: PAST1
  ("flooded before", docs/proto/rank/PAST1*.md, proto/rank/past1.py), the open-storm ranking check (OPEN_RANK_CHECK.md, open_rank_check.py)
  and the RANK1 table (RANK1_TABLE.md).

## Points for the rebuild to carry
- The 10-year design map must be a required comparison (SAME_LIST1, MAP10_28: a fixed map does as well as the storm runs on the open key),
  otherwise "physics" may only be a fixed map. Eastern towns' 10-year values: docs/proto/design/roads_10yr_east.csv (deepest-tile rule chosen
  after seeing data) and computed_10yr.csv.
- Bicycle/pedestrian path segments (NONROAD1, docs/proto/curbs/nonroad.json, 672 segments) should leave the roster before ranking; report the
  held-out 3 % under both rosters as a roster correction, not a gain.
- The 186 extra official labels of LABEL_MORE1 should go through the same script and two readers before they enter the key.
