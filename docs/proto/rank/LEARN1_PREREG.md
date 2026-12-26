# LEARN1: a road ranking learned from flood reports (pre-registration, written 26 Dec 13:54Z 2026, before any LEARN1 training or scoring)

Why: Mo's call of 25 Dec moved the main line to a ranking learned from real flood reports, with the physics model as one input
(docs/agent/PLAN_3WEEKS.md, 25 Dec revision). This file gathers every rule fixed so far (PLAN_3WEEKS item 6 and its edits, the LEARN1 line
of docs/agent/BACKLOG.md, docs/proto/rank/LABELS_OPEN_AUDIT.md with Amendments 1-2, PAST1.md, DRAIN_EST2.md) into one place and adds what was
still open: the model, the inputs, the folds and the exact pass rule. Nothing here has been run. No held-out label or score has been read.

## 1. Answer key (labels)
- Base: the rebuild task's open key, branch claude/mfw-rebuild-m4iag0, flood/truth/open.json at commit fc01b7d7 (39 storms, 90 sites,
  reading rule flood/truth/RULE.md), scored with that branch's flood/score.py (headline: top 3 % of all roads; traffic-fair: top 3 % inside
  each of ten traffic groups).
- Applied on top, one version, by script (proto/rank/learn1_key.py, to be written; every dropped or moved row listed with id and reason, no row
  deleted): LABELS_OPEN_AUDIT Amendment 1 (source read from the link; NWS flood types only; no water-main rows; Sudbury 2 Mar 2018 closures
  flagged) and Amendment 2 (midpoint-placed official labels re-placed from their own text by two blind readers, else "road only").
- Deadline: if Amendment 2's two blind readings are not complete by 27 Dec 18Z, the key is Amendment 1 only, and the midpoint-placed labels
  are flagged; the main result is then reported with and without the flagged labels, the "without" line first.
- Check 1 (before any training): the number of clean labels and storms is printed, with the power line of section 5. The old key must still
  give 219 sites / 24.8 hits, and 26.8 % (33/123) on the held-out set is quoted, not recomputed, until the one 5-7 Jan run.

## 2. Model
- One model class, fixed now: gradient-boosted trees (scikit-learn HistGradientBoostingClassifier), pointwise, target = road segment holds a
  key site in that storm (1) or not (0). Per storm, all District 3 segments the key scores are rows; negatives are sampled 1 in 50 inside each
  storm (same seed for every arm), weights restore the full count. Score = predicted probability; ties get average ranks.
- Settings chosen only by an inner leave-storm-out loop on the training storms of each fold, from a grid fixed now: max_depth {3, 5},
  learning_rate {0.05, 0.1}, max_iter {100, 300}, min_samples_leaf {20, 100}; the grid is never widened after a result is seen.
- Random seed 1 for everything; the run prints the commit and the key's hash.

## 3. Inputs (all exist for every District 3 segment; none read from a report)
- Physics: the old model's per-storm peak depth and closure probability on that storm's radar rain (flood/baselines/old_model.npz values for
  open storms only), the static hazard score (simple_map), HAND, road slope, stream-crossing flag.
- Exposure: log10 cars a day, road class, road length (so a gain is not only "longer roads catch more reports").
- Surface: C-CAP impervious share within 30 m and 250 m (DRAIN_EST2.md).
- History: "flooded before" = the segment holds a key site in an EARLIER storm only (strictly before the storm being predicted; never the
  same or a later storm), as PAST1 defined it.
- Not an input: the "town has a pipe map" indicator; it is the placebo control of section 4.

## 4. Folds and controls
- Main folds: leave one storm out, with no training label within 250 m of any test site of the left-out storm (PAST1 rule).
- Also printed, not part of the pass rule: a forward-in-time split (train on storms before 2022, test on 2022 on); a run without the two dev
  storms; the result without the Sudbury 2 Mar 2018 closures.
- No-water reference lists (scored on the same key and folds): busy roads (traffic), static + traffic, road length, length x raw cars
  (baselines/length_traffic.npz), length x log10 cars; and the reference line "flooded before, then traffic".
- Placebo for any drainage or street-sag input: random order inside "sag in a town with a pipe map"; such an input counts only if it beats the
  placebo's 95th percentile on both scores.
- Beside every number: red-line rate, % of roads flagged, and the 3 %-of-road-length hit rate (LEN_BUDGET1); the length budget is printed,
  not a pass condition.

## 5. Pass rule (stop rule of 25 Dec 11:28Z with its edits)
LEARN1 passes only if BOTH:
- (a) headline (top 3 % of all roads): it beats the BEST of busy roads, static + traffic, road length, length x raw cars and length x log10 cars;
- (b) traffic-fair score: it beats the BEST of busy roads, road length, length x raw cars and length x log10 cars (bar on the present key: 21.3 %);
each with a storm-bootstrap 95 % interval of the difference (5,000 draws, storms resampled) that excludes 0. If it fails either, the report
opens with "this road is not working either" and says which part failed. Power printed beside the rule: on the cleaned open key (about 90
sites, SE about 3.9 points) a true +5 passes about 25 % of the time, +8 about 54 %, +10 about 73 %; so a miss reads "not shown with this few
flood labels", not "proven useless".
Then, and only then, one held-out run 5-7 Jan: the same rule on the held-out storms, the clean-key baseline computed inside that run beside
33/123 on the old key; 32 % on the old key stays Mo's line for a real gain.

