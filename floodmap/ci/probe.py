"""What the data store holds for this system: elevation tiles, soils, channels (read only)."""
import json, os, sys, numpy as np
from huggingface_hub import HfApi, hf_hub_download
R = 'mohabeldokla/mass-flood-watch-tiles'; T = os.environ.get('HF_TOKEN')
api = HfApi(token=T); inf = api.dataset_info(R); print('private', inf.private)
fs = api.list_repo_files(R, repo_type='dataset'); d = {}
for f in fs: k = '/'.join(f.split('/')[:2]); d[k] = d.get(k, 0) + 1
print(json.dumps({k: v for k, v in d.items() if k.startswith('data')}, indent=0)); print('other', sum(v for k, v in d.items() if not k.startswith('data')))
g = lambda f: hf_hub_download(R, f, repo_type='dataset', token=T)
idx = json.load(open(g('data/dem10/index.json')))
for y in range(960000, 830000, -20000):
    print(y - 20000, ' '.join(f"{next((v['valid'] for v in idx.values() if v['x'] == x and v['y'] == y - 20000), -1):6.2f}" for x in range(100000, 260000, 20000)))
print('x from', 100000, 'step 20000; sample', list(idx.items())[:2])
for m in ('soils30/soils30_meta.json', 'channels30/channels30_meta.json', 'soils_ga/ga_params.json'):
    M = json.load(open(g('data/' + m))); print(m, {k: (v if len(str(v)) < 200 else str(v)[:200]) for k, v in M.items()})
for m in ('soils30/soils30.npz', 'channels30/channels30.npz', 'soils_ga/mukey30_d3.npz'):
    Z = np.load(g('data/' + m)); print(m, {k: (Z[k].shape, str(Z[k].dtype)) for k in Z.files})
