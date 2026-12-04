"""P1 fine-grid benchmark: one-way nesting inputs and the convergence readout (docs/proto/finegrid/PREREG.md, Amendment 1).

    python proto/finegrid_nest.py flowlines --box L1                     # GitHub runner: NHDPlus HR flowlines around the run box
         -> docs/proto/finegrid/inputs/L1_flowlines.json  (w9 LF_FINE_CHAN: channels rasterised at the run grid)
         -> docs/proto/finegrid/inputs/L1_entries.json    (where mapped streams >= MIN_KM2 enter the run box)
    python proto/finegrid_nest.py gauges --storm sep2023                 # obs gauges of the storm + the entry points of its boxes
         -> docs/proto/finegrid/inputs/gauges_sep2023_nest.json           (LF_GAUGES of the 20 m District run: flow series at every entry)
    python proto/finegrid_nest.py inflows --box L1 --coarse <run out dir> --out <file>   # Turing, after the 20 m District run
    python proto/finegrid_nest.py selftest

The run box of every fine run is the lidar extent of proto/finegrid_dem.py (the PREREG box + 200 m on every side); the readouts use the
PREREG box only, so the 200 m margin keeps the edge (inflow points, free outflow) away from the roads that are scored.
"""
import os, sys, json, math, argparse
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab'))
from finegrid_dem import BOXES, PAD
INP = os.path.join(ROOT, 'docs', 'proto', 'finegrid', 'inputs')
STORMS = {'sep2023': ['L1', 'L2'], 'aug2021': ['W1'], 'aug2023b': ['M1']}
MIN_KM2 = 0.5        # Amendment 1: streams draining >= 0.5 km2 enter as inflows (first-order streams; the box is ~2.4 km across)
DEDUPE_M = 250.0     # Amendment 1: > the 220 m block over which the 20 m run reports flow, so no two entries share a block
FETCH_PAD = 2000.0   # flowlines fetched this far beyond the run box (upstream geometry for the entries, nothing else)


def run_box(b):
    x0, y0, x1, y1 = BOXES[b]; return (x0 - PAD, y0 - PAD, x1 + PAD, y1 + PAD)


def bankfull(A):
    """Bieger et al. (2015) as sim/channels_grid.py and vt_inputs: width and depth (m) from the upstream area (km2)."""
    A = max(A, 0.01); return 2.70 * A ** 0.352 * ((A / 500.0) ** 0.15 if A > 500 else 1.0), 0.30 * A ** 0.213


def cmd_flowlines(a):
    import vt_inputs as V
    from pyproj import Transformer
    rb = run_box(a.box); x0, y0, x1, y1 = rb; fb = (x0 - FETCH_PAD, y0 - FETCH_PAD, x1 + FETCH_PAD, y1 + FETCH_PAD)
    svc = 'https://hydro.nationalmap.gov/arcgis/rest/services/NHDPlus_HR/MapServer'
    L = V.get(svc, dict(f='json')).json()['layers']
    net = [l for l in L if 'flowline' in l['name'].lower() and 'network' in l['name'].lower()]
    lid = (net or [l for l in L if 'flowline' in l['name'].lower()])[0]['id']
    w, s, e, n = V.lonlat_bbox(fb); feats = []; off = 0
    while True:
        r = V.get(f'{svc}/{lid}/query', dict(geometry=f'{w},{s},{e},{n}', geometryType='esriGeometryEnvelope', inSR=4326, spatialRel='esriSpatialRelIntersects',
                                             outFields='*', returnGeometry='true', outSR=4326, f='geojson', resultOffset=off, resultRecordCount=2000))
        if r is None: raise SystemExit('NHDPlus HR query failed')
        q = r.json(); fs = q.get('features', []); feats += fs; off += len(fs)
        if len(fs) < 2000 and not q.get('properties', {}).get('exceededTransferLimit'): break
    if not feats: raise SystemExit('no flowlines')
    keys = {k.lower(): k for k in feats[0]['properties']}; ka = keys.get('totdasqkm'); kf = keys.get('ftype')
    to_m = Transformer.from_crs(4326, 26986, always_xy=True)
    LX = []
    for f in feats:
        g = f['geometry']; pr = f['properties']; A = float(pr.get(ka) or 0) if ka else 0.0
        parts = g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
        for P in parts:
            xs, ys = to_m.transform([p[0] for p in P], [p[1] for p in P])
            LX.append(dict(a=round(A, 3), ft=int(pr.get(kf) or 0) if kf else 0, n=pr.get('GNIS_Name') or pr.get('gnis_name') or '',
                           xy=[[round(x, 1), round(y, 1)] for x, y in zip(xs, ys)]))
    E = entries(LX, rb)
    os.makedirs(INP, exist_ok=True)
    json.dump(dict(box=a.box, run_box=rb, fetch_box=fb, source=f'{svc}/{lid} (NHDPlus HR network flowlines, TotDASqKm = full upstream area)',
                   bankfull='Bieger et al. 2015: width 2.70 A^0.352, depth 0.30 A^0.213 (A km2), as channels30', lines=LX),
              open(f'{INP}/{a.box}_flowlines.json', 'w'), separators=(',', ':'))
    json.dump(dict(box=a.box, run_box=rb, min_km2=MIN_KM2, dedupe_m=DEDUPE_M, entries=E), open(f'{INP}/{a.box}_entries.json', 'w'), indent=1)
    print(a.box, len(LX), 'flowline parts;', len(E), 'entries:', [(round(e['area_km2'], 2), e['edge'], e['name']) for e in E])


