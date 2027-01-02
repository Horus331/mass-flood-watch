# FREEZE_OLD1: the old model is frozen (2 Jan 2027 13:10Z; Mo's research protocol)

- Frozen version: main commit b62d81156a73a39ddee76be4ccdb970860d5a74d. The live 2 Jan 06Z forecast ran at ff3311ba6c; between the two only
  proto/turing/forecast_d3.slurm (PUBLISH_ONCE1, publishing only) and sim/colab/lf_inflow.py (USGS_SWEEP1, an opt-in path the live
  forecast does not use) changed. Last change to the solver or the closure reading: 668554d3c (31 Dec; opt-ins, off by default).
- Live settings (forecast_d3 status, 2 Jan 06Z): LF_BASEFLOW_WATER=0 LF_CN_SCALE=0.88 LF_HRRR_NBHD=20,90 LF_INFIL_MMH=2 LF_LOSS=cn LF_PHASE=1
  LF_SPINUP_H=12; 20 m; 8 time-lagged HRRR cycles, likely closed = 2 of 8; closure P = Phi((peak depth - 0.30 m) / 0.10 m).
- Frozen files and their sha256: docs/proto/freeze_old_model.json (48 files: sim/colab, the closure, forecast and publishing code, the road,
  crossing and inlet data). Check: python tools/freeze_check.py check (exit 1 if any differs).
- Rules: no change to model code, settings, thresholds or data; no scoring. The site, the loggers and storm warnings keep running. A mend
  of something broken is logged below with its commit, and the freeze list is rewritten only for that mend.
- Reported results of the old model, each kept apart with its commit, files, test set and number of places: project file
  mass-flood-watch/protocol/evidence/old_model_results.md. None of them was scored on this frozen live version.

## Mends after the freeze
(none yet)
