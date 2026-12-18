# DRAIN1: a uniform drain-off rate in built-up cells (pre-registration, 18 Dec 2026)

Written before any run with the new setting exists. Literature test 3 of "Model ideas from the literature" (Part 1).

**Source.** Environment Agency (2024), Risk of flooding from surface water: "The default loss rate is 18 mm/hr." (urban areas; the
national default in van Leuwen et al. 2019 is 12 mm/h, quote not captured). The rate stands in for the storm-drain network where no pipe
map exists. Unlike the storm-drain tests already run (inlets, SWMM), it needs no pipe map and reaches every road.

**The change (opt-in, `LF_URBAN_DRAIN_MMH`).** After the deployed constant soak-in (2 mm/h out of the hourly rain excess everywhere), a
further fixed rate is taken out of the hourly rain excess in built-up cells only: cells whose impervious share (the NLCD grid the curve
number already uses) is at least 0.20, water and channel cells excluded (`w9_lisflood.urban_drain`). Every other setting is the deployed
one. Default 0 = the deployed model unchanged.

**Runs** (`proto/turing/plans/drain_v1.json`, `proto/runoff/drain_plan.py`): arms 12, 18 and 6 mm/h, each on the 25 deployed base boxes
(23 held-out storms + sep2023 and aug2021), plus 3 parity reruns of the deployed settings at the same pin (sep2023, jul2021, sep2018).
Scored by `score_v2.py` (published labels) and `relabel_plan` (`score_v2_audit1.json`, published + written records).

**Parity.** Each parity rerun must give the deployed 3 % hits exactly and red-line flags within max(2, 2 %). If not, no verdict: the
deployed arm is rerun at this pin first.

**Checks, per arm, on the 23 held-out storms** (`proto/runoff/drain_eval.py`):
- D1, the headline: 3 % rate with written records at least 5 points above the deployed 26.8 % (at least 39.2 of 123 site hits).
- D2: no held-out storm loses more than one site at 3 % (written records).
- D3: red-line flags no more than 1.10 x deployed, and red-line lift over chance not below the deployed lift.
- D4: the 3 % rate on published labels does not fall (at least 23 of 98).
Reported beside: red-line rate, share of roads flagged, gauge rise error where a box has gauges.

**Decision.** An arm passing D1-D4 is a candidate; if more than one passes, the one with the most 3 % hits with written records, ties to
the lower rate. A candidate then goes to the open storms (as GA3's G5) and a shadow run before anything goes live. If none passes, nothing
changes and the result is recorded. The Atlas 14 2-yr and 10-yr 1-hour rates (about 30 mm/h and more) named in the review are run only if
the 18 mm/h arm does not lower the 3 % rate, since higher rates remove most of the rain from built-up cells.
