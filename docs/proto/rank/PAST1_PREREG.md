# PAST1: does "flooded before" add to the ranking? (checks written 25 Dec 2026, committed 11:49Z in 755d80e1f before the site-level run; a mistyped 11:58Z corrected)

Lead: the autopilot's 25 Dec 11:45Z exploratory label-level read (31.2 % with history first vs 13.4 % model + traffic; model adds nothing
visible on top of history). This file fixes the site-level test before it is run. Open storms only; no held-out or 24 Dec label is read.

- PAST(segment, storm s) = number of labels of OTHER open storms dated more than 14 days before storm s whose matched segments include it.
  Dates from the storm id (evYYYYMMDD). Never a later storm's labels.
- Sites, ties, budget: OPEN_RANK_CHECK (150 m sites, score_v2's 5 tie seeds, top 3 %); arms on the 53 storms with at least 90 % of their
  segments in the District feature table (as RANK1_TABLE).
- Arms: model+traffic = rank(model) + rank(traffic); PAST alone (ties by random seed only); PAST then model+traffic (PAST first, model+traffic
  breaks ties); PAST then traffic; static+traffic (RANK1 control).
- Checks (all must pass for PAST to enter LEARN1 as an input and a control):
  1. model on all 58 storms reproduces 24.8 hits on 219 sites;
  2. PAST-then-model+traffic minus model+traffic: storm-bootstrap 95 % interval (2,000 draws) above 0;
  3. the same with Fitchburg and Worcester sites removed (a site's town = town of its first segment);
  4. placebo: PAST shuffled among segments of the same town and traffic tenth within each storm, 200 draws; real hits above the 95th pct;
  5. PAST counted once per segment per calendar year (repeat reports in one year count once); the gain keeps its sign.
     (No reporter field exists in the label files, so the per-reporter version cannot be run; said so.)
- Reported beside: official and crowd sites apart; % roads flagged is 3 % by construction.
- Reading fixed now: a pass means history of reports finds repeat spots; it does not make the flood model better. If PAST then traffic does
  as well as PAST then model+traffic, the report says the model adds nothing on top of history here.
