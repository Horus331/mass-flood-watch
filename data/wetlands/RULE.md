# Do roads on former wetland flood more? Rule written 29 Dec 2026, before any flood place was set against this layer

Question: beside the length of a road, its traffic and its town, does it matter that the ground under it was wetland on an old map and is dry on today's maps?

## The layer
Squares of 8 m. **Former wetland** = a marsh or swamp symbol on the USGS sheets surveyed 1885-87 (1:62,500) or 1935-46 (1:31,680), and today neither wetland nor water in the state's (MassDEP) or the federal (NWI) map.
Confidence, set after the sheets were lined up with today's ponds (half of the 1935-46 places lie within about 10 m of today's map, half of the 1885-87 places only within about 50 m), still before any flood place was read:
- **high**: a marsh symbol on a 1935-46 sheet at least 24 m from today's wetland or water, or on an 1885-87 sheet at least 100 m from it, and a second kind of evidence at the same spot: wet (hydric) soil, a swamp deposit on the geology map, or a soil named as fill over wet ground. Also: any soil named "wet substratum" that is dry today, and any loss the state recorded itself (1990s to 2012).
- **medium**: the same distances without the second evidence, or a symbol on both surveys at any distance.
- **low**: a symbol on one survey only, closer than those distances to today's wetland. It may be only the drawing error of the old sheet.
Only high and medium count in the test. Low is shown beside it.
A road counts as **on former wetland** when at least 25 m of its length lies on such squares.

## The flood places, only those already open
- dated: truth/open.json (90), truth/more.json (131, whole-town "road" kind apart), truth/tuning.json (141).
- undated: truth/plans_open.json (118, towns' own lists).
Not touched: the 23 sealed storms and their keys, the 38 locked storms, plans_sealed.json, the storms of 24 and 28 December.
Two groups are read: **D** = all dated places except the "road" kind, and **P** = the towns' lists.

## Stand-ins
Each place is set against up to 200 sets of roads that were ranked in the same storm (for P: the same town). A set has as many pieces as the place, lies in the same town where the town has at least 60 ranked roads (otherwise in the same storm), and every piece is the like of one of the place's pieces: same traffic (within a tenth of all roads, by rank) and same length (within a tenth, by rank). The band is widened to two and then four tenths where fewer than 50 are found. Pieces of any place of that storm never stand in.
Measure: share of places on former wetland, divided by the average share among their stand-ins. 1 = no difference. Range: whole storms (D) or whole towns (P) drawn again 4,000 times, 95 %.

## Pass mark
**Shown** if the ratio is at least 1.5 in D with its range above 1, and above 1 in P.
**Not shown** otherwise. If a range is wide enough to hold both 1 and 2, the plain words are "too few places to tell".

## Shown beside it, not deciding
1. The same for today's wetland within 30 m of the road, for wet soil, and for low-confidence squares. If the road lies close to today's wetland or a brook, that alone may explain a difference; so the ratio is also given with stand-ins matched on "within 30 m of today's wetland: yes or no".
2. By storm, for storms with 8 places or more; without the largest storm; official reports alone.
3. Beside the simple list (length and cars, fitted, as in flood/checks/facts.py): the gain in log chance per place when the metres on former wetland are added, fitted on the two building storms and read on the other official places, and the other way round. And the three usual top 3 % scores of the list with and without it.
4. A made-up layer: the former-wetland squares moved 3 km in 8 directions. Its ratio must come out near 1; if it does not, the matching is at fault and the reading does not count.

One reading. The layer is checked by eye and frozen before it.

Layer frozen before the reading (73 towns; Acton, Ayer, Medfield and Millbury were added afterwards by the same steps): former8.npz, sha256 eb8405d65b0d39683542bb197acc642b84d5dd4926f8343e178719bb42c7c293. Checked by eye against the old sheets in Hopkinton, Framingham, Westford, Franklin, Westminster and Maynard: the traced places sit on the marsh symbols in all six.
