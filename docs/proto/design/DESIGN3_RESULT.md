# DESIGN3 result (22 Dec 2026): check (a) fails, so the design-storm list stays held

Runs: design_v3 (78 tiles x storms, 2 / 10 / 100-year, LF_BASEFLOW_WATER=0 confirmed in every run's log and flood_meta env), merged with
the DESIGN1 home-tile rule. Numbers: DESIGN3_PARTIAL.json. Checks from PREREG_DESIGN3.md:

- (a) FAILS. Ash Street, Clinton (segments 25330 / 25331) stays at the red line with no start water on lake cells: p_close 1.0 at 2-yr
  (1.23 m and 0.90 m; DESIGN1 had 1.29 and 0.96), 10-yr (1.59 / 1.27 m) and 100-yr. So in a design storm the water there does not come
  from the start water on the reservoir cells (that was the cause in the forecast member with almost no rain, DEM_CREST3); it comes with
  the storm's own rain. Whether this is a real low spot or a second reservoir artifact (rain landing on the reservoir surface with no
  managed outflow, spilling at the shore) is not known yet.
- (b) Partly done. The roads that leave the 2-yr and 10-yr top 25 are rank shuffles at almost the same depth (2-yr: ranks 20-25, 0.39-0.40 m
  in both runs, e.g. Kansas Street, Worcester 0.40 -> 0.37 m; 10-yr: ranks 22-24, Southbridge Street Worcester, Cemetery Street Mendon,
  Fantasia Drive Worcester, all near 1.0 m in both). The unnamed Framingham segment (rank 1 at 2-yr) and Route 117, Lancaster stay in.
  The 200 m water-mask distance per road was not computed (the mask is built inside each run on Turing); not needed to read (a).
- (c) Red-line counts change little: 2-yr 52 -> 53, 10-yr 692 -> 710 (+2.6 %), 100-yr 2,364 -> 2,374, all under 5 % even before leaving
  out roads near lakes.

Decision, as pre-registered: the list is not shared while (a) fails. Next: look at where Ash Street's water comes from in the 2-yr run
(reservoir surface vs the road's own catchment), before anything else on the design list.
