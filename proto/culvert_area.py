"""Culvert drainage area vs its NWM reach (docs/proto/live/PREREG_CULVERT_AREA.md). Report only: the live feed is not changed.

    python proto/culvert_area.py run [--res 20] [--out docs/proto/live]
    python proto/culvert_area.py selftest

Ground: data/dem10 tiles (District 3 box + 10 km) averaged to --res; pysheds fill, D8, accumulation. Each culvert's area = the largest
accumulation within 30 m. Reach areas: the same grid along the NHDPlus v2 flowline (geometry from USGS NLDI). Writes culvert_area.json and
RESULT_CULVERT_AREA.md in --out.
"""
import argparse, json, math, os, sys, time
import numpy as np

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
REPO = 'mohabeldokla/mass-flood-watch-tiles'; T = 20000
BUF = 10000; SNAP_M = 30.0; NODATA = -9999.0
NLDI = ['https://api.water.usgs.gov/nldi/linked-data', 'https://labs.waterdata.usgs.gov/api/nldi/linked-data']


def log(*a): print(*a, flush=True)


def classify(A, edge, TOT, CAT):
    """PREREG step 4."""
    if A is None or edge or TOT is None or CAT is None: return 'unknown'
    UP = max(TOT - CAT, 0.0)
    lo = 0.5 * UP if UP >= 0.05 else 0.2 * TOT
    if A > 1.5 * TOT: return 'bigger_stream'
    if A >= lo: return 'on_reach'
    return 'side_stream'


def crossings():
    J = json.load(open(os.path.join(ROOT, 'docs', 'network', 'crossings_all.json'))); C = J['columns']
    return {r[C.index('id')]: dict(zip(C, r)) for r in J['rows'] if r[C.index('d3')] == 1}, J['d3_box_epsg26986']


def ground(box, res):
    from huggingface_hub import hf_hub_download
    x0, y0, x1, y1 = box
    idx = json.load(open(hf_hub_download(REPO, 'data/dem10/index.json', repo_type='dataset')))
    nx10, ny10 = int((x1 - x0) / 10), int((y1 - y0) / 10)
    Z10 = np.full((ny10, nx10), np.nan, np.float32)
    need = [(k, v) for k, v in idx.items() if v['valid'] > 0 and v['x'] < x1 and v['x'] + T > x0 and v['y'] < y1 and v['y'] + T > y0]
    log('tiles', len(need))
    for key, v in need:
        a = np.load(hf_hub_download(REPO, f'data/dem10/{key}.npy', repo_type='dataset')).astype(np.float32)
        c0 = int((v['x'] - x0) / 10); r0 = int((y1 - (v['y'] + T)) / 10)
        rs, cs = max(r0, 0), max(c0, 0); re_, ce = min(r0 + a.shape[0], ny10), min(c0 + a.shape[1], nx10)
        Z10[rs:re_, cs:ce] = a[rs - r0:re_ - r0, cs - c0:ce - c0]
    k = int(round(res / 10)); ny, nx = ny10 // k, nx10 // k
    with np.errstate(all='ignore'):
        import warnings; warnings.simplefilter('ignore')
        Z = np.nanmean(Z10[:ny * k, :nx * k].reshape(ny, k, nx, k), axis=(1, 3))
    del Z10
    return Z.astype(np.float64)


def flow(Z, box, res):
    """(acc cells, edge-touch accumulation) on Z (NaN = no ground)."""
    from pysheds.sview import Raster, ViewFinder
    from pysheds.grid import Grid
    from affine import Affine
    nd = ~np.isfinite(Z); Zn = np.where(nd, NODATA, Z)
    vf = ViewFinder(affine=Affine(res, 0, box[0], 0, -res, box[3]), shape=Z.shape, nodata=NODATA)
    dem = Raster(Zn, viewfinder=vf); g = Grid(viewfinder=vf)
    t = time.time(); dem = g.fill_pits(dem); dem = g.fill_depressions(dem); log('filled', round(time.time() - t))
    dem = g.resolve_flats(dem); log('flats', round(time.time() - t))
    fd = g.flowdir(dem, nodata_out=np.int64(0)); log('flowdir', round(time.time() - t))
    acc = np.asarray(g.accumulation(fd, nodata_out=0.0), float); log('acc', round(time.time() - t))
    E = nd.copy(); E[0, :] = E[-1, :] = E[:, 0] = E[:, -1] = True
    near = E.copy(); near[1:] |= E[:-1]; near[:-1] |= E[1:]; near[:, 1:] |= E[:, :-1]; near[:, :-1] |= E[:, 1:]
    W = Raster(near.astype(np.float64), viewfinder=vf)
    edge = np.asarray(g.accumulation(fd, weights=W, nodata_out=0.0), float); log('edge acc', round(time.time() - t))
    return acc, edge


