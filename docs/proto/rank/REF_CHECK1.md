# REF_CHECK1: are the old model's baselines picked by name? (1 Jan 2027 22:10Z; read-only audit, from the autopilot)

Check written beforehand: every baseline in the reported tables is named explicitly, and 26.8 % (33/123) is reproduced from the named files.

- proto/score.py: the gauge base is the 12 h pre-storm median of the named storm's own gauge file (docs/proto/obs/gauges_<storm>.json,
  picked by the run's storm id); no newest-file or position pick. Pass.
- proto/events_open_report.py: each result set is a named folder (SETS); the practice number pairs base_v1 with the named swap set.
- proto/label_audit1.py, key_compare1.py, design_vs_storm1.py, repeat_key1.py: keys and result sets are named files (rows.csv,
  open_clean_rebuild.json, roads_10yr.csv, dips_rebuild_seen_fill.npz). One silent rule found and closed: runs() let a storm that sits
  twice in one set be taken from the last folder in sort order. No set has a double today (base_v1 62, bw0_v1 15, cc sets the same); it now
  stops with the storm's name instead. Tables unchanged.
- 26.8 % (33/123): named in docs/proto/audit/DATA_REASSESS.md (the 25 base runs of inflow_v1, label set 'published + written records',
  SCORE_AUDIT=1, proto/audit_eval.py). It is NOT re-computed here: that would score the held-out storms again, which stays closed. The
  number stands as registered, with the clean-key reading beside it (rebuild, 31 Dec).
