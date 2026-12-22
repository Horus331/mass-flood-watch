# HOLLOW1 result (22 Dec 2026 15:33Z): 216 roads in deep closed hollows; 9.7 % have a written record, so they get a flag, not an outlet rule

Run: GitHub Actions hollow1.yml (proto/hollow1.py), reads only. Files: HOLLOW1.json, HOLLOW1.csv, HOLLOW1.png.
District elevation at 20 m, 31,292 crossings notched as the model does; 367,336 closed hollows, 2,954 deeper than the 4 m breaching cap.

| check (PREREG_HOLLOW1.md) | result |
|---|---|
| (a) Ash Street, Clinton on the list | yes (25330 and 25331: hollow 5.1 m deep, 11 ha, 0.53 km2 drains in; 0.86 m from 30 mm of runoff at 20 m, 1.18 m in ASH1 at 10 m) |
| (b) share of the 52,698 scored segments | 216 = 0.41 %, under 1 %: the 20 m grid is not flooding the list with false hollows; 14 of the 216 drain more than 5 km2 (river-like) |
| (c) listed segments with a written record | 21 of 216 = 9.7 %, under 10 % (just) |
| (d) frozen final-test storms read | none (366 report rows of those storms skipped) |

Decision, as written before the run: the listed roads are treated as elevation-map hollows of unknown drainage. In the design-storm list
they get a "closed hollow, unverified" flag; no outlet rule, no model change.

Descriptive (not part of the checks): most listed segments sit high on the side of their hollow; only 21 would get 30 cm or more if the
2-year runoff pooled, in 4 hollows. 6 of those 21 have a written record, all in one hollow: Shrewsbury Street / Fantasia Drive / Demarco
Terrace / Lyon Street in Worcester (31 ha, 4.3 m deep). That spot floods for real; the flag labels it and does not remove it. The other
three (Ash Street, Clinton; an unnamed road in Southborough; Wells Court, Leominster) have no record. 5 of the 52 hollows have any record,
4 of them in central Worcester.

Next: carry the flag into the design-storm list (DESIGN3) when that list is written, after the 24 Dec storm is scored.
