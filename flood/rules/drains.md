# Drains piece: rules written before any capacity was computed (25 Dec 2026, 13:30Z)
Question a street asks: how much rain (mm/h on its paved land) can its pipe carry away before water stays on the road?
From pipes, in the 16 towns with a whole-town map that has sizes on at least a quarter of the pipes:
  full-pipe flow by Manning (n 0.013; 0.024 corrugated metal), size from the map; slope from the two inverts, else from the ground at the two ends (1 m lidar), never flatter than 0.4 %, never steeper than 10 %.
  a pipe with no size is taken as 12 inch (the commonest) and marked; a town where more than three quarters have no size is not used for the check.
  direction: from inverts, else downhill on the ground. Pipes meet when their ends are within 2 m.
  land: every paved square metre (C-CAP 20 m paved share) within 60 m of a pipe goes to the nearest pipe, and is added up downstream.
  capacity of a pipe = full flow / paved area above it. A street gets the smallest value on the way from its pipe to the outfall: one tight pipe downstream backs up everything above it.
  the street's own inlets: a cap of 100 mm/h.
Elsewhere, the estimate: middle capacity of the mapped towns in three groups by paved share within 250 m (under 10 %, 10 to 30 %, over 30 %). Nothing else.
Second estimate, for comparison: the design standard (10-year rain in 15 minutes for state roads, 2-year for town streets), as the design said.
Hidden-town check: leave one town out. For the hidden town, middle estimate / middle from its pipes. Pass: inside 0.5 to 2 in at least 80 % of towns. Written beside it, no mark: the share of streets inside 0.5 to 2.
The estimate with more towns inside is used. A street is 'mapped' if a pipe is within 30 m of at least half of its length (rule of DRAIN_EST2). No flood report is read here.
No measurement of flow in street pipes exists, so this checks the estimate against pipe maps, not against water.
Never takes more than is there: the piece gives a rate; the water step takes min(rate, water on the street). Tested in tests/.

## Result, 13:31Z
Middle estimate / middle from pipes: inside 0.5 to 2 in 13 of 14 hidden towns without the inlet cap (Westford 0.26 is outside; its pipes are bigger than the estimate), 14 of 14 with it. Mark was 80 %: passed.
Single streets are much less certain: the estimate is within 2 times on 27 to 48 % of pipe length.
Middle by paved share: 220, 148, 88 mm/h. Tight pipes (under 25 mm/h): Worcester 33 % of pipe length, Gardner 20 %, Fitchburg 19 %, most small towns 2 to 9 %.
Left out: Medfield and Millis (no paved map there), Hudson (8 % sized). Not in it: soil runoff onto streets, clogging, land more than 60 m from a pipe.
