# USGS_SWEEP1: what on main still calls waterservices.usgs.gov directly (2 Jan 2027 12:20Z)

WaterServices is switched off on 22 Feb 2027; proto/usgs_api.py is the shared reader (OGC API first, the old service only as a fallback
until then). Its iv() form stays as it is (the rebuild will use it).

| file | calls the old host how | kind | done |
|---|---|---|---|
| proto/flood_sources_log.py (riverroad, every 30 min) | own OGC call, then the old iv service as fallback | live | moved to usgs_api.iv(); the old read kept only for the check |
| sim/colab/lf_inflow.py (legacy_areas, drainage areas for inflow) | old site service first, OGC bbox if it fails | live (model runs) | the old service is skipped from 22 Feb (usgs_api.LEGACY_OFF); OGC from then on |
| proto/obs_fetch.py, sim/gauges_fetch.py, proto/transfer_d456.py, sim/colab/vt_inputs.py | through usgs_api.py already (the host appears in comments and labels) | live / archive | nothing to move |
| proto/gw_scout.py, proto/gw_antecedent.py | direct, groundwater sites (72019) | one-off scouts (Nov 2026) | left; they stop working after 22 Feb |
| tools/usgs_legacy_archive.py, .github/workflows/usgs_archive.yml | direct, by design (saves the old service's records) | archive | left |
| .github/workflows/usgs_api_test.yml, web_probe.yml | the equivalence test and a host probe | test | left |

Check (same gauge read both ways, Actions run 53293539275, 2 Jan 12:15Z): the five river-road gauges (01095375, 01096000, 01096500,
01098530, 01103500) give the same points (2,876 to 2,880 each over 30 days), the same latest value and time and the same highest value
read directly and through usgs_api.py; 0 differ. lf_inflow's change only skips a call after 22 Feb, so it changes nothing before then.