## 6. What this cannot show
One District, 39 open storms, about 90 sites: a pass is a first sign, not a product claim; reports follow traffic and people, which the
traffic-fair score only partly removes; the physics input is the old model, whose rain was about 1.9 times too high in the 24 Dec storm
(Op note 78), so a weak physics importance may be the rain, not the idea.

## Amendment 1 (26 Dec 14:52Z, before any training; autopilot 15:00Z lead from the rebuild's 14:48Z look)
The rebuild found that water adds nothing visible to road length and cars on the 90 open spots (gain per report -0.09, range -0.30 to +0.12,
its own reading). As written, LEARN1 could pass on traffic, length and history alone and be read as a win for the flood model. So:
- Arm B, "no water": the same folds, seed, grid and inputs, without the old model's per-storm depth and closure probability (static hazard,
  HAND, slope and crossings stay, being terrain). Printed beside the full arm, with the storm-bootstrap 95 % range of full minus B on both
  scores. If that range includes 0, the report says plainly "the flood model's water was not shown to help", even if LEARN1 passes section 5.
- Arm C (printed, not a pass condition): the rebuild's metres of wet road per segment and storm (flood/results/whole_open) as the only
  physics input, in place of the old model's.
- The pass rule of section 5 is unchanged; arms B and C only say where any gain comes from.

## Amendment 2 (26 Dec 14:52Z): more labels, one key (LABEL_MORE1)
The answer key, not the model, is now the limit: docs/proto/events/sites.csv holds 186 placed official reports in 69 storms that are not in
the open key, the existing test pool or the 38 frozen storms (59 exact, 127 approximate; 121 from 2002-13, 65 from 2014 on; autopilot count,
to reproduce), against 38 official sites in the open key. These may join the training key only through the same script and rules as section 1
(Amendments 1-2 of LABELS_OPEN_AUDIT), built once and shared with the rebuild task, which has the same lead; no second key is made here. They
need the old model's radar-rain runs for their storms before they can be used as physics rows; until then they enter arms B and C only, and
any result with them is printed apart. The frozen and held-out storms stay untouched.

## Key built (26 Dec 17:12Z; before any training, before any held-out score is opened)
proto/rank/learn1_key.py -> docs/proto/rank/learn1_key/ (key_open.json, changes.csv, road_only.csv, summary.json; inputs copied beside it
with hashes: the rebuild's open.json @ fc01b7d7, its readings.csv, the reader packet and both readers' answers). Open storms only; no label
file changed (proto/data unchanged), no row deleted.
- Base: 39 storms, 90 sites (38 official, 52 crowd) from 96 matched report rows.
- Amendment 1: 9 rows dropped, all NWS reports whose event type is not flooding: 7 of 23 Mar 2023 ("HEAVY SNOW", trees down) and 2 of
  5 Aug 2022 ("TSTM WND DMG"). No seeclickfix-linked official row and no water-main row in this key. The 7 Sudbury 2 Mar 2018 rows are flagged.
- Amendment 2: 24 labels went to the two blind readers (22 placed at a road's centre vertex, 2 "Grafton St (Route 122)" labels whose two names
  are one road). Wherever both readers gave a point they gave the same point (11 of 11 pairs, 0 m apart). They differ on 4 labels, all four
  Sudbury 2 Mar 2018 house numbers: reader 1 reached a public geocoder, reader 2 did not, so those 4 go to "road only" by rule 3. Agreement is
  20 of 24 (83 %), under the 90 % mark; rule 3 sends the disagreeing labels to "road only", which is what was done, and the cause is stated
  here rather than re-run. 11 labels moved (Framingham Route 9 x Route 126 now at the crossing, 22 m gap, up to 3.0 km from the old point;
  Worcester Route 20 x Route 122 up to 4.6 km), 14 are "road only" (13 by the readers, plus Groton Route 40 x Route 119, whose new point has
  no scored road within 30 m).
- Result: 34 storms, 65 sites: 13 official, 52 crowd; 1 site flagged (Sudbury 2 Mar 2018), 64 without it. The official share falls from 38
  to 13 sites, so the power line of section 5 is recomputed on 65 sites at the first run and printed beside the result.
- Check 1 parts that can be done now: label files unchanged (the old key's 219 sites / 24.8 hits come from those files, so they hold by
  construction); the Route 9 x Route 126 example re-placed. The held-out key is not read here; it gets the same rule by script at the 5-7 Jan run.
- One key for both tasks (Amendment 2): the rebuild is told through the work log that key_open.json is the shared key.
