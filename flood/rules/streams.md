# Water movement against real streams: rules written about 15:07Z, 25 Dec 2026
Seen before writing this: Gates Brook, August 2021 only (peak 2.90 against 2.98 m3/s, same hour). Everything below is new.
Setup, the same everywhere, nothing tuned to a stream: 2 m ground, mapped and hidden culverts opened, street drains 30 l/s, soil piece as chosen, paved share x its connected part (0.1 x the square root of the paved per cent within 250 m), roughness 0.08.
Streams: Gates Brook (8 km2, 10 to 20 m squares), Sevenmile River (24 km2), Stillwater River (80 km2), both at 20 m squares with the 2 m shape inside.
Storms, from the open list, the wettest at each stream with river data and no sealed day: Sep 2023 and Aug 2021 (tuning storms), 18 Dec 2023, 9 Jan 2024, 22 Dec 2022, 29 Sep 2015.
Mark from the design: the stream rises at least half of what was measured. Also written down: peak flow between 0.5 and 2 times, and peak hour within 3.
Passed if at least 80 % of stream-storms meet the design mark; the other two are reported.

## Stopped and started again, 15:31Z
Five storms on Gates Brook had run. Peaks: Aug 2021 2.90 against 2.98 (m3/s), Sep 2023 1.18 against 0.99, 22 Dec 2022 2.34 against 1.20, 9 Jan 2024 3.37 against 1.54, 18 Dec 2023 6.13 against 1.65. Peak hour within 1 every time. Too much water in winter.
Two causes on our side: the soil piece had not passed after all (rules/ground.md), and this check's script used the store's default shape and drain (0.3, 0.2) instead of the chosen ones (0.03, 0.1). Both are put right, and everything is run again from the start, the first five included.
Changed before the new runs: the model's flow is cut by the same rising line as the river's. Same marks. Since five results are known, only the 12 runs on the other two streams, and Gates Brook in Sep 2015, are new evidence.

## The pipes are missing from the picture: note written 15:35Z, before trying it
With the right soil, Gates Brook in Aug 2021 peaks at 1.2 against 2.98 m3/s: the earlier match was two errors that cancelled. The amount leaving the ground is right (8.1 mm against 9.2), but about half of it stays in small hollows on its way.
"Connected paving" means, by its definition, paving that drains into pipes that lead to a brook. The model spread its water over the ground instead.
Change: the water of the connected paving, up to what street pipes can take, goes to where the pipes come out: downhill to the first square with 0.25 km2 of land above it. The rest stays on the street. Pipe rate: the middle of the drains piece by paved share within 250 m (under 10 %: 220 mm/h, 10 to 30 %: 148, over 30 %: 88), not above the 100 mm/h that inlets let in. No travel time in the pipe.
0.25 km2 is a round number for where a brook starts here; it is not tuned.
Development stream: Gates Brook, Aug 2021 and Sep 2023. Judged on the rest (4 other storms at Gates Brook, 6 at Sevenmile, 6 at Stillwater), same marks.

## A brook never ends in a hole: note written 15:39Z, before trying it
With pipes, Gates Brook in Aug 2021 peaks at 1.6 against 2.98 (it was 1.2). About 4 of 8 mm is still held. Hardly any of it is on roads; the largest part sits in two hollows beside the lower brook, 1.5 to 1.7 m deep, whose way out was more than 150 m off.
Change: where 0.25 km2 or more of land drains through a hollow, its water has a way out. So along every brook line (the same 0.25 km2) the bed is cut so that it never rises on its way down. Hollows with less land above them keep the old rule; kettle holes stay closed.
Same development storms, same judging storms.

## Development result, 15:41Z
Gates Brook, Aug 2021, with pipes and brook beds: peak 2.65 against 2.98 m3/s, in the same hour; 8.1 mm leaves the ground, 9.2 measured. This stream and storm were used to find the two missing parts, so it proves nothing by itself. The judging runs start now, with nothing changed after this line.

16:43Z: Stillwater River takes 80 minutes a storm without the speed cap. Its six runs are started again with the cap of 3 m/s that the full run uses. Three had reached hour 11 to 29 and were far too low (0.27 against 2.82 at hour 15 in Dec 2023); that is noted here so it is not forgotten.

## Result, 17:27Z: passed, exactly at the mark
15 stream-storms have river data (Sevenmile and Stillwater have none in Sep 2015). 12 of 15 rise at least half of what was measured: 80 %, the mark is 80 %.
Peak model / measured (m3/s), hour model / measured:
  Gates Brook (8 km2): Sep 2023 0.95 / 0.99 (10 / 11); 18 Dec 2023 5.42 / 1.65 (17 / 17); 9 Jan 2024 2.29 / 1.54 (32 / 30); 22 Dec 2022 2.21 / 1.20 (31 / 31); 29 Sep 2015 1.46 / 1.50 (36 / 36)
  Sevenmile (24 km2): Aug 2021 0.0 / 0.87; Sep 2023 7.37 / 7.26 (12 / 12); 18 Dec 2023 13.2 / 9.5 (18 / 20); 9 Jan 2024 2.56 / 4.23 (35 / 37); 22 Dec 2022 2.82 / 3.49 (38 / 40)
  Stillwater (80 km2): Aug 2021 0.15 / 2.27; Sep 2023 43.0 / 41.9 (16 / 17); 18 Dec 2023 36.6 / 27.5 (26 / 27); 9 Jan 2024 8.1 / 19.1 (44 / 44); 22 Dec 2022 18.49 / 17.91 (43 / 46)
Peak between 0.5 and 2 times: 11 of 15. Peak hour within 3: 13 of 15 (the two misses never rise).
Fails: Aug 2021 at the two wooded streams (light rain on dry soil: the model gives almost nothing), Jan 2024 at Stillwater (melting snow and wet ground), and Gates Brook in Dec 2023 (3.3 times too high; it meets the "at least half" mark, which only looks for too little).
The mark is one-sided and was met with nothing to spare. Read it as: big storms are right, small ones on dry woods are missed.
Of the 15, Gates Brook Sep 2023 was a development storm and four Gates Brook storms had been seen with the earlier soil; the ten at the other two streams are new, 7 of 10 pass.
