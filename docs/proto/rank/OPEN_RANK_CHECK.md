# OPEN_RANK_CHECK: the open-storm scorer for RANK1 reproduces VOL1 step 2 arm A (2026-12-25 01:50Z)

`python proto/rank/open_rank_check.py check` rescores the 58 open storms of VOL1 step 2 arm A (docs/proto/vol/vol1s2_v1) from their saved
segpd.json, with sites built from the label matches and score_v2's labels (SCORE_AUDIT=1), 150 m clustering, rank_key(p, depth) and the
5 tie seeds.

Result: **pass.** 58 storms, 219 sites, 24.8 site hits at the 3 % budget, equal to VOL1_STEP2 arm A in every storm (0 storms differ).

So any RANK1 candidate ranking can now be scored on the open storms with the same site sets, through `load()` and `hits()`, before it
is read. This is RANK1 prereg item (0); it reads no held-out storm and no 24 Dec storm data.
