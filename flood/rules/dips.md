# Street dips over the whole district: rules written before any dip was scored against a flood report (25 Dec 2026)
Shape. Half-metre lidar averaged to 2 m squares, every road point every 4 m, and the squares touching it. A dip is ground that must fill before water can leave.
Numbers per road, fixed: for each dip under the road, the depth of water over its whole catchment needed to put 15 cm on the lowest road square ("r15", mm). The road takes its easiest dip.
A dip whose spill level is under 15 cm above its lowest road square can never hold 15 cm: no r15, and it ranks below every road that has one (ordered by depth of dip).
Water. All rain counts as water (no soil, no drains) in the first try, because soil and drain pieces are not ready:
  D0  map only: rank by 1 / r15
  D1  storm: most rain in any 3 hours at the road / r15   (AORC 1 km hourly)
  D2  D1 with 25 mm/h taken away first by the street drain (one number everywhere, a stand-in for the drains piece)
Roads outside the 2021 lidar (southwest towns) get the lowest rank, and the share of sites this costs is written down.
Test. Clean open storms, both scores (headline and traffic-fair), against the old model. No other variant is looked at before these three are written down.
What counts: "helped" on the traffic-fair score (95 % range above zero) means dips carry real information. If D1 does not beat D0, storm rain adds nothing yet and I say so.
The road list is ranked as a whole; combining with other pieces is a later, separate test. The sealed and locked storms stay shut.
Known traps: culverts and underpasses. Lidar has no opening under a road bank, so a brook held back by a road looks like a deep dip beside the road, not on it; a road under a bridge deck is seen correctly only if the deck was removed.

## First look, 13:35Z: D0, D1, D2 all failed (5.6, 6.7, 8.2 % headline; 7.8, 7.8, 7.6 % traffic-fair; old model 17.3 and 12.7)
Half the roads that can hold 15 cm do so with under 6 mm of water, which is not possible for a street: those are brook valleys dammed by road banks in the lidar. The trap named above.
## Second look, rules written 13:36Z before it was run
1. Openings: at every mapped crossing (USGS / state list, 31,171 rows) the ground is cut from the lowest point within 30 m on one side of the road to the lowest within 30 m on the other. The road keeps its own height for reading depth.
2. Two kinds of dip. 'street': the lowest road square is within 0.5 m of the bottom of the dip. 'bank': the road is higher than that above the bottom, so water must fill a hollow beside the road first; those go to the crossings piece (C), not here.
  D3  street dips only, most rain in 3 hours / r15
  D4  D3 after the drain takes its share: min(pipe capacity of that street, 100) x 0.5 (half blocked) mm/h
Check before the score: the share of street dips with r15 under 5 mm must fall below 10 % of street dips, else openings are still missing and the score is not read as a verdict on dips.
Same test, same sets. These are looks 4 and 5 on the open storms; written down as such.

## Correction, 13:38Z, before D3 and D4 were scored
My reading above was wrong. The easy dips have about 1 hectare draining to them and need 5 to 20 m3 of water: real street sags, not brooks. A sag fills with a millimetre or two of runoff.
So what decides is not how much rain falls but whether water arrives faster than the catch basins take it. The "under 5 mm must be rare" check is therefore dropped as a reason to reject, and stated as a fact instead.
D3 and D4 are still scored as written. The right form is a small bucket for each sag, run hour by hour (D5), after the ground piece gives real runoff:
  in    land draining to the sag x (paved share x paved runoff + the rest x soil runoff)
  out   smaller of: 2 catch basins x 30 litres a second x 0.5 (half blocked), and the pipe's own rate
  score depth reached at the lowest road square, over 15 cm

## Second look result, 13:46Z
Headline / traffic-fair: D3 7.8 / 9.1 %, D4 17.6 / 12.9 % (old model 17.3 / 12.7 %). With the drain's share taken away the dips alone equal the old model; without it they do not. D4 has many ties (drained dips all score 0), so part of it is "road has a sag at all".
72 % of dips that hold 15 cm are street sags; 18 % of roads have one.
