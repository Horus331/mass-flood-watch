# WACHUSETT1: does the old model hold Wachusett Reservoir back? (1 Jan 2027 04:05Z; code and kept runs only, no run)

Lead from the autopilot (1 Jan 04:00Z): the rebuild passes about 4.0 million m3 from behind the dam on 28 Dec, while the gauge below
(01095503, Nashua at Clinton) measured 1.37 million m3 in 47 h, highest 14.6 m3/s; MWRA gives 300 MGD (13.1 m3/s) as the usual upper
limit of releases to the Nashua. Fault marks, written by the autopilot before looking: contributing land includes the 285 km2 above
Clinton with no cap, or the modelled peak below the dam is over 1.33 times measured in a wet-season storm.

(a) Inflow finder (sim/colab/lf_inflow.py, proto/edge_inflow.py): LF_INFLOW is opt-in and is set by no practice or live plan. When on, an
entry gets a donor gauge's flow by drainage-area ratio, with no reservoir rule and no cap: an entry below the dam takes the full upstream
area, so with a donor above the reservoir it would carry the unregulated flow. Nothing in either file names a reservoir or a release limit.
(b) Default runs: no inflow; rain that falls inside the box on the reservoir and its basin runs through the carved channel past the dam
(LF_DAMS off, no outlet rule; see DRY_DAMS1), so the reservoir holds nothing back (inferred from code). The District shadow run covers the
whole basin, so it passes Wachusett's water the same way.
(c) Kept run with that gauge: open1_ev20180123_base (January). Modelled rise at 01095503 0.20 m against 0.06 m measured (3.3 times);
modelled peak 14.5 h early. score.json holds rise and level, not the modelled peak flow, so the 1.33 flow mark can't be read directly;
the rise points the same way.

Verdict: FAULT by both marks as far as they can be read (no cap in the finder; rise 3.3 times measured). Mend (backlog, not built):
cap the release below Wachusett at the measured 01095503 flow in replays and, in forecasts, at the latest measured Clinton flow held through the run (see the correction below), with the reservoir surface held
as storage (no spill below the crest). Marks before any run: 01095503 modelled peak flow within 1.33 times measured in the kept storms
that reach it; no change of more than 5 cm at any road outside the Nashua below Clinton; Clinton and Framingham no-rain boxes keep 0
closures. No live change; no gain claimed; 26.8 % untouched.

## Correction (1 Jan 05:05Z, the autopilot's own test)
The flat 13.1 m3/s forecast release is the wrong rule. Over 76 storms (2014-2026, the rebuild's hourly 01095503 files: flow in the first
hour of the storm against the 48 h mean), holding the pre-storm release misses by 0.59 m3/s on average (median 0.22), a flat 13.1 by
8.57; holding is nearer in 71 of 76 (24 of 27 storms with 40 mm or more, about 13 % too little water there). Highest hour in any of the
76: 16.8 m3/s. Mend: replays use the measured flow; forecasts hold the latest measured Clinton flow through the run. Not built; marks as above.
