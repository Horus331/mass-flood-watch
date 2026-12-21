# DEM_CREST1 result (21 Dec 2026): artifact not reproduced, so no cause named

All four no-rain runs (docs/proto/depth/dem_crest1_v1) put 0.0 m on every one of the 4,460 road segments in the Clinton box, Ash Street
(25330, 25331) included. Peak wet area: a 1.0 km2 (channel start water), b 0.0, d 17.8 and e 17.1 (dam pools held, off the roads).
Check 1 (a >= 0.30 m at Ash Street) fails, so check 2 cannot name a cause.

Why (as far as the files show): these runs took the benchmark path (run_inlets: 20 km box, no spin-up, no boundary file), not the
District shadow-run path (forecast_d3.slurm: the whole District box, 12 h MRMS spin-up, HRRR rain, LF_CHAN_ENFORCE=1). The small box cuts
most of the Wachusett Reservoir's catchment off, and the artifact grows with run time in the District runs. Next: DEM_CREST2, which runs
forecast_d3.slurm itself (PREREG_DEM_CREST2.md).
