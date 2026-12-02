# Segment-length check: what a closed segment is, and does closing it whole change access? (frozen 2 Dec 2026, before any number)

T2 of `claude/model_colab/2026-12-02_Prompt_Next_Steps_Mo_Delegated.md` (Mo-delegated). Prof. Graff (?) on 1 Dec: if one stretch of a road is
closed you may still turn at the next intersection; think in segments between intersections. **Reporting only**; the live model, the
closure rule and published numbers do not change.

## Part 1. Where District 3 inventory segments end (descriptive)
Graph `docs/graph_segments.json` (MassDOT Road Inventory, 52,698 segments; links = segments sharing an end point). For each segment
in the District 3 box and each of its two ends, count the other segments whose first or last vertex lies within 2 m of that end:
- **junction**: 2 or more others meet there (an intersection);
- **continuation**: exactly 1 other (the road goes on under a new segment: attribute change or inventory break, no turn possible);
- **dead end / edge**: none.
Reported: share of ends in each class; share of segments with both ends at junctions; lengths by class (median, 90th percentile).

## Part 2. Split closed segments at the flooded stretch (variant)
Runs: the two whole-District 3 runs already used for consequences: `docs/proto/turing/d3_sep2023_t2/` (calibration storm) and
`docs/proto/turing/d3_sep2021_t2/` (held-out storm). Nothing is rerun.

1. **Snapshot:** the 30-min frame with the most closed segments (`summary.json` `closed_per_frame`).
2. **Closed:** as deployed, segment depth series `d` ≥ 30 cm at that frame (`segments.geojson`).
3. **Flooded stretch:** along each closed segment, the road points (every 10 m, `sim/infra/impacts.py road_points`) whose cell in the run's
   peak-depth grid (`hmax_cm.npz`) is ≥ 30 cm; the stretch runs from the first such point to the last (anything between them counts as
   flooded). If no point qualifies, the whole segment stays closed.
4. **Split network:** each closed segment is replaced by up to three pieces: the dry piece from its first end to the stretch (keeps the
   links at that end), the flooded stretch (removed), the dry piece from the stretch to its last end (keeps the links at that end). Piece
   travel times are proportional to length. Links attach to an end by distance to the neighbour's nearest end.
5. **Residents:** 2020 Census blocks assigned to the nearest road point as in `proto/resilience.py`; a block on a closed segment keeps its
   access in the split network if its point lies on a dry piece.
6. **Access:** hospital 30 / fire 8 / police 4 min, facilities as in `proto/resilience.py`, other segments slowed by the Pregnolato curve
   as deployed. Both variants (whole-segment removal, split) are computed with the same code at the same snapshot.

**Reported (no pass bar):** residents losing timely access to each service and to any service, and residents isolated, whole vs split;
the difference overall and for closed segments longer than 1 km; the share of closed road length that is actually inside a flooded
stretch. The whole-removal numbers are also compared with the published cascade at the same frame as a check.

## Caveats written now
- The flooded stretch uses the peak-depth grid over the whole storm (not the depth at the snapshot) and total depth (not storm-added
  depth), so stretches are if anything too long: the split variant's gain is a lower bound.
- Part 1 counts geometric meeting points; grade-separated crossings that share no vertex are not junctions, as in the model's graph.
