# DESIGN3 result (22 Dec 2026): check (a) fails, so the design-storm list stays held

Runs: design_v3 (78 tiles x storms, 2 / 10 / 100-year, LF_BASEFLOW_WATER=0 confirmed in every run's log and flood_meta env), merged with
the DESIGN1 home-tile rule. Numbers: DESIGN3_PARTIAL.json. Checks from PREREG_DESIGN3.md:

- (a) FAILS. Ash Street, Clinton (segments 25330 / 25331) stays at the red line with no start water on lake cells: p_close 1.0 at 2-yr
  (1.23 m and 0.90 m), 10-yr (1.59 / 1.27 m) and 100-yr (2.24 / 1.91 m). So in a design storm the water there does not come
  from the start water on the reservoir cells (that was the cause in the forecast member with almost no rain, DEM_CREST3); it comes with
  the storm's own rain. Whether this is a real low spot or a second reservoir artifact (rain landing on the reservoir surface with no
  managed outflow, spilling at the shore) is not known yet.
- (b) Partly done. The roads that leave the 2-yr and 10-yr top 25 are rank shuffles at almost the same depth (2-yr: ranks 20-25, 0.39-0.40 m
  in both runs, e.g. Kansas Street, Worcester 0.40 -> 0.37 m, all still at the red line; 10-yr: ranks 22-24, Southbridge Street Worcester, Cemetery Street Mendon,
  Fantasia Drive Worcester, all near 1.0 m in both).
  The 200 m water-mask distance per road was not computed (the mask is built inside each run on Turing); not needed to read (a).
- (c) Red-line counts change little: 2-yr 52 -> 53, 10-yr 692 -> 710 (+2.6 %), 100-yr 2,364 -> 2,374, all under 5 % even before leaving
  out roads near lakes.

Decision, as pre-registered: the list is not shared while (a) fails. Next: look at where Ash Street's water comes from in the 2-yr run
(reservoir surface vs the road's own catchment), before anything else on the design list.

## Why Ash Street floods in the design storms (ASH1 probe, 22 Dec 14:01Z; proto/ash_probe.py, ASH1.json, ASH1.png)

Read-only look at the same 10 m elevation the model uses, in a 4 km window:

- Ash Street lies in a closed hollow in the elevation map: floor 88.5 m, the road at 88.7 m, and the hollow only spills over at 93.6 m,
  so it is about 5 m deep (11 ha, about 242,000 m3). Just north of the road a narrow ridge about 10 m high (99 m) separates it from lower
  ground at about 80 m: an embankment (road or rail fill) with no culvert or crossing in the crossing list (nearest: a Brook Street culvert
  650 m away). The model's depression breaching only opens hollows up to 4 m deep (LF_BREACH_MAX=4), so this one stays closed.
- 53 ha of ground drains into the hollow. The 2-year design runoff (about 30 mm after soak-in) from that ground fills it to 89.9 m: 1.18 m on
  segment 25330 and 0.28 m on 25331. The model gave 1.23 m and 0.90 m. So the depth is plain local rain collecting in a closed hollow,
  not reservoir water: the Wachusett water surface (116 m) is not connected to it.
- Whether the real street floods depends on what drains the hollow (a pipe or culvert under the embankment, storm drains). That is not in
  the model and not in the crossing list. No written record of Ash Street flooding turned up in a web search.

Reading: this is the same gap as the missing street drains (MISS1), in its sharpest form: a deep hollow with no known outlet. The fix is not
a design-storm setting. Queued as HOLLOW1 (BACKLOG): find every scored road in a closed hollow deeper than the breach cap with no crossing,
and check them against written records before the design list goes out.