def entries(LX, rb, min_km2=MIN_KM2, dedupe_m=DEDUPE_M):
    """vt_inputs.entry_points on the run box: where flowlines (digitised downstream) cross the edge from outside to inside."""
    from pyproj import Transformer
    inv = Transformer.from_crs(26986, 4326, always_xy=True); x0, y0, x1, y1 = rb; E = []
    ins = lambda p: x0 < p[0] < x1 and y0 < p[1] < y1
    for L in LX:
        if L['a'] < min_km2: continue
        P = L['xy']
        for a_, b_ in zip(P[:-1], P[1:]):
            if ins(a_) or not ins(b_): continue
            best = None
            for edge, v, ax in (('W', x0, 0), ('E', x1, 0), ('S', y0, 1), ('N', y1, 1)):
                if (a_[ax] - v) * (b_[ax] - v) > 0 or a_[ax] == b_[ax]: continue
                t = (v - a_[ax]) / (b_[ax] - a_[ax]); q = (a_[0] + t * (b_[0] - a_[0]), a_[1] + t * (b_[1] - a_[1]))
                if x0 - 1 <= q[0] <= x1 + 1 and y0 - 1 <= q[1] <= y1 + 1 and (best is None or t > best[0]): best = (t, q, edge)
            if best: E.append(dict(x=best[1][0], y=best[1][1], edge=best[2], area_km2=L['a'], name=L['n']))
    E.sort(key=lambda e: -e['area_km2']); keep = []
    for e in E:
        if all(math.hypot(e['x'] - k['x'], e['y'] - k['y']) > dedupe_m for k in keep): keep.append(e)
    return keep


def site_ids(box, E):
    out = []
    for i, e in enumerate(E):
        lo, la = __import__('pyproj').Transformer.from_crs(26986, 4326, always_xy=True).transform(e['x'], e['y'])
        out.append(dict(e, site=f'IN{box}{i + 1:02d}', lon=round(lo, 6), lat=round(la, 6), x=round(e['x'], 1), y=round(e['y'], 1),
                        name=f"inflow IN{box}{i + 1:02d}: {e['name'] or 'stream'} ({e['area_km2']:.1f} km2, {e['edge']} edge of {box})"))
    return out


def cmd_gauges(a):
    src = os.path.join(ROOT, 'docs', 'proto', 'obs', f'gauges_{a.storm}.json')
    G = json.load(open(src)) if os.path.exists(src) else dict(gauges=[])
    G['gauges'] = [g for g in G['gauges'] if not str(g['site']).startswith('IN')]; n0 = len(G['gauges'])
    for b in STORMS[a.storm]:
        for p in site_ids(b, json.load(open(f'{INP}/{b}_entries.json'))['entries']): G['gauges'].append(dict(site=p['site'], name=p['name'], lon=p['lon'], lat=p['lat']))
    G['note'] = f'{src} + the P1 nesting entry points of {STORMS[a.storm]} (docs/proto/finegrid/PREREG.md Amendment 1); IN* have no observations'
    out = f'{INP}/gauges_{a.storm}_nest.json'; json.dump(G, open(out, 'w'), indent=0); print(out, n0, 'gauges +', len(G['gauges']) - n0, 'entries')


def cmd_inflows(a):
    import vt_inputs as V
    P = site_ids(a.box, json.load(open(f'{INP}/{a.box}_entries.json'))['entries'])
    pts = os.path.join(os.path.dirname(os.path.abspath(a.out)), f'{a.box}_points.json'); os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(P, open(pts, 'w')); n = V.make_inflows(os.path.join(a.coarse, 'xings.json'), os.path.join(a.coarse, 'meta.json'), pts, a.out)
    J = json.load(open(a.out))
    print(a.box, n, 'of', len(P), 'entries with a flow series;', [(p['name'], p['area_km2'], p['peak_m3s']) for p in J['points']])
    if n < len(P): raise SystemExit(f'{len(P) - n} entries have no flow series in {a.coarse}/xings.json (was the 20 m run made with LF_GAUGES=gauges_<storm>_nest.json?)')


def selftest():
    rb = (0.0, 0.0, 1000.0, 1000.0)
    LX = [dict(a=5.0, n='A', xy=[[-100, 500], [100, 500], [500, 400]]), dict(a=0.2, n='tiny', xy=[[500, 1100], [500, 900]]),
          dict(a=3.0, n='B', xy=[[-100, 600], [50, 600]]), dict(a=1.0, n='out', xy=[[500, 500], [1100, 500]])]
    E = entries(LX, rb)
    assert [e['name'] for e in E] == ['A'] and E[0]['edge'] == 'W' and abs(E[0]['y'] - 500) < 1e-6, E      # B within 250 m of A: deduped; tiny < 0.5 km2; 'out' leaves
    w, d = bankfull(10.0); assert abs(w - 2.70 * 10 ** 0.352) < 1e-9 and abs(d - 0.30 * 10 ** 0.213) < 1e-9
    assert run_box('L1') == (176600, 918400, 179000, 920800)
    print('selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('flowlines'); p.add_argument('--box', choices=sorted(BOXES), required=True)
    p = sp.add_parser('gauges'); p.add_argument('--storm', choices=sorted(STORMS), required=True)
    p = sp.add_parser('inflows'); p.add_argument('--box', choices=sorted(BOXES), required=True); p.add_argument('--coarse', required=True); p.add_argument('--out', required=True)
    sp.add_parser('selftest'); a = ap.parse_args()
    {'flowlines': cmd_flowlines, 'gauges': cmd_gauges, 'inflows': cmd_inflows, 'selftest': lambda a: selftest()}[a.cmd](a)
