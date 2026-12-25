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
