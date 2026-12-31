"""AQUEDUCT1 step d mark: share of roads within 60 m of the dropped aqueduct lines inside each run's top 3 % (PREREG_AQUEDUCT1.md).

    python proto/aqueduct1_near.py turing <NAME>        # on Turing: results/<NAME>/near60.json (roads within 60 m of a cell that is a
                                                        # channel in channels30 and not in channels30_v3, District 3; ROAD_LINES1 pieces)
    python proto/aqueduct1_near.py crossings <NAME>     # on Turing: results/<NAME>/crossings_near.json (District 3 crossings within 20 m of a
                                                        # dropped cell, with the distance to the nearest channel kept in v3 and the stream class)
    python proto/aqueduct1_near.py share <near60.json>  # top-3 % share per result set, against roads 300-1500 m away
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
D3 = (128000, 856000, 206000, 946000)


def turing(name):
    from huggingface_hub import hf_hub_download
    from pyproj import Transformer
    REPO = 'mohabeldokla/mass-flood-watch-tiles'; TOK = os.environ.get('HF_TOKEN')
    V1 = np.load(hf_hub_download(REPO, 'data/channels30/channels30.npz', repo_type='dataset', token=TOK))
    V3 = np.load(hf_hub_download(REPO, 'data/channels30_v3/channels30.npz', repo_type='dataset', token=TOK))
    M = json.load(open(hf_hub_download(REPO, 'data/channels30/channels30_meta.json', repo_type='dataset', token=TOK)))
    sx0, sy0, sx1, sy1 = M['box']; res = M['res_m']
    rr, cc = np.nonzero(V1['chan'] & ~V3['chan']); X = sx0 + (cc + 0.5) * res; Y = sy1 - (rr + 0.5) * res
    k = (X >= D3[0]) & (X < D3[2]) & (Y >= D3[1]) & (Y < D3[3]); X, Y = X[k], Y[k]
    N = json.load(open(os.path.join(ROOT, 'docs', 'site', 'data', 'forecast_d3', 'network.json'))); tr = Transformer.from_crs(4326, 26986, always_xy=True)
    from scipy.spatial import cKDTree
    T = cKDTree(np.c_[X, Y]); near, ring = set(), set()
    for sid, g in zip(N['id'], N['g']):
        v = np.asarray(g, np.int64); x, y = tr.transform(np.cumsum(v[0::2]) / 1e5, np.cumsum(v[1::2]) / 1e5)
        x, y = np.atleast_1d(x), np.atleast_1d(y)
        if len(x) > 1:      # points every ~10 m along each piece, pieces never joined (ROAD_LINES1)
            L = np.hypot(np.diff(x), np.diff(y)); n = np.maximum(1, (L // 10).astype(int))
            x = np.concatenate([np.linspace(x[i], x[i + 1], n[i] + 1) for i in range(len(L))]); y = np.concatenate([np.linspace(y[i], y[i + 1], n[i] + 1) for i in range(len(L))])
        d, _ = T.query(np.c_[x, y]); dm = float(d.min())
        if dm <= 60: near.add(int(sid))
        elif 300 <= dm <= 1500: ring.add(int(sid))
    ring -= near
    R = os.path.join('results', name); os.makedirs(R, exist_ok=True)
    json.dump(dict(rule='AQUEDUCT1 near-line roads (proto/aqueduct1_near.py)', dropped_cells_d3=int(len(X)), near60=sorted(near), ring300_1500=sorted(ring)),
              open(os.path.join(R, 'near60.json'), 'w'))
    print(len(X), 'dropped channel cells in District 3;', len(near), 'roads within 60 m;', len(ring), 'in the 300-1500 m ring')


def _grids():
    from huggingface_hub import hf_hub_download
    REPO = 'mohabeldokla/mass-flood-watch-tiles'; TOK = os.environ.get('HF_TOKEN')
    V1 = np.load(hf_hub_download(REPO, 'data/channels30/channels30.npz', repo_type='dataset', token=TOK))
    V3 = np.load(hf_hub_download(REPO, 'data/channels30_v3/channels30.npz', repo_type='dataset', token=TOK))
    M = json.load(open(hf_hub_download(REPO, 'data/channels30/channels30_meta.json', repo_type='dataset', token=TOK)))
    return V1, V3, M


def sclass(name):
    s = (name or '').strip().lower()
    return 'none' if s in ('', 'none', 'null') else 'aqueduct' if 'aqueduct' in s else 'unnamed' if s.startswith('unnamed') or s in ('unknown', 'stream') else 'named'


def crossings(name):
    from pyproj import Transformer
    from scipy.spatial import cKDTree
    V1, V3, M = _grids(); sx0, sy0, sx1, sy1 = M['box']; res = M['res_m']
    def xy(mask):
        rr, cc = np.nonzero(mask); return np.c_[sx0 + (cc + 0.5) * res, sy1 - (rr + 0.5) * res]
    TD, TK = cKDTree(xy(V1['chan'] & ~V3['chan'])), cKDTree(xy(V3['chan']))
    J = json.load(open(os.path.join(ROOT, 'docs', 'network', 'crossings_all.json'))); C = J['columns']; ix = {c: i for i, c in enumerate(C)}
    tr = Transformer.from_crs(4326, 26986, always_xy=True); out = []
    for r in J['rows']:
        if r[ix['d3']] != 1: continue
        x, y = tr.transform(r[ix['lon']], r[ix['lat']]); dd, _ = TD.query((x, y))
        if dd > 20: continue
        dk, _ = TK.query((x, y))
        out.append(dict(id=r[ix['id']], road=r[ix['road']], stream=r[ix['stream']], cls=sclass(r[ix['stream']]), d_drop=round(float(dd), 1), d_kept=round(float(dk), 1)))
    lead = [o for o in out if o['d_kept'] > 60 and o['cls'] in ('unnamed', 'aqueduct', 'none')]
    from collections import Counter
    R = os.path.join('results', name); os.makedirs(R, exist_ok=True)
    json.dump(dict(rule='AQUEDUCT1 crossings within 20 m of a dropped cell (proto/aqueduct1_near.py crossings)', n=len(out), by_class=Counter(o['cls'] for o in out),
                   lead_over60_from_kept=len(lead), lead_by_class=Counter(o['cls'] for o in lead), rows=out), open(os.path.join(R, 'crossings_near.json'), 'w'))
    print(len(out), 'crossings within 20 m of a dropped cell;', len(lead), 'more than 60 m from a kept channel (unnamed, aqueduct or no name)')


def share(path):
    import score_v2 as SV
    J = json.load(open(path)); near, ring = set(J['near60']), set(J['ring300_1500']); out = {}
    for dest in ('base_v1', 'bw0_v1', 'aq1_d_v1', 'aq1_d2_v1'):
        Dd = os.path.join(ROOT, 'docs', 'proto', 'events_open', dest); a = b = na = nb = 0; runs = 0
        for t in sorted(os.listdir(Dd)) if os.path.isdir(Dd) else []:
            ps, pg = os.path.join(Dd, t, 'score_v2.json'), os.path.join(Dd, t, 'segpd.json')
            if not (os.path.exists(ps) and os.path.exists(pg)): continue
            if dest == 'base_v1' and not any(os.path.exists(os.path.join(ROOT, 'docs', 'proto', 'events_open', 'bw0_v1', t.replace('open1_', 'bw0_'), 'segpd.json')) for _ in [0]): continue
            d = json.load(open(ps)); g = json.load(open(pg)); n = d['domains']['box']['n_segments']; k = int(round(0.03 * n))
            key = SV.rank_key(g['p'], np.asarray(g['depth'], float)); o = np.argsort(-key, kind='mergesort'); top = {int(g['segment'][i]) for i in o[:k]}
            segs = {int(s) for s in g['segment']}; sn, sr = segs & near, segs & ring
            a += len(top & sn); na += len(sn); b += len(top & sr); nb += len(sr); runs += 1
        out[dest] = dict(runs=runs, near_in_top=a, near=na, near_share=round(a / na, 3) if na else None, ring_in_top=b, ring=nb, ring_share=round(b / nb, 3) if nb else None)
    print(json.dumps(out, indent=1)); return out


if __name__ == '__main__':
    {'turing': turing, 'crossings': crossings, 'share': share}[sys.argv[1]](sys.argv[2])
