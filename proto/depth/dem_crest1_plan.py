"""DEM_CREST1 plan (docs/proto/depth/PREREG_DEM_CREST1.md) -> proto/turing/plans/dem_crest1_v1.json."""
import json, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP
OPEN = json.load(open(os.path.join(ROOT, 'proto/turing/plans/open_base_v1.json')))
base = dict(BOX='175000,898000,195000,918000', HOURS='48', STORM='sep2023', LF_RAIN_SCALE='0', LF_ALLOW_DRY='1')
ARMS = dict(a={}, b=dict(LF_BASEFLOW='0'), d=dict(LF_DAMS='1'), e=dict(LF_BASEFLOW='0', LF_DAMS='1'))
P = dict(id='dem_crest1_v1', about='DEM_CREST1 (docs/proto/depth/PREREG_DEM_CREST1.md): Clinton box, no rain, start-water and dam arms',
         results_root='dem_crest1_v1', dest='docs/proto/depth/dem_crest1_v1', common=dict(OPEN['common']),
         tasks=[dict(name=f'dc1_clinton_{a}', storm='sep2023', arm=a, role='DEM_CREST1', env=dict(base, **e)) for a, e in ARMS.items()])
IP.check(P); json.dump(P, open(os.path.join(ROOT, 'proto/turing/plans/dem_crest1_v1.json'), 'w'), indent=1); print(len(P['tasks']))
