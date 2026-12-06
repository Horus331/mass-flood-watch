# P1 diagnostic: why the 0.5 m grid closes more (reporting only)

Follows RESULT_P1.md §3. Read-only comparison of the finished 1 m and 0.5 m runs at the fixed 10 m road points
(`proto/finegrid_diag05.py`, `finegrid.slurm STEP=diag05`, Turing CPU, 6 Dec 2026; outputs `docs/proto/turing/finegrid/<box>_diag05.json`).
1 m runs: L1, L2 on 3DEP; M1, W1 on the MassGIS 2021 lidar (2 x 2 means of the 0.5 m grid), so the lidar survey is the same as at 0.5 m
in M1 and W1. Nothing here changes a rule, a setting or the grid decision.

## Segments closed at 0.5 m but not at 1 m: 34 (L2 5, L1 1, M1 10, W1 18)

- **30 of 34 reach 30 cm in the first saved half hour (0.5 h)**, before the rain-onset hour that the closure depth uses as its start-up
  reference (L2 4.0 h, L1 3.0 h, M1 7.0 h, W1 1.0 h). L2 has no stream inflows, so that water is not rain or nested flow: it is water the
  model starts with (open water, burnt channels) spreading in the first half hour. In W1 the onset is 1.0 h, so there the margin is one snapshot.
- **19 of 34 have their deepest point on, or within 2 m of, a cell where the model terrain is cut below the lidar** (burnt channel,
  crossing notch or breached depression; 17 by more than 1 m, up to 10 m on the unnamed L2 segment off Wachusett St and 7.4 m on
  Oleary Rd). The same cuts exist at 1 m; the water standing in them is deeper at 0.5 m (e.g. L2 unnamed segment 1.8 -> 5.9 m,
  May St 1.5 -> 4.8 m, Farm Rd 0.42 -> 4.5 m).
- 31 of 34 meet at least one of the two conditions.
- Start-up water itself is larger at 0.5 m: road points with >= 30 cm in the start-up snapshot L1 84 -> 151, M1 0 -> 30,
  W1 191 -> 875 (L2 14 -> 15). Road points at >= 30 cm within the first hour: L2 22 -> 144, L1 99 -> 168, M1 31 -> 133, W1 208 -> 962.

## Reading

The extra 0.5 m closures come mostly from water present before the rain and from water standing in cut terrain cells (channels,
notches), i.e. from how the inputs are prepared at 0.5 m, not from street-scale rain water. This supports the frozen rule's answer
(10 m) as the working grid for P2-P4. Whether the 0.5 m start-up and cut-cell handling should be fixed and the step re-run is a
separate question (it would need an amendment before any run) and Mo's call.
