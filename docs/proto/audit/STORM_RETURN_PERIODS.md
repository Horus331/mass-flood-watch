# How rare was the rain? Atlas 14 return periods for the held-out sites and the catalogued storms (1 Dec 2026)

Descriptive only; nothing scored or tuned. Script `proto/storm_return_periods.py`; numbers `storm_return_periods.json`; grids
`data/atlas14/na14_d3_pds.npz` (NOAA Atlas 14 Vol. 10, partial-duration series). Return period interpolated in log(T) between 1 and 100 yr.
Storm totals are read against the 24-h depth (approximation; a storm longer than 24 h looks rarer than it is). Locked storms are not included.

District 3 median Atlas 14 depths: 1-h 24 mm (1 yr), 42 mm (10 yr), 63 mm (100 yr); 24-h 66 mm (1 yr), 126 mm (10 yr), 197 mm (100 yr).

## The 28 held-out report sites with radar rain (`docs/proto/district/MISSES_TABLE.md`, at each site's own Atlas 14 cell)
- **12 of 28 sites were reported under rain below the 1-year level in both the peak hour and the total** (all 5 Jul 2021 Worcester/Millbury
  sites, all 5 Jul 2023 sites, Oxford Sep 2022, Hopkinton Aug 2023). Roads flooded or closed under ordinary rain point to local causes
  (blocked or undersized drains, low spots) that a rainfall-driven model without drainage detail cannot see.
- Sep 2021 (5 sites): peak hour below 1 yr, total ~5 yr: a long, steady storm. The model's 2 caught sites in that storm are Worcester.
- Only 3 sites saw a rare peak hour (≥ 10 yr): Webster Sep 2022 (75 mm in one hour, > 100 yr, two sites) and Marlborough Aug 2023 (47 mm,
  ~15 yr). The model missed all three: very intense rain at a site is not by itself enough for the 20 m model to put water on the road.

## The 25 catalogued District 3 storms (box values, District median depths)
- The calibration storm (Sep 2023: > 100-yr peak hour, ~80-yr total) and the other development storm (Aug 2021, > 100-yr hour) are the rarest.
- Held-out storms range from < 1 yr to > 100 yr (Sep 2022 hour). This matches the earlier finding that skill is a large-storm skill
  (`docs/proto/parity/BIAS_BY_STORM.md`), now with a return-period scale.

Use: context for the papers and the advisors ("reported under 1-year rain"), and for the forward test (report each new storm's return period).
Any use of return periods inside the model or a scored rule needs its own pre-registration.
