"""Drainage development check readout (docs/proto/drainage/SWMM_PLAN.md section 5): compare the ref / chunk / drain runs of
proto/turing/drainnet_dev.slurm.  Reported, not scored; the seven Marlborough sites are not a test.

    python proto/drainage/devcheck.py mdev_marlborough_aug2023_ref mdev_marlborough_aug2023_chunk mdev_marlborough_aug2023_drain

Writes results/<drain run>/devcheck.md (and prints it):
  1. the seven sites: segment P (p_depth) and the 40 m max depth, per run
  2. the first 10 overflowing nodes (drain run), with the nearest site within 300 m
  3. closures in the town (P >= 0.5): added and removed, chunk vs ref (restarts alone) and drain vs chunk (the drainage itself), listed
  4. the mass balance of the drain run
"""
import json, math, os, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def load(name, f):
    p = os.path.join(ROOT, 'results', name, f)
    return json.load(open(p)) if os.path.exists(p) else None


def closures(seg, town_of, town):
    P = dict(zip(seg['inbox'], seg['p_depth']))
    return {i for i, p in P.items() if (p or 0) >= 0.5 and (town_of(i) or '').lower() == town}, P


def main(names):
    ref, chk, drn = names
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); PR = G['props']
    town = ref.split('_')[1]; town_of = lambda i: PR['town'][i]; road_of = lambda i: PR['road'][i]
    S = json.load(open(os.path.join(ROOT, 'docs', 'proto', town, 'sites.json')))['sites'] if os.path.exists(os.path.join(ROOT, 'docs', 'proto', town, 'sites.json')) else []
    L = [f'# Drainage development check: {town} ({ref.split("_")[2]})', '',
         'Development only (SWMM_PLAN.md section 5); nothing here is a test result. ref = one solver call as deployed; chunk = the same '
         '5-min restarts with no pipes; drain = the mapped network (option (a)).', '']
    seg = {n: load(n, 'seg.json') for n in names}; ms = {n: load(n, 'marl_sites.json') for n in names}
    # 1. sites
    L += ['## 1. The seven sites', '', '| Site | ' + ' | '.join(f'P {n.split("_")[-1]}' for n in names) + ' | ' +
          ' | '.join(f'depth 40 m {n.split("_")[-1]}' for n in names) + ' |', '|---|' + '---|' * (2 * len(names))]
    for s in S:
        ps, ds = [], []
        for n in names:
            P = dict(zip(seg[n]['inbox'], seg[n]['p_depth'])) if seg[n] else {}
            ps.append(max([P.get(i, 0) or 0 for i in s['segments']], default=None))
            g = ((ms[n] or {}).get('sites') or {}).get(s['id']) or {}; ds.append(g.get('max_depth_40m'))
        L.append(f"| {s['id']} {s.get('label', '')[:40]} | " + ' | '.join('-' if p is None else f'{p:.2f}' for p in ps) + ' | ' +
                 ' | '.join('-' if d is None else f'{d:.2f}' for d in ds) + ' |')
    # 2. first overflowing nodes
    dr = load(drn, 'drainnet.json') or {}
    L += ['', '## 2. First overflowing nodes (drain run)', '']
    if dr:
        from pyproj import Transformer
        tr = Transformer.from_crs('EPSG:26986', 'EPSG:4326', always_xy=True); fw = Transformer.from_crs('EPSG:4326', 'EPSG:26986', always_xy=True)
        N = {n['id']: n for n in json.load(open(os.path.join(ROOT, 'data', 'drainage', town, 'network.json')))['nodes']}
        sxy = [(s['id'], *fw.transform(s['lon'], s['lat'])) for s in S]
        L += ['| # | node | type | hour | max surcharge m3/s | lon, lat | nearest site within 300 m |', '|---|---|---|---|---|---|---|']
        for k, o in enumerate(dr.get('first_overflowing_nodes', [])[:10]):
            n = N.get(o['id'], {}); lon, lat = tr.transform(n.get('x', 0), n.get('y', 0))
            near = min(((math.hypot(x - n.get('x', 0), y - n.get('y', 0)), i) for i, x, y in sxy), default=(1e9, None))
            L.append(f"| {k + 1} | {o['id']} | {n.get('type')} | {o['t_h']} | {o['max_m3s']} | {lon:.5f}, {lat:.5f} | "
                     f"{near[1] + f' ({near[0]:.0f} m)' if near[0] <= 300 else '-'} |")
        L += ['', f"Nodes that overflowed at least once: {dr.get('nodes_overflowing')}. Network: {json.dumps(dr.get('counts'))}"]
    else:
        L.append('no drainnet.json')
    # 3. closures
    L += ['', f'## 3. Closures in {town.title()} (P >= 0.5)', '']
    C = {n: closures(seg[n], town_of, town)[0] if seg[n] else set() for n in names}
    for a, b, what in ((ref, chk, 'chunk vs ref: what the restarts alone change'), (chk, drn, 'drain vs chunk: what the pipes change')):
        add, rem = sorted(C[b] - C[a]), sorted(C[a] - C[b])
        L += [f'**{what}:** {len(C[a])} -> {len(C[b])}; added {len(add)}, removed {len(rem)}', '']
        for lab, ids in (('added', add), ('removed', rem)):
            if ids: L.append(f'- {lab}: ' + '; '.join(f'{i} {road_of(i) or "(unnamed)"}' for i in ids[:60]) + (' ...' if len(ids) > 60 else ''))
        L.append('')
    # 4. mass balance
    L += ['## 4. Mass balance (drain run)', '', '```', json.dumps(dict(totals_m3=dr.get('totals_m3'), pending_return_m3=dr.get('pending_return_m3'),
                                                                     mass_balance=dr.get('mass_balance'), failed=dr.get('failed')), indent=1), '```']
    for n in names:
        m = load(n, 'flood_meta.json') or {}
        L.append(f"- {n}: solver {m.get('runtime_s')} s, peak wet {m.get('peak_wet_km2')} km2")
    txt = '\n'.join(L) + '\n'; open(os.path.join(ROOT, 'results', drn, 'devcheck.md'), 'w').write(txt); print(txt)


if __name__ == '__main__':
    main(sys.argv[1:4])
