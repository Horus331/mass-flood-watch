# DRAIN_EST1: one drainage-strength estimate for every District 3 road (rules, 25 Dec 2026, written before any fit)

Mo asked on 25 Dec for a street-drainage layer: use the pipes we hold, add public ones we lack, and handle the gaps practically.
The gaps cannot be filled with an average pipe size: a uniform design drain (DRAIN1, 23.6-23.9 % against 26.8 %), the MassDOT
inlet sink (INLETS) and the generic design drains already lowered the score. So this is not pipe capacity in the physics.
It is one number per road segment, made by the same rule in every town, that enters the learned ranking (LEARN1) as one input.

## Data (state on 25 Dec 2026)
- Pipe layers held: 13 towns with a whole-town public drain network (Ashland, Fitchburg, Framingham, Gardner, Leominster,
  Marlborough, Mendon, Northborough, Pepperell, Sturbridge, Webster, Westborough, Westford), from `data/drainage/`.
  Worcester holds catch basins only (21,735) and Dunstable is partial: neither is used for training.
- The 38 towns the 14 Dec audit had not checked were searched on 25 Dec (web search, town pages; nothing downloaded, nobody
  contacted): no anonymous public layer was found. Nine (Charlton, Dudley, Hopedale, Oxford, Paxton, Rutland, Southborough,
  Uxbridge, West Boylston) keep theirs in the Central MA Regional Stormwater Coalition viewer, which needs a password; that goes
  on the data-requests list, it is Mo's to ask. Medway, Maynard, Sudbury and Wayland have public web viewers whose service
  addresses could not be read from here; Harvard and Millis have PDF maps only.
- Inputs that exist for every segment: C-CAP 2016 impervious share at 20 m (`data/imp/ccap2016_d3_20m.npz`), slope, height above
  nearest drainage (HAND), distance to stream, road class, traffic (AADT), segment length (all from the District 3 feature table),
  road length within 500 m (from `docs/graph_segments.json`).

## Target
A segment is "piped" when any point of it (densified to 10 m) lies within 30 m of a mapped drain line, the same rule as
`PIPE_COVERAGE.md`. Culverts, ditches and outfalls do not count.

## Inputs (fixed now)
Impervious share within 30 m of the segment, mean impervious within 250 m and 1 km of its midpoint, slope, HAND, distance to
stream, road class, log traffic, log length, road km within 500 m. No town name, no "town has data" flag, no coordinates, so the
estimate cannot simply learn which towns publish maps.

## Fit and test
- Logistic regression (standardised inputs) and a shallow gradient-boosted tree model (depth 3, 200 trees, learning rate 0.05).
- Test: leave one town out. Each of the 13 towns is predicted by a fit on the other 12.
- Choice: the model with the higher mean leave-town-out AUC. The chosen model is refit on all 13 towns and applied to every segment.

## Pass bar (set before the fit)
Both must hold, else the estimate does not go into LEARN1 and the report says so:
1. Mean leave-town-out AUC at least 0.75, and no town below 0.65.
2. The predicted piped share of road length is within 15 points of the mapped share in at least 10 of the 13 towns.
A catch-basin side check (Worcester, held out of every fit): AUC of the estimate against "within 30 m of a mapped catch basin"
is reported; it is not part of the bar.

## Use in LEARN1 (rules for later, not decided here)
- One input, `drain_est`, with a with/without comparison on the open storms.
- Data-marker check: a placebo arm where `drain_est` is replaced by a 0/1 "town has pipe data" flag. If the placebo does as well
  as `drain_est`, the gain is from which towns have data, and `drain_est` is not credited.
- Only open storms; the 38 frozen held-out storms and the PROTOCOL-locked storms stay untouched. No flood report is used in this
  fit: it learns from pipe maps only.

## Outputs
`proto/drains/drain_est1.py`; `docs/proto/drains/DRAIN_EST1.json` and `.md` (per-town AUC and shares); `drain_est_d3.csv`
(segment, estimate, mapped value where known); `DRAIN_EST1_MAP.png`.
