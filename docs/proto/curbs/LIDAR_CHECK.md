# Curbs step (a): does the lidar already show the curb step?

Written 13 Dec 2026, before the check runs. District 3 boxes only (L1, L2, W1, M1). Data check: nothing enters the model.

## Question
Mo asked that small features such as curbs count. Before burning curbs into the ground model (step b), check whether the
lidar ground grids already hold them. If they do, burn-in is not needed at that grid size; the question becomes whether the
model keeps them. If they do not, burn-in from the MassDOT Road Inventory is the way.

## Data
- Curbs: MassDOT Road Inventory `Curb` field (docs/proto/curbs/road_inventory_d3.json.gz). Main comparison: `Curb = 3`
  (curb both sides) against `Curb = 0` (no curb). Codes 1 and 2 (one side) are reported but not used, because the side is not known.
- Ground: USGS 3DEP 1 m bare earth (HF data/finegrid/<box>_1m.npz) and MassGIS 2021 0.5 m lidar (same tiles as
  finegrid/inputs/lidar05_tiles.json).

## Method (proto/curbs_lidar.py)
Cross-sections every 15 m along each road piece, at least 12 m from its ends, at right angles to the road line, out to
half the paved width + 6 m on each side. Half width = `Surface_Wd` (feet) x 0.3048 / 2; pieces with no width are skipped.
Per side:
- **Step S**: the largest rise over one grid cell (z(o + res) - z(o - res)) moving outward, searched from half width - 2 m to half width + 4 m.
- **Ridge H**: highest ground in that window minus the median road surface between 2 m and 0.5 m inside the edge
  (a positive H holds water on the road).

## Rule (fixed now)
At a grid size, the lidar **shows curbs** when, in at least 2 of the boxes with 30 or more cross-section sides in each class:
1. median S at `Curb = 3` minus median S at `Curb = 0` is at least 0.05 m, and
2. at least half of the `Curb = 3` sides have S of 0.10 m or more.

Otherwise the lidar does **not** show curbs at that grid size, and step (b) burn-in goes ahead with its own pre-registered box test.

## What it does not decide
It does not change the model. The 20 m model grid cannot hold a curb either way; this only decides the 1 m and 0.5 m boxes.
