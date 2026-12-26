# How to read a road, and how big the squares are: rules written 20:45Z, 25 Dec 2026
Only on the two building storms (August 2021 and September 2023, 141 spots). They may be looked at as often as needed. The 39 open storms are not touched here.

## Reading a road (from the points already saved, no new run)
| Number for a road | All roads | Similar traffic |
|---|---|---|
| deepest point (as scored in look 16) | 29.8 | 27.7 |
| length under more than 10 cm | 36.2 | 31.9 |
| length under more than 15 cm | 34.0 | 31.2 |
| length under more than 30 cm | 34.0 | 31.9 |
| mean depth | 22.0 | 22.7 |
| road length alone, no water | 17.0 | 14.9 |
| old model (it was set on these storms) | 31.2 | 32.6 |

Taken: the length under more than 15 cm, not the best one, because 15 cm is the depth at which a car can be stopped and is what we show people. Length helps because one deep hole of 2 m is often a leftover of the laser map, while a real flood wets many metres.
Of the reported spots, 55 % (August 2021) and 60 % (September 2023) are on roads with more than 15 cm; 9 and 16 % of all roads are.

## 10 m squares instead of 20 m
The same 20 basins and two storms, one change. 10 m takes the place of 20 m if the mean of the two scores rises by 3 points or more with the reading above. Otherwise 20 m stays, because 10 m costs eight times as much.

## Result, 21:30Z: 20 m stays
| Length over 15 cm | All roads | Similar traffic |
|---|---|---|
| 20 m squares | 34.0 | 31.2 |
| 10 m squares | 33.3 | 29.8 |
10 m squares wet a few more of the reported spots (60 and 64 % against 55 and 60 %) and a few more roads with them (10.5 and 18 % against 9 and 16 %), so the order of the roads does not get better.
19 of the 20 basins; the one left out (010700040201) has 5 roads and no reported spot.

## Smooth streets: rule written 26 Dec 01:15Z, before any run
Until now all land has the roughness of grass (0.08). Paving is about 0.02 in the textbooks (asphalt 0.013 to 0.016, with curbs and cars more). A square's roughness becomes the mean by its paved share (experiments/smooth_streets.yaml).
On the two building storms with rivers, length over 15 cm, both scores. It goes in if the mean of the two does not fall by more than 1 point, because it is known physics, and stays out if it falls more, until I know why.
Result, 26 Dec 02:55Z: not decided. With the mended rivers the building storms score 24.0 / 22.8 with rough streets and 23.4 / 23.4 with smooth ones. Both far below the 34.8 / 29.8 of the run before the rivers were mended, so the first question is why.

## The mended rivers dried the streets: looked into 26 Dec 03:00Z, building storms only
Roads over 15 cm fell from 9.2 to 3.2 % (Aug 2021) and 16.6 to 4.2 % (Sep 2023), reported spots over 15 cm from 55 to 29 % and 62 to 24 %. What is left is more often right (spots are wet 9 times as often as roads, before 6 times), but most spots are gone.
Worcester, Aug 2021, each change turned off alone (length over 15 cm: all roads / similar traffic; then length over 5 cm):
| Model | over 15 cm | over 5 cm | spots / roads over 15 cm |
|---|---|---|---|
| all changes | 27.3 / 25.5 | 21.8 / 23.6 | 33 / 5.8 % |
| soil water at once, not over 6 hours | 29.1 / 26.2 | 23.6 / 23.6 | 35 / 6.1 % |
| pipes do not take standing water | 27.3 / 25.5 | 32.7 / 30.9 | 37 / 8.2 % |
| no deeper built channels | 32.7 / 32.7 | 40.0 / 38.2 | 51 / 11.7 % |
| none of the three | 36.4 / 38.2 | 43.6 / 40.0 | 58 / 14.8 % |
Both the deeper channels and the pipes that take standing water were added while I looked for why the Blackstone was too low, before the real cause (water held back at bends) was found. Neither was measured: the depth of built channels was an assumption, and that a full street empties as fast as the pipe has room leaves out blocked and too few inlets.
Rule, before the Leominster runs: both go out of the base if Leominster, Sep 2023, also scores better without them. Soil water over 6 hours stays unless it costs more than 2 points in the mean of the two basins, because the river gauges ask for it.
Leominster, Sep 2023, basin 010700040103 alone: without both and with slow soil water 19.8 / 22.1; without both and with soil water at once 27.9 / 25.6. So here slow soil water costs 6 points, more than the rule allows.
Rivers want it slow and streets want it fast. The land differs: the river gauges drain mostly woods, where water walks through the soil; the reports are in towns, where lawns are short and slope to the street. So, written 03:25Z before any run: soil water is slow (6 hours) in open land and runs off at once where 30 % or more within 250 m is paved, in proportion in between (30 % is what we already call built; not tried at other values). It goes in if the mean of the two basins is within 2 points of soil water at once, and the building rivers do not get worse by more than a tenth.
Leominster with everything 17.4 / 20.9, without the deeper channels and the thirsty pipes 19.8 / 22.1: better, so by the rule both go out of the base (built.yaml and take_standing keep them as switches). 03:40Z.
Soil by land goes on the rivers seen before (experiments/seen_base.json, seen_town.json: seven gauges) and on the building storms with rivers (tuning_rivers.json, tuning_town.json, since folded into the base).
Result on roads, 04:00Z (over 15 cm, all / similar traffic): soil at once 36.4 / 38.2 in Worcester and 27.9 / 25.6 in Leominster, mean 32.0; slow in the woods and at once in towns 36.4 / 38.2 and 23.3 / 24.4, mean 30.6; slow everywhere 34.5 / 36.4 and 19.8 / 22.1, mean 28.2. The land version is 1.4 points under, inside the 2 allowed. The rivers decide next.
Rivers, 06:50Z: seven gauges, 42 usable runs: slow everywhere 0.815, by land 0.841, 3 % worse, inside the tenth allowed. Within half to twice in 71 and 69 %, middle of model / river 0.91 and 0.98. On all of August 2021 the roads score 41.8 / 37.5 slow and 41.8 / 40.0 by land. It goes into the base (slow_everywhere.yaml is the switch).