def snap(acc, edge, box, res, x, y):
    c = (x - box[0]) / res - 0.5; r = (box[3] - y) / res - 0.5; n = int(math.ceil(SNAP_M / res)) + 1
    best = None
    for rr in range(int(round(r)) - n, int(round(r)) + n + 1):
        for cc in range(int(round(c)) - n, int(round(c)) + n + 1):
            if not (0 <= rr < acc.shape[0] and 0 <= cc < acc.shape[1]): continue
            if math.hypot((rr - r) * res, (cc - c) * res) > SNAP_M: continue
            if best is None or acc[rr, cc] > acc[best]: best = (rr, cc)
    if best is None: return None, None
    return float(acc[best]) * res * res / 1e6, bool(edge[best] > 0)


def _get(url, params, timeout=40, tries=2):
    import requests
    for k in range(tries):
        try:
            r = requests.get(url, params=params, timeout=timeout)
            if r.status_code == 200: return r.json()
            log('  http', r.status_code, url[:80])
        except Exception as e: log('  err', repr(e)[:100], url[:80])
        time.sleep(3 + 5 * k)
    return None


def reach_geoms(comids):
    """{comid: [(lon, lat), ...]} NHDPlus v2 flowline vertices from USGS NLDI (comid/{c}), the same service the culvert -> reach map used."""
    from concurrent.futures import ThreadPoolExecutor
    def one(c):
        for base in NLDI:
            J = _get(f'{base}/comid/{c}', {'f': 'json'}, timeout=30, tries=1)
            if not J: continue
            try:
                g = (J.get('features') or [J])[0]['geometry']
                L = g['coordinates'] if g['type'] == 'LineString' else [p for part in g['coordinates'] for p in part]
                return [tuple(p[:2]) for p in L]
            except Exception: continue
        return None
    with ThreadPoolExecutor(6) as ex: G = dict(zip(comids, ex.map(one, comids)))
    return {c: v for c, v in G.items() if v}


def reach_areas_dem(G, acc, edge, box, res, tr):
    """{comid: (TOT, CAT, edge)} from the same flow grid: TOT = largest snapped area along the flowline (its outlet), UP = snapped area
    5 % of the way down from its upper end (the end with the smaller area), CAT = TOT - UP."""
    out = {}
    for c, L in G.items():
        xy = [tr.transform(lo, la) for lo, la in L]
        v = [snap(acc, edge, box, res, x, y) for x, y in xy]
        if any(A is None for A, _ in v) or len(v) < 2: continue
        A = [A for A, _ in v]; E = [e for _, e in v]
        if A[0] > A[-1]: A, E = A[::-1], E[::-1]
        k = max(1, int(round(0.05 * (len(A) - 1))))
        tot = max(A); up = min(A[k], tot)
        out[c] = (tot, tot - up, any(E))
    return out


