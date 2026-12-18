# LIT1: three literature tests on the deployed held-out runs (pre-registration)

Written 18 Dec 2026, before any per-segment output of the deployed runs was read for these tests. No new model run and no model change.
Source of the ideas: the literature review "Model ideas from the literature: what we haven't tried yet" (Part 1, tests 1, 2 and 4).

## Data

- Runs: the deployed inflow_v1 base runs (the runs behind the headline), 23 held-out storms (`inlets_plan.DECISION`) plus the two
  development storms (sep2023, aug2021, used only to fit test C). Their per-segment closure chance and peak depth are dumped on Turing by
  `proto/lit/segpd_dump.py` (plan `proto/turing/plans/lit_v1.json`) to `docs/proto/lit/segpd/<run>/segpd.json`.
- Segment universe, road points and label sites: the local parity catalogue run of the same storm through `score_v2.load_run`, as in
  `proto/static_compare.py`. Sites are labels joined within 150 m. Two label sets: published (98 sites) and published + written records
  (`SCORE_AUDIT=1`, 123 sites).
- Top 3 % = `round(0.03 x n)` segments per storm by `score_v2.rank_key(p, depth)`, ties broken over 5 random seeds and averaged.
- Check before any result is used (stop if it fails): per storm the segment count equals the dump's `n_segments`; the dumped p and depth
  ranked this way give 23/98 and 33/123 (the deployed score_v2 numbers), and the red line (p >= 0.5) gives the deployed flag counts.

## Test A. Closure depth 15, 30 and 50 cm

Literature: Wing et al. (2017) and Woodwell (2025) use 15 cm; the deployed rule uses 30 cm (`p_close = Phi((d - 0.30) / 0.10)`).
For t in {0.15, 0.30, 0.50} m: `p_t = Phi((d - t) / 0.10)`, rank by `rank_key(p_t, d)`, red line `p_t >= 0.5`.
Report for each t and label set: 3 % rate, red-line rate, share of roads at the red line, red-line lift over chance.
Expected before looking: the 3 % rate barely moves, because the ranking already orders by depth (only rounding ties of p change).
Decision: the deployed 30 cm stays unless another depth raises the red-line rate by 5 points or more with written records (123 sites)
while flagging no more than twice the deployed share of roads. A pass is a proposal to Mo, not a live change.

## Test B. Match-distance (tolerance) curve

Literature: Drews et al. (2023) probe agreement over spatial scales; Pappenberger et al. (2007) give partial credit by distance.
A site counts as hit when a top-3 % road lies within r of any of its reports, r in {0, 20, 30, 50, 100, 150} m. r = 0 means the single
nearest road segment to the report. Sites, ranking and flags are the same at every r; only the match radius changes. Each rate is shown
beside its chance rate (`score_v2.chance_hit` with the site's segment count at that r), because a wider radius lifts both.
Partial credit: each site scores 1 when its nearest flagged road point is within 20 m, falling linearly to 0 at 150 m.
This is a reporting test. The headline keeps the published strict 30 m matches whatever the curve shows.

## Test C. Model depth inside H x V x C classes

Literature: Versini, Gaume and Andrieu (2010), four susceptibility classes for road sections.
Static score: bench_v3 B6 as in `proto/static_compare.py`. Classes: B6 = 0, then terciles of the non-zero B6 values (4 classes).
Depth bins: 0, (0, 0.15], (0.15, 0.30], > 0.30 m (4 bins). For each scored storm, each of the 16 cells gets its closure share from the
other 24 storms only: (site segments in the cell + 50 x pooled share) / (segments in the cell + 50). Roads are ranked by their cell's
share, then by `rank_key`. Fitting and scoring use the same label set. Terciles are also fitted on the other storms only.
Report the 3 % rate for both label sets beside the model and the static score, with a paired 95 % interval (2000 bootstrap draws over
storms) for the difference from the model.
Decision: a candidate for a shadow run only if it is at least 5 points above the model with written records (33/123 = 26.8 %) and the
paired interval excludes zero. Otherwise it is recorded and nothing changes.

## Not part of LIT1

The drain-off rate test and the 2/25/50/200/500-year ladder need new runs and get their own pre-registrations.
