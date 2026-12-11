# Segment split v2: close only the flooded stretch, per snapshot (pre-registration)

Written 11 Dec 2026, 17:05 ET, before any v2 run. Work board card `segment-split` (Mo, 11 Dec 16:21 ET: "do it properly, development first").

## What is live today (for the record)

Since 4 Dec (Mo's yes, da45ee4941) the access/delay step splits closed segments (`proto/cascade.py split_setup`, `SEGSPLIT_PREREG.md`
Part 2 + amendment 1): the flooded stretch runs from the first to the last road point whose **peak total depth over the whole storm**
is ≥ 30 cm; dry ends keep the links at their own end; side roads touching a dry piece stay connected. Closure counts, the closure
probability and the map still treat a closed segment as closed over its whole length.

## v2 definition (opt-in `PROTO_SEGSPLIT_V2=1`; live path unchanged)

1. **Which segments:** a segment is closed at snapshot k by the live rule, unchanged (series `d` ≥ 30 cm; second-deepest road point of
   storm-added depth above the start-up snapshot).
2. **Flooded stretch at snapshot k:** the road points of that segment (every 10 m, the same points and the same storm-added depth as the
   series `d`) with depth ≥ 30 cm at snapshot k. Runs of such points separated by a gap shorter than 20 m (one missing point) are
   joined; each joined run becomes one impassable stretch, from 5 m before its first point to 5 m after its last point (half a point
   spacing), clipped to the segment.
3. **Pieces:** the segment is cut at the ends of every stretch. Stretches are removed from the network; dry pieces stay and keep the
   links at their ends. A side road whose junction (shared vertex, `SEGSPLIT_PREREG.md` amendment 1) lies on a dry piece stays
   connected to that piece; one that joins inside a stretch loses that junction for snapshot k.
4. **Network and access:** the access/delay step of `proto/cascade.py` runs on the split network at each snapshot; everything else
   (services, travel-time limits, population blocks, speeds) unchanged.
5. **Map:** the "impassable stretch" drawn on the map for snapshot k is exactly the set of stretches of step 2 (one source for both).

## Runs and what is reported

- **Development:** Sept 2023 (calibration storm) and Aug 2021 District 3 runs (`d3_sep2023_t2`, `d3_sep2021_t2` cascade inputs, plus the
  Aug 2021 development run), post step only, v2 vs whole-segment removal vs live v1: closed road length per snapshot; residents losing timely
  access per service (fire, hospital, police) at the peak and over the storm; person-hours; a map of the difference.
- **Held-out read (H1, once):** the 7 held-out District 3 storms of recalibration H1, deployed settings, the same three variants and the same
  numbers. This is not a skill test (there are no access labels); it is a consistency read.

## Rule for the held-out read (fixed now)

v2 is ready to propose to Mo for live use only if, on every H1 storm:
1. no road point with storm-added depth ≥ 30 cm at a snapshot is left on a connected piece at that snapshot (checked point by point);
2. the dry pieces plus stretches of every split segment add up to the segment length within 1 m;
3. closed-segment counts and closure probabilities are identical to the live run (the split changes access only);
4. residents losing timely access under v2 are ≤ those under whole-segment removal at every snapshot (cutting less road can only keep
   more people connected; a higher number would mean a bug).
The change against live v1 is reported per storm and is not a pass condition. Any v2 live change goes to Mo with screenshots first.