def cmd_run(a):
    from pyproj import Transformer
    X, d3box = crossings()
    M = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'live', 'crossing_comids.json')))['map']
    box = [d3box[0] - BUF, d3box[1] - BUF, d3box[2] + BUF, d3box[3] + BUF]
    tr = Transformer.from_crs(4326, 26986, always_xy=True)
    ids = sorted(set(M) | {i for i, r in X.items() if r.get('drn_km2') is not None})
    comids = sorted({M[i]['comid'] for i in ids if i in M})
    G = reach_geoms(comids); log('reaches', len(comids), 'with a flowline', len(G))
    Z = ground(box, a.res); log('ground', Z.shape, 'valid', round(float(np.isfinite(Z).mean()), 3))
    acc, edge = flow(Z, box, a.res); del Z
    RA = reach_areas_dem(G, acc, edge, box, a.res, tr)
    TOT = {c: v[0] for c, v in RA.items()}; CAT = {c: v[1] for c, v in RA.items()}; REDGE = {c: v[2] for c, v in RA.items()}
    log('reach areas', len(RA))
    rows = {}
    for i in ids:
        r = X.get(i)
        if r is None: continue
        x, y = tr.transform(r['lon'], r['lat']); A, e = snap(acc, edge, box, a.res, x, y)
        m = M.get(i) or {}; c = m.get('comid'); t, ca = TOT.get(c), CAT.get(c)
        rows[i] = dict(road=r.get('road'), stream=r.get('stream'), comid=c, snap_m=m.get('snap_m'), A_km2=None if A is None else round(A, 4),
                       edge=e, reach_edge=REDGE.get(c), TOT_km2=None if t is None else round(t, 4), CAT_km2=None if ca is None else round(ca, 4), ratio=None if (A is None or not t) else round(A / t, 4),
                       drn_km2=r.get('drn_km2'), cls=classify(A, e or bool(REDGE.get(c)), t, ca) if c else None)
    # check (a)
    ka = [(i, v['A_km2'], v['drn_km2']) for i, v in rows.items() if v['drn_km2'] and v['A_km2']]
    la = [abs(math.log(A / d)) for _, A, d in ka]
    chk_a = dict(n=len(ka), median_abs_ln=round(float(np.median(la)), 3) if la else None, worst_x=round(math.exp(max(la)), 2) if la else None,
                 rows=[dict(id=i, A_km2=A, streamstats_km2=d) for i, A, d in ka])
    chk_a['pass'] = bool(la) and chk_a['median_abs_ln'] <= math.log(1.5) and chk_a['worst_x'] <= 3.0
    nb = [v for v in rows.values() if v['cls'] and v['cls'] != 'unknown' and v['snap_m'] is not None and v['snap_m'] <= 10]
    chk_b = dict(n=len(nb), on_reach=sum(v['cls'] == 'on_reach' for v in nb))
    chk_b['share'] = round(chk_b['on_reach'] / max(chk_b['n'], 1), 3); chk_b['pass'] = chk_b['n'] >= 20 and chk_b['share'] >= 0.75
    live = json.load(open(os.path.join(ROOT, 'docs', 'site', 'data', 'live', 'nwm.json')))
    sus = {s['id']: s.get('suspect_why') for s in live.get('suspect', []) if isinstance(s, dict)}
    cap = {s['id'] for k in ('exceed', 'top') for s in live.get(k, []) if isinstance(s, dict)}
    cls = lambda i: (rows.get(i) or {}).get('cls')
    cmp_ = dict(suspects=len(sus), confirmed=sorted(i for i in sus if cls(i) == 'side_stream'),
                cleared=sorted(i for i in sus if cls(i) == 'on_reach'), bigger=sorted(i for i in sus if cls(i) == 'bigger_stream'),
                unknown=sorted(i for i in sus if cls(i) in (None, 'unknown')),
                new_side_stream=sorted(i for i, v in rows.items() if v['cls'] == 'side_stream' and i not in sus))
    counts = {}
    for v in rows.values(): counts[v['cls']] = counts.get(v['cls'], 0) + 1
    out = dict(made=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), made_by='proto/culvert_area.py run', prereg='docs/proto/live/PREREG_CULVERT_AREA.md',
               res_m=a.res, box=box, counts=counts, check_a=chk_a, check_b=chk_b, method_ok=chk_a['pass'] and chk_b['pass'],
               live_compare=cmp_, live_made=live.get('made'), rows=rows)
    os.makedirs(a.out, exist_ok=True); json.dump(out, open(os.path.join(a.out, 'culvert_area.json'), 'w'), indent=0)
    L = ['# Culvert drainage area vs its NWM reach: result', '', f"Made {out['made']} by `proto/culvert_area.py` (pre-registration "
         '`PREREG_CULVERT_AREA.md`). Report only: the live feed is unchanged.', '',
         f"Classes ({len(rows)} crossings): " + ', '.join(f'{k} {v}' for k, v in sorted(counts.items(), key=lambda t: str(t[0]))), '',
         '| Check | Value | Rule | Result |', '|---|---|---|---|',
         f"| (a) StreamStats crossings | n {chk_a['n']}, median abs ln {chk_a['median_abs_ln']}, worst {chk_a['worst_x']}x | ≤ 0.405, ≤ 3x | {'pass' if chk_a['pass'] else 'fail'} |",
         f"| (b) culverts ≤ 10 m from the flowline on their reach | {chk_b['on_reach']} of {chk_b['n']} ({chk_b['share']}) | ≥ 0.75 | {'pass' if chk_b['pass'] else 'fail'} |", '',
         f"**Method {'usable' if out['method_ok'] else 'not usable yet'}.**", '',
         f"Today's live suspects ({live.get('made')}): {cmp_['suspects']}. Area says side stream: {len(cmp_['confirmed'])}; on the reach (would be cleared): "
         f"{len(cmp_['cleared'])}; on a bigger stream: {len(cmp_['bigger'])}; unknown: {len(cmp_['unknown'])}. "
         f"Side-stream culverts not yet suspects: {len(cmp_['new_side_stream'])}.", '']
    open(os.path.join(a.out, 'RESULT_CULVERT_AREA.md'), 'w').write('\n'.join(L))
    log('\n'.join(L)); return 0


def cmd_selftest(a=None):
    assert classify(0.9, False, 1.0, 0.3) == 'on_reach'
    assert classify(0.1, False, 1.0, 0.3) == 'side_stream'
    assert classify(2.0, False, 1.0, 0.3) == 'bigger_stream'
    assert classify(0.25, False, 1.0, 1.0) == 'on_reach' and classify(0.1, False, 1.0, 1.0) == 'side_stream'
    assert classify(0.1, True, 1.0, 0.3) == 'unknown'
    acc = np.zeros((10, 10)); acc[5, 6] = 100; e = np.zeros((10, 10))
    A, ed = snap(acc, e, [0, 0, 200, 200], 20, 110, 90)
    assert abs(A - 100 * 400 / 1e6) < 1e-9 and ed is False, (A, ed)
    print('culvert_area selftest ok'); return 0


if __name__ == '__main__':
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest='cmd', required=True)
    r = s.add_parser('run'); r.add_argument('--res', type=float, default=20); r.add_argument('--out', default=os.path.join(ROOT, 'docs', 'proto', 'live'))
    s.add_parser('selftest')
    a = p.parse_args(); sys.exit({'run': cmd_run, 'selftest': cmd_selftest}[a.cmd](a))
