"""A storm file for the website: the hours that matter, and dry hours after them, because rivers crest and streets reopen after the rain. The river start is that of the storm it comes from.
python -m flood.prep.site_storm <storm> <new name> <first hour> <dry hours after>"""
import json, sys
import numpy as np

old, new, first, dry = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); z = np.load(f'flood/data/storms/{old}.npz'); assert z['rain'][:first].max(initial=0) == 0, 'rain would be cut off'
more = lambda a: np.concatenate([a[first:], np.zeros((dry, *a.shape[1:]), a.dtype)]); t0 = str(np.datetime64(str(z['t0'])[:13], 'h') + np.timedelta64(first, 'h'))
np.savez_compressed(f'flood/data/storms/{new}.npz', **{k: more(z[k]) for k in ('paved', 'soil', 'rain')}, lat=z['lat'], lon=z['lon'], t0=t0, lead='0')
f = 'flood/data/base_flow.json'; b = json.load(open(f)); b[new] = b[old]; json.dump(b, open(f, 'w'), indent=0); print(new, 'from', t0, len(z['rain']) - first, 'hours and', dry, 'dry ones, river start', b[new])
