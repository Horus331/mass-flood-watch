# DRAIN_EST2 result (25 Dec 2026): does not pass; the drainage estimate stays out of LEARN1

Rules: `DRAIN_EST2_PREREG.md` (committed before the run, 4c6b90875). Numbers: `DRAIN_EST2.json`. Figure: `DRAIN_EST_MAP.png`.

- Target: at least half of the segment's length within 30 m of a mapped drain line (20-81 % of road in the 13 towns).
- Chosen model: shallow boosted trees, mean leave-one-town-out AUC 0.749 (logistic 0.663). Bar 0.75: **not met**.
- Lowest town: Sturbridge 0.590 (bar 0.65): **not met**; Northborough 0.675 and Westborough 0.672 just above.
- Town totals within 15 points: 9 of 13 (bar 10): **not met**. Marlborough 56 % against 81 %, Framingham 52 % against 72 %,
  Mendon 29 % against 47 %, Webster 49 % against 29 %.
- Worcester catch-basin side check: AUC 0.791.

Verdict: neither attempt passes the bar written before it. By the rules, no third target is tried under this name and no drainage
estimate goes into LEARN1. What the inputs can tell (how built-up a road's surroundings are) stays available to LEARN1 through the
impervious share itself, which is now on the LEARN1 input list; it is not called a drainage measure.

Why it fails, as far as the numbers show: towns of the same look pipe their roads differently (Marlborough and Framingham pipe far
more than their impervious cover predicts, Webster and Sturbridge less), and 13 towns are too few to learn that from what we have.
More town maps are the only route: the nine coalition towns behind a password are on the data-requests list, and the four towns
with public web viewers (Medway, Maynard, Sudbury, Wayland) can be read in a browser later (PIPES_VIEWERS1).
