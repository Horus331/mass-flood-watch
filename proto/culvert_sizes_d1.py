"""D1: fill culvert sizes of the deployed (v1) crossings from the NAACC 30 Nov 2026 snapshot and the Marlborough hydraulic vulnerability
points.  Rules: docs/proto/culvert_sizes/PREREG_D1.md (frozen first).  Positions are never changed and no row is added.

    python proto/culvert_sizes_d1.py build                 # -> docs/network/crossings_d1.json + docs/proto/culvert_sizes/BUILD.md
    python proto/culvert_sizes_d1.py turing <NAME> ...     # on Turing: results/<NAME>/culv_d1.json (p_culvert, v1 and d1, from the run's xings.json)
    python proto/culvert_sizes_d1.py readout               # -> docs/proto/culvert_sizes/result.json + RESULT.md (PREREG_D1 §3)
"""
import os, sys, json, re, zipfile, io, argparse
from collections import Counter

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto'))
D = os.path.join(ROOT, 'docs', 'proto', 'culvert_sizes')
V1 = os.path.join(ROOT, 'docs', 'network', 'crossings_all.json')
OUT = os.path.join(ROOT, 'docs', 'network', 'crossings_d1.json')
SNAP = os.path.join(ROOT, 'data', 'naacc', '2026-11-30', 'naacc-crossings-detailed.zip')
HVP = os.path.join(ROOT, 'docs', 'proto', 'marlborough', 'hvp_match.json')
BARREL = ('shape', 'span_m', 'rise_m', 'material', 'inlet', 'n_barrels', 'fill_m', 'slope_pct', 'length_m')
IN, FT = 0.0254, 0.3048


def has_size(r, ix):
    sh, ri, sp = r[ix['shape']], r[ix['rise_m']], r[ix['span_m']]
    return bool(sh) and bool(ri) and ri > 0 and (sh == 'circular' or bool(sp))


def parse_city(size):
    """'24' / '24 in' / '24"' -> circular; 'W x H' (ft) -> box.  Anything else -> None (no guess)."""
    if size is None: return None
    s = str(size).strip().lower().replace('"', ' in').replace("'", ' ft')
    m = re.fullmatch(r'(\d+(?:\.\d+)?)\s*(in|inch|inches)?(\s*(rcp|cmp|pipe|dia\.?|diameter))?', s)
    if m:
        d = float(m.group(1)) * IN
        return dict(shape='circular', span_m=round(d, 3), rise_m=round(d, 3)) if 0.1 <= d <= 4.0 else None
    m = re.fullmatch(r'(\d+(?:\.\d+)?)\s*(ft)?\s*[x×]\s*(\d+(?:\.\d+)?)\s*(ft)?', s)
    if m:
        w, h = float(m.group(1)) * FT, float(m.group(3)) * FT
        return dict(shape='box', span_m=round(w, 3), rise_m=round(h, 3)) if 0.2 <= w <= 12 and 0.2 <= h <= 6 else None
    return None


