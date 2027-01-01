# DRY_DAMS1: does the old model hold water at the flood-control dams above Maynard? (1 Jan 2027, code read only, no run)

Lead from the autopilot (31 Dec 23:53Z, from the rebuild's river work): ten state flood-control dams above the Assabet at Maynard (Tyler,
Nichols, Hop Brook, Cold Harbor, Rawson Hill, Ross, Brewer, Barefoot, Delaney twice; docs/network/dams_ma.json) hold back storm water.

Answer from the code (sim/colab/w9_lisflood.py, sim/colab/lf_dams.py):
- LF_DAMS is opt-in (default 0). No live or practice plan sets it; only proto/turing/plans/dem_crest1_v1.json does. So the default runs
  have no dam handling at all.
- Even with LF_DAMS=1 the rule holds a lake at its normal pool (the hydro-flattened water the lidar saw) and spills over a weir at the
  crest. A dry flood-control dam has no normal pool and releases through a small low-level outlet; that is not represented.
- With LF_CHAN_ENFORCE=1 (default in the practice plans) the channel path is carved through any embankment down to the pool, and a dry
  dam has none, so the embankment is cut to the stream bed on the channel line (inferred from the docstring, not traced cell by cell).
- So the default old model does not hold storm water at these dams (inferred). Maynard's modelled peaks are not comparable with the
  measured ones as a plain basin: from now on Maynard (USGS 01097000, Assabet) is marked 'below flood dams' in every gauge comparison
  of the old model. No run, no gain claimed; 26.8 % untouched.
- 1 Jan 03Z (autopilot): the French River at Webster rose to 7.74 ft without rain, likely flood-control dam releases upstream (inferred). Webster is also marked 'below flood dams' in the old model's gauge comparisons.
- 1 Jan 07Z (autopilot): the Ware at Barre Plains (01173180) is below Barre Falls Dam; also marked 'below flood dams'. Marked so far: Maynard (01097000), French River at Webster, Ware at Barre Plains.
- 1 Jan 10Z (autopilot): on 28 Dec the Ware near Barre (01172500) and the West River (01111200) hardly moved (7.2 to 9.2 and 8.4 to 8.4 m3/s) because of the dams; both marked 'below flood dams'.
