# DEM_CREST3: no channel start water on lake and reservoir cells (written 21 Dec 2026 ~21:00Z, before any run)

From DEM_CREST2_RESULT.md: Ash Street floods when the channel start water (a third of the burn depth) is put on the Wachusett Reservoir
cells. Lakes and reservoirs already hold their water in the terrain surface, so start water on top of them is extra water that should
not be there. New opt-in switch LF_BASEFLOW_WATER=0 (forecast_d3 test switch BASEFLOW_WATER): channel start water stays on river cells
and is removed only from water-mask cells. Default unchanged.

Arm e3: same cycle, member and settings as a3 (21 Dec 12Z, SPINUP=12, rain on, PUBLISH=0) with BASEFLOW_WATER=0.

Checks (fixed now):
1. Neither Ash Street segment closes (both below P 0.5).
2. No other segment changes class against a3: a3 closes only Ash Street, so e3 lists 0 segments.
3. Before it goes live: rerun on sep2023 (run_inlets, deployed settings + LF_BASEFLOW_WATER=0): 3 % hits stay at 33 of 86 or better
   (written records) and closures outside the Wachusett area change by 1 segment or fewer. Also report the HWM2010 / gauge rise change
   on sep2023 (descriptive).
If e3 passes 1-2 and check 3 passes, LF_BASEFLOW_WATER=0 goes live for the forecast and the shadow runs, with a CHANGELOG line.
If e3 fails check 1, the next arm is the dike crest burned at its 1 m lidar height. If not read before the 22 Dec 12Z shadow runs, the
known-artifact fallback (24 Dec PREREG Amendment 1) stands.