def build():
    import naacc_merge as NM
    X = json.load(open(V1)); C = X['columns']; R = X['rows']
    if 'size_src' not in C: C.append('size_src'); [r.append(None) for r in R]
    ix = {c: i for i, c in enumerate(C)}
    for r in R:
        if has_size(r, ix): r[ix['size_src']] = 'v1'
    with zipfile.ZipFile(SNAP) as z: S = NM.clean_naacc(io.BytesIO(z.read('naacc-crossings-detailed.csv')))
    n = Counter(); skipped = Counter()
    for r in R:                                             # source 1: existing NAACC link only
        code = r[ix['naacc_code']]
        if not code or code not in S: continue
        s = S[code]; n['linked_in_snapshot'] += 1
        newer = (s.get('date') or '') > str(r[ix['naacc_date']] or '')
        if not s.get('shape') or not s.get('rise_m'): skipped['naacc_no_barrel'] += 1; continue
        if has_size(r, ix) and not newer: continue
        for f in BARREL:
            if s.get(f) is not None: r[ix[f]] = s[f]
        r[ix['naacc_date']] = s.get('date'); r[ix['size_src']] = 'naacc_2026-11-30'; n['naacc_filled_or_newer'] += 1
    H = json.load(open(HVP)); byid = {r[ix['id']]: r for r in R}
    for h in H['rows']:                                     # source 2: Marlborough city layer, nearest v1 crossing within 30 m
        if h.get('near_id') is None or (h.get('near_m') or 99) > 30: continue
        r = byid.get(h['near_id'])
        if r is None: continue
        if h.get('type', '').upper() == 'BRIDGE': skipped['city_bridge'] += 1; continue
        if r[ix['size_src']] in ('v1', 'naacc_2026-11-30'): skipped['city_has_naacc_or_v1'] += 1; continue
        z = parse_city(h.get('size'))
        if z is None: skipped['city_no_size'] += 1; continue
        if r[ix['size_src']] == 'city_marlborough': skipped['city_duplicate'] += 1; continue
        for f, v in z.items(): r[ix[f]] = v
        r[ix['size_src']] = 'city_marlborough'; n['city_filled'] += 1
    d3 = [r for r in R if r[ix['d3']]]
    cnt = Counter(r[ix['size_src']] or 'none' for r in d3)
    X['columns'] = C; X['rows'] = R
    X.setdefault('sources', {})['d1'] = dict(prereg='docs/proto/culvert_sizes/PREREG_D1.md', naacc_snapshot='data/naacc/2026-11-30', city=HVP, counts=dict(n), skipped=dict(skipped))
    json.dump(X, open(OUT, 'w'), separators=(',', ':'), default=str)
    os.makedirs(D, exist_ok=True)
    L = ['# D1 build: crossings_d1.json', '', 'Rules `PREREG_D1.md` §2. Positions unchanged; no row added; ' + f'{len(R)} rows (v1 {len(json.load(open(V1))["rows"])}).', '',
         '| District 3 crossings by size source | n |', '|---|---|'] + [f'| {k} | {v} |' for k, v in sorted(cnt.items())] + \
        [f'| **sized in total** | **{sum(v for k, v in cnt.items() if k != "none")}** of {len(d3)} |', '',
         'All rows: ' + ', '.join(f'{k} {v}' for k, v in sorted(n.items())) + '; skipped: ' + ', '.join(f'{k} {v}' for k, v in sorted(skipped.items())) + '.']
    open(os.path.join(D, 'BUILD.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


def rows_of(path):
    X = json.load(open(path)); C = X['columns']; i = C.index('d3')
    return [dict(zip(C, r)) for r in X['rows'] if r[i]]


def turing(names):
    """Overtopping layer with v1 and d1 sizes from the solve's own peak flows (xings.json).  Flow-based crossings only (PREREG_D1 B1);
    the depth fallback needs the full post and is not used.  Nothing else is recomputed."""
    import prototype as P
    work = os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    V = {'v1': rows_of(V1), 'd1': rows_of(OUT)}
    for name in names:
        res = os.path.join(ROOT, 'results', name); meta = json.load(open(os.path.join(res, 'flood_meta.json')))
        xf = os.path.join(work, 'run_' + meta['run'], 'out', 'xings.json')
        out = dict(name=name, run=meta.get('run'), xings=os.path.exists(xf))
        if out['xings']:
            XJ = json.load(open(xf)); XC = XJ.get('crossings', [])
            xq = {c['id']: c for c in XC if c.get('q_peak_m3s') is not None}
            out['n_flow'] = len(xq); out['n_crossings'] = len(XC); out['qout'] = XJ.get('qout')
            out['keys_first'] = sorted(XC[0].keys()) if XC else []; out['n_q_positive'] = sum(1 for c in XC if (c.get('q_peak_m3s') or 0) > 0)
            for k, R in V.items():
                out[k] = [dict(id=r['id'], p=round(r['p'], 4), q=r.get('q_m3s'), qc=r.get('q_crest_m3s')) for r in P.culvert_probability(R, xq, {}, meta) if r.get('q_m3s') is not None]
        json.dump(out, open(os.path.join(res, 'culv_d1.json'), 'w'), separators=(',', ':'))
        print(name, out['xings'], out.get('n_flow'), len(out.get('v1', [])), len(out.get('d1', [])))


def readout():
    """PREREG_D1 §3 A3 and B1-B3 from the published culv_d1.json files (A1-A2 are read from the runs' seg.json elsewhere: unchanged by
    construction, the post-only readout does not touch p_depth)."""
    import numpy as np, recal_eval as RE, district_map_eval as DM
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True)
    R1 = {r['id']: r for r in rows_of(OUT)}
    city = {i for i, r in R1.items() if r.get('size_src') == 'city_marlborough'}
    xy = {i: tr.transform(r['lon'], r['lat']) for i, r in R1.items()}
    res = dict(prereg='docs/proto/culvert_sizes/PREREG_D1.md', development={}, heldout={})
    def load(st):
        f = os.path.join(ROOT, 'docs', 'proto', 'turing', f'dm_{st}_d1q', 'culv_d1.json')   # fresh solves (PREREG_D1 execution note 2): the _ref runs lost their flux files
        return json.load(open(f)) if os.path.exists(f) else None
    for st in DM.DEV:
        c = load(st); res['development'][st] = None if not c or not c.get('xings') else {k: dict(scored=len(c[k]), p_ge_50=sum(x['p'] >= 0.5 for x in c[k])) for k in ('v1', 'd1')}
    tot = {k: dict(sites_near=0, sites_p50=0, sites_top3=0) for k in ('v1', 'd1', 'd1_no_city')}
    for st in DM.OOS:
        c = load(st)
        if not c or not c.get('xings'): res['heldout'][st] = None; continue
        lab = RE.site_xy(st); row = {}
        sites = [j for i in (DM.oos_sites(st) or []) for j in [i.split('+')[0]]]
        for k in ('v1', 'd1', 'd1_no_city'):
            L = c['d1'] if k != 'v1' else c['v1']
            if k == 'd1_no_city': L = [x for x in L if x['id'] not in city] + [x for x in c['v1'] if x['id'] in city]
            P = {x['id']: x['p'] for x in L}; ranked = sorted(P.values(), reverse=True); thr = ranked[max(0, int(np.ceil(0.03 * len(ranked))) - 1)] if ranked else 1
            near = p50 = top = 0
            for sid in sites:
                ll = lab.get(sid) or RE.REMOVED_LABELS.get(sid)
                if not ll: continue
                sx, sy = tr.transform(*ll); ids = [i for i in P if (xy[i][0] - sx) ** 2 + (xy[i][1] - sy) ** 2 <= 60.0 ** 2]
                if ids: near += 1; m = max(P[i] for i in ids); p50 += m >= 0.5; top += m >= thr
            row[k] = dict(scored=len(P), sites_near=near, sites_p50=p50, sites_top3=top)
            for f in ('sites_near', 'sites_p50', 'sites_top3'): tot[k][f] += row[k][f]
        res['heldout'][st] = row
    res['heldout_totals'] = tot
    json.dump(res, open(os.path.join(D, 'result.json'), 'w'), indent=1)
    L = ['# D1 culvert sizes: overtopping-layer readout (reporting only)', '', 'Rules `PREREG_D1.md` (frozen first). Flow-based crossings only.', '',
         '| Storm | scored v1 / d1 | sites with a crossing within 60 m | sites P ≥ 0.5 v1 / d1 / d1 without city | sites in top 3 % v1 / d1 / d1 without city |', '|---|---|---|---|---|']
    for st, r in res['heldout'].items():
        if r is None: L.append(f'| {st} | not available | | | |'); continue
        L.append(f"| {st} | {r['v1']['scored']} / {r['d1']['scored']} | {r['v1']['sites_near']} / {r['d1']['sites_near']} | {r['v1']['sites_p50']} / {r['d1']['sites_p50']} / {r['d1_no_city']['sites_p50']} | {r['v1']['sites_top3']} / {r['d1']['sites_top3']} / {r['d1_no_city']['sites_top3']} |")
    t = tot; L.append(f"| **total** | | {t['v1']['sites_near']} / {t['d1']['sites_near']} | {t['v1']['sites_p50']} / {t['d1']['sites_p50']} / {t['d1_no_city']['sites_p50']} | {t['v1']['sites_top3']} / {t['d1']['sites_top3']} / {t['d1_no_city']['sites_top3']} |")
    L += ['', 'Development storms (A3, crossings with p_culvert ≥ 0.5, v1 / d1): ' + '; '.join(f"{st} {r['v1']['p_ge_50']} / {r['d1']['p_ge_50']}" if r else f'{st} not available' for st, r in res['development'].items()) + '.',
          '', 'No pass/fail (PREREG_D1 §3). The overtopping layer is not part of p_close; p_depth and closures are not touched by this readout.']
    open(os.path.join(D, 'RESULT.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['build', 'turing', 'readout']); ap.add_argument('names', nargs='*'); a = ap.parse_args()
    {'build': build, 'readout': readout}.get(a.cmd, lambda: turing(a.names))()
