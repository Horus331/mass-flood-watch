# PAST1 result (25 Dec 2026): "flooded before" is strong but does not pass all checks; not a LEARN1 input

Checks: `PAST1_PREREG.md` (committed before the run, 755d80e1f). Script `proto/rank/past1.py`; numbers `PAST1.json`; figure `PAST1.png`.
Open storms only (53 storms, 200 sites at 150 m; 3 % of roads flagged by construction).

| ranking | all 200 sites | 30 sites outside Fitchburg and Worcester |
| --- | --- | --- |
| flood model + traffic | 12.0 % | 20.0 % |
| static hazard + traffic | 13.0 % | 16.7 % |
| flooded before (alone) | 25.1 % | |
| flooded before, then traffic | 31.3 % | 36.7 % |
| flooded before, then model + traffic | 31.5 % | 23.3 % |

1. Control reproduces 24.8 hits on 219 sites: **pass**.
2. History-first minus model + traffic, storm bootstrap: +12.9 to +26.4 points: **pass**.
3. Same without Fitchburg and Worcester: 0.0 to +12.5: **not passed** (only 30 sites).
4. Placebo (history shuffled within town and traffic tenth, 200 draws): real 63.0 hits against 95th pct 36.0: **pass**.
5. One count per segment per year: gain keeps its sign (+39 hits): **pass**. No reporter field exists, so that version was not run.

Official sites 38.5 % -> 53.8 % (26 sites); crowd 8.0 % -> 28.2 % (174 sites).
History then traffic minus history then model + traffic: -4.1 to +3.7 points. On top of report history, the flood model adds nothing shown.

Verdict by the rules: check 3 fails, so PAST does not enter LEARN1 as an input. What it shows is still a warning about LEARN1 itself:
170 of the 200 open-storm sites are in Fitchburg or Worcester, most are repeat spots, and a learned ranking can score well by recognising
those roads. The LEARN1 rules (26-27 Dec) therefore get: folds that keep every training label more than 250 m from a test site, a
forward-in-time split, results without the two dev storms, and "flooded before, then traffic" printed beside the stop-rule comparison as a
reference line. The stop rule itself is unchanged.
