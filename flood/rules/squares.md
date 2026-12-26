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
