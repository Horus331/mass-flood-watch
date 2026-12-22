# EDGE1: river exits counted as entries at the box edge (written 22 Dec 2026, before the fixed list or the audit ran)

## Finding (autopilot hand-off of 22 Dec 07:45Z, checked by the thread)
`grid_entries` (sim/colab/lf_inflow.py) counted a crossing as an entry when the largest upstream area inside the box was at least the
largest outside (a_in >= a_out). NHDPlus upstream area is flat along a reach, so a river that leaves the box with no tributary inside the
300 m band ties and passed as an entry. In the 07:14Z EDGE_INFLOW.json every one of the 32 "entries" had a_in == a_out or nearly; E1
(Merrimack, east edge, 10,485 km2) is larger than E2 (Merrimack, north edge, 10,355 km2), so E1 is the river leaving the box.
The same function feeds LF_INFLOW_SCOPE=edge (w9 inflow prep, proto/hwm2010_plan.py, proto/turing/inflow_plan.py). build_inflows kept a
grid crossing only when most of its NHDPlus basin lay outside the box, which drops most exits, but not an exit whose basin is mostly
outside (such as the Merrimack).

## Fix
- `grid_entries` keeps its candidates and adds `dir_grid` ("entry" only when the area inside is more than 1 % larger, else "tie").
- New `flows_into_box(comid, box)`: the river's NLDI downstream main stem (first 5 km) from the crossing's comid, just outside the edge;
  entry if it goes into the box, exit if it stays outside, unknown if NLDI does not answer.
- `build_inflows` skips a grid crossing whose downstream stays outside (logged, listed under `exits_skipped`).
- `proto/edge_inflow.py` gives every crossing a direction and its source, and lists exits apart; `proto/edge_audit.py` checks every
  injected grid point of past edge-inflow runs (prepared files under docs/proto/*/prep*/).

## Checks (written before running)
1. E1 (Merrimack, east edge), E5 (Blackstone, south edge), E9 (Quinebaug, south edge) and the Ware / Chicopee west-edge crossing are
   classed as exits.
2. The Merrimack at the north edge (E2) stays an entry.
3. The report gives the counts before and after, and each remaining entry's direction source.
4. The audit lists every past run that used LF_INFLOW_SCOPE=edge and whether any injected point was an exit. If yes, that inflow
   conclusion is marked "to rerun with EDGE1" in BACKLOG and in the short-of-water item. No rerun before the 24 Dec shadow runs.
5. PREREG Amendment 4 (24 Dec test) stays descriptive; its table is regenerated with the fix before the 24 Dec 12Z cycle, with a note.

## Result of the first version (22 Dec 08:10Z) and the fix (v2)
v1 tested whether ANY point of the 5 km downstream path lay inside the box. Check 1 failed: only the Merrimack east-edge crossing came
out an exit; the Blackstone (south edge), Quinebaug (south edge) and the west-edge Ware / Chicopee crossings came out entries. The
starting NHDPlus flowline can itself cross the edge, so v1 read exits as entries. v2 tests the downstream END of the first 10 km
(NHDPlus lines are digitised downstream). Checks 1-5 are unchanged and are run again on v2. v1's audit (3 exits among 35 injected
points: aug2023, jul2021, jun2020b) is not used; the audit is rerun with v2.

## Result of v2 (22 Dec 08:35Z) and the fix (v3)
v2 classed 21 of 32 District crossings as exits, 11 as entries. Check 1 passes (Merrimack east, Blackstone south, Quinebaug south and
the two west-edge Ware / Chicopee crossings are exits). Check 2 fails: the Merrimack at the north edge also came out an exit, because it
enters about 2-3 km from the box's north-east corner and leaves through the east edge within the 10 km tested, so the end of the path is
outside. The v2 audit (23 of 35 injected points "exits") is therefore overstated in the 20 km storm boxes, where a river can cross a
corner the same way. v3 separates the three cases: 'entry' (goes inside and is still inside after 10 km), 'through' (goes inside and
leaves again within 10 km) and 'exit' (never goes inside), with the starting flowline left out of the inside test. A 'through' point is
still injected in a run (its water does pass through the box); only exits are skipped. Checks 1-5 stay as written. Under v3
the north-edge Merrimack should read 'through', which still fails check 2 as written ("stays an entry"); that is reported as a fail
with its cause, not reworded. v2's numbers are not used.
