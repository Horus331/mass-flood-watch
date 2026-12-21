# DEM_CREST2 result (21 Dec 2026): Ash Street floods from channel start water in the reservoir, plus some forecast rain

All arms: District shadow-run path (forecast_d3.slurm), 21 Dec 12Z cycle, member 2026-12-21T12Z, 48 h, k-of-n files in
docs/proto/forecast/spinup/dc2<arm>_2026122112_kofn.json (one member, so "possible" = closed in that member).

| arm | rain | change | segments closed |
|---|---|---|---|
| a, a2, b, c, d | none | as listed in the prereg | 0 |
| a3 | live (12 h observed spin-up + HRRR) | live settings | Ash Street 25330, 25331 only |
| a4 | observed spin-up only (HRRR x 0) | live otherwise | 0 |
| b3 | live | no channel start water (BASEFLOW=0) | 0 |
| c3 | live | dams hold their pools (DAMS=1) | Ash Street open; 3 new: Pepperell 762, Groton 777, James Brook Way Ayer 24495 |
| d3 | live | no channel burn enforcement | Ash Street 25330 still closed; adds MLK Jr Boulevard, Worcester 45260, 45256 |

- Check 1' passes: a3 reproduces the artifact with rain. a4 is dry, so the HRRR rain is needed as well.
- Check 2: b3 is the clean arm (nothing closes anywhere); c3 also keeps Ash Street open but adds three Nashua-valley closures, so DAMS=1
  cannot ship as is; d3 does not clear it (channel burn is not the cause).
- Reading: channel start water put on the reservoir cells (the channel mask includes the water mask), with no pool hold, plus a little
  HRRR rain, spills into the Ash Street hollow. The earlier BACKLOG line "not start-up water" was wrong.
- Not adopted: BASEFLOW=0 everywhere (rivers would start empty; HWM2010 runs with no river inflow sat about 1.2 m low).
- Next: DEM_CREST3 (PREREG_DEM_CREST3.md): no start water on lake and reservoir cells only.
- New artifact candidates for BACKLOG: Nashua valley pool spill with DAMS=1 (Pepperell, Groton, Ayer); MLK Jr Boulevard, Worcester
  closes when channel burn enforcement is off.
