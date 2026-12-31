#!/usr/bin/env python3
"""Turn the line work of public PDF drainage maps (proto/pipes_pdf_dump.py) into town layers in data/drainage/<town>/ (25 Dec 2026).

Placing: a sheet with its own road lines is fitted to the model's road network (docs/graph_segments.json); 70 % of the roads set the fit and the
other 30 % measure the error. A sheet whose roads are only a picture is placed by the corner coordinates stored in the PDF; that method is checked on
the sheets that have both. A town is kept only when the error on roads is under 10 m (median) or the corner method is within 10 m on the check sheets.
Symbols (catch basins) are font marks: their centre is found from pipe ends on sheets that show both, then used on the others.
No pipe sizes or inverts exist in these maps: geometry only. Colours were read from each map's legend.

    python3 proto/pipes_pdf_register.py        # writes data/drainage/<town>/*.geojson, provenance.json and docs/proto/drains/PIPE_PDF_CHECK.json"""
import gzip, json, os, re, sys
import numpy as np
from pyproj import Transformer
from scipy.signal import fftconvolve
from scipy.spatial import cKDTree
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, 'docs/proto/drains/pdf_maps')
TO, BACK = Transformer.from_crs(4326, 26986, always_xy=True), Transformer.from_crs(26986, 4326, always_xy=True)
lay = lambda *n: (lambda g: g['type'] == 's' and g['layer'] in n)
col = lambda c, w=None: (lambda g: g['type'] == 's' and g['color'] == c and (w is None or abs(g['width'] - w) < .06))
fillc = lambda c, n=None: (lambda g: g['type'] in ('f', 'fs') and g['fill'] == c and (n is None or g['layer'] == n))
EM = 'ESRIDefaultMarker'
C = {  # town: page, roads on the sheet, pipes, catch basin marks (font, character, colour) or shapes, date and maker of the map
 'bellingham': dict(p=1, roads=lay('Roads'), pipes=lay('Pipe'), cb=[(EM, '"', 16777215)], date='September 2018', by='Tighe & Bond'),
 'littleton': dict(p=1, roads=lay('EOTROADS_ARC', 'Roads'), pipes=lay('Drain Line'), cb=[(EM, '"', 16777215)], date='September 2018', by='Tighe & Bond'),
 'clinton': dict(p=42, roads=lay('Roads'), pipes=lay('Stormwater Pipe'), cb=[(EM, '"', 28927), (EM, '"', 15132160), (EM, '"', 16741343)], date='2018 plan', by='Comprehensive Environmental Inc.'),
 'douglas': dict(p=41, roads=col([.51, .51, .51], 2.25), pipes=col([0.0, 0.439, 1.0], 1.0), cb=[(EM, '"', 19880)], date='2019 plan', by='Comprehensive Environmental Inc.'),
 'lunenburg': dict(p=40, roads=lambda g: g['layer'] == 'Roads' and g['color'] == [.51, .51, .51], pipes=lay('Drainage Pipe'), cbs=lambda g: fillc([0.0, 0.439, 1.0], 'DrainageStructures')(g) or fillc([0.22, 0.659, 0.0], 'DrainageStructures')(g), date='2021 plan', by='Comprehensive Environmental Inc.'),
 'charlton': dict(p=43, roads=lambda g: g['layer'] == 'Roads' and g['color'] == [.51, .51, .51], pipes=lay('Drainage Pipe'), cbs=lambda g: fillc([0.0, 0.361, 0.902], 'Drainage_Structures')(g) or g['type'] == 'f' and g['layer'] == 'DOT Catch Basin', date='town IDDE plan', by='Comprehensive Environmental Inc.'),
 'hopedale': dict(p=44, pipes=lambda g: g['type'] == 's' and g['layer'] == 'Pipe (ENT)' and g['color'] == [0.333, 1.0, 0.0], cbs=lambda g: g['type'] == 'f' and g['layer'] == 'Catch Basin (ENT)', date='June 2023', by='Weston & Sampson'),
 'southborough': dict(p=8, pipes=col([0.761, 0.216, 0.196], 1.2), cb=[(EM, '"', 12910847), ('ESRIEnviroHazardAnalysis', 'g', 10906131)], date='2019 plan', by='Pare Corporation'),
 'acton': dict(p=32, pipes=lay('Drain Pipe'), cb=[(EM, '"', 14644223)], date='June 2022', by='Woodard & Curran'),
 'sutton': dict(p=103, roads=col([.51, .51, .51], 2.25), cbs=fillc([0.0, 0.361, 0.902]), date='town stormwater plan', by='Comprehensive Environmental Inc.'),
 'boxborough': dict(p=40, roads=col([.51, .51, .51], 3.25), cb=[(EM, '"', 23782)], date='2019 map, 2021 plan', by='Comprehensive Environmental Inc.'),
 'harvard': dict(p=1, roads=lay('Harvard_RoadInventory_2020_4m'), cb=[('ESRIEnviroHazardAnalysis', 'g', 11038720)], shift=(-8.7, -14.5), date='November 2023', by='Montachusett Regional Planning Commission'),
 'groton': dict(p=1, roads=lambda g: g['type'] == 's' and g['color'] in ([.8, .8, .8], [.412, .412, .412], [.612, .612, .612]) and g['width'] > .6, cb=[(EM, '!', 14803425)], date='2013', by='Applied Geographics'),
 'leicester': dict(f='leicester_phos', p=17, roads=lay('eotroads_151'), cb=[(EM, '!', 16711680)], date='June 2022', by='Tata & Howard'),
 # second round, 25 Dec: other plans of the towns and their 2018 permit notice on EPA's site
 'natick': dict(f='natick_swmp', p=37, pipes=lambda g: g['type'] == 's' and g['layer'] == 'd_pipe' and g['color'] == [0.773, 0.0, 1.0], cbs=lambda g: g['type'] == 'f' and g['fill'] == [0.298, 0.902, 0.0] and g['layer'] == 'd_node', date='2024 plan', by='Environmental Partners'),
 'franklin': dict(f='franklin_2026', p=101, pipes=lay('Stormwater Drain Pipe'), cbs=lambda g: g['type'] == 'f' and g['layer'] == 'Stormwater Catch Basin', date='June 2026', by='EDR'),
 'milford': dict(f='milford', p=57, pipes=lay('Drain Pipes and Culverts'), cbs=lambda g: g['type'] == 'f' and g['layer'] == 'Catch Basins', date='September 2021', by='Environmental Partners'),
 'hopkinton': dict(f='hopkinton_epa', p=27, pipes=col([0.298, 0.902, 0.0], 1.8), cbs=lambda g: g['type'] == 'f' and g['fill'] == [0.298, 0.902, 0.0], date='September 2018', by='Weston & Sampson'),
 'blackstone': dict(f='blackstone_2024', got='2026-12-26', p=374, roads=lay('CENSUS2010TIGERROADS_ARC_Cli1'), pipes=lay('Gravity Main Drain Pipe'), cb=[(EM, '"', 65280)], date='2022 map, September 2024 plan', by='Weston & Sampson'),      # third round, 26 Dec: 188 pipe pieces, the town was still joining its basins
 'ayer': dict(f='ayer_map', got='2026-12-26', p=1, pipes=lambda g: g['type'] == 's' and g['color'] in ([1.0, 0.667, 0.0], [0.773, 0.0, 1.0]) and g['dashes'] in ('[] 0', '') and abs(g['width'] - .96) < .06, cb=[('ESRIEnviroHazardAnalysis', 'g', 11038720), ('ESRIEnviroHazardAnalysis', 'g', 5039616)], date='November 2020', by='the town of Ayer'),
 'sudbury': dict(f='sudbury_swmp', got='2026-12-26', p=36, pipes=lambda g: lay('Stormwater Gravity Drains')(g) and g['color'] == [0.773, 0.0, 1.0], cb=[(EM, '"', 14644223)], date='June 2023', by='Woodard & Curran'),
 'boylston': dict(f='boylston_26', got='2026-12-26', p=364, roads=lambda g: g['layer'] in ('RoadInventoryMassDOT - Default', 'RoadInventoryMassDOT'), pipes=lay('Drain Line'), cbs=fillc([1.0, 1.0, 1.0], 'Catch Basin'), date='January 2026, town data of 2025', by='Tighe & Bond'),
 'westminster': dict(p=148, roads=col([0.408, 0.408, 0.408], 3.0), pipes=col([0.0, 0.302, 0.659], 1.43), cb=[(EM, '"', 23782)], date='2021 plan', by='Comprehensive Environmental Inc.'),
}
BOOKS = {  # map books: many sheets of one town, each with its own corner coordinates
 'southbridge': dict(f='southbridge_362', got='2026-12-26', part='five site sheets only, not the town', url='https://www.ci.southbridge.ma.us/DocumentCenter/View/362', ps=range(238, 247), pipes=lambda g: g['type'] == 's' and g['layer'] == 'Gravity Main', cbs=lambda g: False, date='2024 data of the town', by='Tighe & Bond'),
 'dudley': dict(f='dudley_476', got='2026-12-26', part='surveyed runs in the Brandon and Jericho study areas only, not the town', url='https://www.dudleyma.gov/DocumentCenter/View/476', ps=range(42, 44), pipes=lambda g: g['type'] == 's' and g['layer'] == 'DrainageSurvey' and g['color'] != [0.8, 0.8, 0.8], cbs=lambda g: False, date='October 2020', by='Tighe & Bond'),
 'oxford': dict(f='oxford_lpcp', ps=range(193, 205), pipes=lay('swGravityDrains'), cbs=lambda g: g['type'] == 'fs' and g['layer'] == 'swInlets', date='June 2023, changed June 2024', by='Nitsch Engineering, in the town Lake Phosphorus Control Plan'),
 'medway': dict(f=('medway_y6', 'medway_y7'), ps=range(7, 26), pipes=lambda g: g['type'] == 's' and g['layer'].startswith('Pipes by') and g['color'] != [1.0, 1.0, 1.0], cbs=lambda g: g['type'] == 'fs' and g['layer'].startswith('Catch Basins by') and g['fill'] == [0.29, 0.173, 0.412], date='2024 and February 2025', by='Woodard & Curran, in the town catchment investigation memos'),
}
GIS = ('littleton', 'southborough', 'clinton')  # the towns' own GIS layers are held since 25 Dec, so the PDF is only used to test this method
def dens(xy, step):
    o = []
    for a, b in zip(xy[:-1], xy[1:]):
        n = max(1, int(np.hypot(*(b - a)) // step)); o.append(a + (b - a) * np.arange(n)[:, None] / n)
    return np.vstack(o + [xy[-1:]])
G = json.load(open(os.path.join(R, 'docs/graph_segments.json'))); SEG, TOWN = [], []
for i, parts in enumerate(G['geo']):
    for p in parts:
        a = np.cumsum(np.array(p, float).reshape(-1, 2), 0) / 1e5; s = np.c_[TO.transform(a[:, 0], a[:, 1])]
        if np.abs(np.diff(s, axis=0)).max(initial=0) < 5000: SEG.append(s); TOWN.append((G['props']['town'][i] or '').lower())
def roads_near(town):
    X = np.vstack([dens(s, 8) for s, t in zip(SEG, TOWN) if t == town]); lo, hi = np.quantile(X, .005, 0) - 3000, np.quantile(X, .995, 0) + 3000
    A = np.vstack([dens(s, 8) for s in SEG if (s.max(0) > lo).all() and (s.min(0) < hi).all()]); return A[((A > lo) & (A < hi)).all(1)], lo, hi
def lines(d, sel, H=None): return [np.array(l, float).reshape(-1, 2) * [1, -1] for g in d['groups'] if sel(g) for l in g['lines'] if len(l) >= 4]
def by_roads(L, A, lo, hi):
    tree, P, cell, best = cKDTree(A), np.vstack([dens(l, 1.5) for l in L]), 60., (-1,)
    H = np.zeros(((hi - lo) / cell).astype(int) + 1); H[tuple(((A - lo) / cell).astype(int).T)] = 1
    for s in np.exp(np.arange(np.log(1.8), np.log(9), .012)):
        q = P * s; q0 = q.min(0); I = np.zeros(((q.max(0) - q0) / cell).astype(int) + 1); I[tuple(((q - q0) / cell).astype(int).T)] = 1
        X = fftconvolve(H - H.mean(), I[::-1, ::-1]); k = np.unravel_index(X.argmax(), X.shape); v = X[k] / np.sqrt(I.sum())
        if v > best[0]: best = (v, s, lo + (np.array(k) - np.array(I.shape) + 1) * cell - q0)
    M, t = np.eye(2) * best[1], best[2]; test = (np.random.default_rng(0).random(len(L)) < .3)[np.concatenate([np.full(len(dens(l, 1.5)), i) for i, l in enumerate(L)])]
    for r in [150] * 4 + [80] * 4 + [40] * 6 + [20] * 8:
        e, j = tree.query(P @ M.T + t); u = (e < r) & ~test; W = np.linalg.lstsq(np.c_[P[u], np.ones(u.sum())], A[j[u]], rcond=None)[0]; M, t = W[:2].T, W[2]
    e = tree.query(P @ M.T + t)[0][test]
    return M, t, {'method': 'fitted to road lines on the sheet', 'map_scale': round(float(np.sqrt(abs(np.linalg.det(M))) * 72 / .0254)), 'left_out_roads_median_error_m': round(float(np.median(e)), 1),
                  'left_out_roads_p90_error_m': round(float(np.quantile(e, .9)), 1)}
GEO = json.load(open(os.path.join(D, 'GEO.json')))
LOOK = json.load(open(os.path.join(D, 'LOOK.json')))
for _f in ('INDEX4.json', 'INDEX3.json', 'INDEX5.json', 'INDEX6.json', 'INDEX7.json', 'INDEX2.json'):
    if os.path.exists(os.path.join(D, _f)): GEO.update({k: v for k, v in json.load(open(os.path.join(D, _f))).items() if k not in GEO and 'maps' in v})
FRAME = [None]
def by_corners(f, page, H, own=''):
    vp = own or (LOOK.get(f'{f}_p{page}') or {}).get('vp') or next((m.get('vp') or '' for m in GEO.get(f, {}).get('maps', []) if m['page'] == page), ''); best = None
    for v in re.findall(r'BBox\s*\[([^\]]+)\](.*?)(?=/Type/Viewport|\|\||$)', vp, re.S):
        body = v[1]; r = re.search(r'/Measure (\d+) 0 R', body)
        if r: body = re.search(r'\b' + r[1] + r': (.*?)(?:\|\||$)', vp, re.S)[1]
        g, l = re.search(r'/GPTS\s*\[([^\]]+)\]', body), re.search(r'/LPTS\s*\[([^\]]+)\]', body)
        if not g or not l: continue
        g, l = np.array(g[1].split(), float).reshape(-1, 2), np.array(l[1].split(), float).reshape(-1, 2)
        if abs(g[:, 0] - 42.3).max() > 1 or abs(g[:, 1] + 71.7).max() > 1: continue
        x0, y0, x1, y1 = map(float, v[0].split()); X = np.c_[x0 + l[:, 0] * (x1 - x0), y0 + l[:, 1] * (y1 - y0) - H, np.ones(len(l))]
        W = np.linalg.lstsq(X, np.c_[TO.transform(g[:, 1], g[:, 0])], rcond=None)[0]; a = abs((x1 - x0) * (y1 - y0))
        if best is None or a > best[0]: best = (a, W[:2].T, W[2]); FRAME[0] = (x0, y0, x1, y1)
    return best and best[1:]
def main():
    S, chk, off = {}, {}, {}
    only = sys.argv[1:]
    for t, c in C.items():
        if only and t not in only and (t not in ('bellingham', 'clinton', 'southborough') or all(o in BOOKS for o in only)): continue      # these three set the centre of the font marks
        f = c.get('f', t); d = json.load(gzip.open(os.path.join(D, f"{f}_p{c['p']}.json.gz"))); H = d['page']['size_pt'][1]; A, lo, hi = roads_near(t); cor = by_corners(f, c['p'], H, d['page'].get('vp', '')); q = {}
        if 'roads' in c:
            L = lines(d, c['roads']); M, tr, q = by_roads(L, A, lo, hi)
            if cor: P = np.vstack(L); q['corner_method_differs_by_m'] = round(float(np.median(np.hypot(*((P @ M.T + tr) - (P @ cor[0].T + cor[1])).T))), 1)
        elif cor: M, tr = cor; q = {'method': 'corner coordinates stored in the PDF', 'map_scale': round(float(np.sqrt(abs(np.linalg.det(M))) * 72 / .0254))}
        else: print(t, 'cannot be placed'); continue
        S[t] = (c, d, M, tr, A, cor); chk[t] = q; print(t, q, flush=True)
    # centre of a font mark, as a share of its size: the shift that brings most marks onto pipe ends
    for t, (c, d, M, tr, A, cor) in S.items():
        if 'cb' not in c or 'pipes' not in c: continue
        E = np.vstack([l[[0, -1]] for l in lines(d, c['pipes'])]); tree = cKDTree(E)
        for m in c['cb']:
            K = np.array([[x[3], -x[4], x[5]] for x in d['text'] if x[0] == m[0] and x[1].strip() == m[1] and x[2] == m[2]])
            if len(K) < 150: continue
            z = np.median(K[:, 2]); g = np.arange(-.2, 1.21, .04); n = np.array([[ (tree.query(K[:, :2] + [a * z, b * z])[0] < .08 * z).sum() for b in g] for a in g])
            i, j = np.unravel_index(n.argmax(), n.shape); off.setdefault((m[0], m[1]), []).append((round(float(g[i]), 2), round(float(g[j]), 2), round(float(n.max() / len(K)), 2), t)); print('  mark', t, m, off[(m[0], m[1])][-1], flush=True)
    out = {}
    for t, (c, d, M, tr, A, cor) in S.items():
        dd = os.path.join(R, 'data/drainage', t); os.makedirs(dd, exist_ok=True); q = chk[t]; layers = []; tree = cKDTree(A); H = d['page']['size_pt']
        def save(name, geoms, what):
            if t in GIS: return
            fc = {'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'src': 'town pdf map'}, 'geometry': g} for g in geoms]}
            json.dump(fc, open(os.path.join(dd, name), 'w')); layers.append({'file': name, 'what': what, 'count_fetched': len(geoms)})
        rnd = lambda P: [[round(float(a), 6), round(float(b), 6)] for a, b in np.c_[BACK.transform(P[:, 0], P[:, 1])]]
        X0, X1 = np.array([s for s, tt in zip(SEG, TOWN) if tt == t], object), None
        inmap = lambda P: tree.query(P)[0] < 400
        if 'pipes' in c:
            L = [l @ M.T + tr for l in lines(d, c['pipes'])]; L = [l for l in L if inmap(l[:1])[0]]
            q['pipe_km'] = round(sum(np.hypot(*np.diff(l, axis=0).T).sum() for l in L) / 1000, 1); q['pipes'] = len(L); e = tree.query(np.vstack([dens(l, 5) for l in L]))[0]
            q['pipe_to_road_median_m'] = round(float(np.median(e)), 1); save('pdf_drain_pipe.geojson', [{'type': 'LineString', 'coordinates': rnd(l)} for l in L], 'drain pipes, geometry only')
        if 'cb' in c:
            K = []
            for m in c['cb']:
                o = off.get((m[0], m[1])) or [(.35, .35, 0, 'default')]; ax, ay = np.average([x[:2] for x in o], axis=0, weights=[x[2] + 1e-6 for x in o])
                K += [[x[3] + ax * x[5], -x[4] + ay * x[5]] for x in d['text'] if x[0] == m[0] and x[1].strip() == m[1] and x[2] == m[2]]
            K = np.array(K) @ M.T + tr
        elif 'cbs' in c: K = np.array([np.array(l, float).reshape(-1, 2).min(0) / 2 + np.array(l, float).reshape(-1, 2).max(0) / 2 for g in d['groups'] if c['cbs'](g) for l in g['lines'] if len(l) >= 4]) * [1, -1] @ M.T + tr
        if 'shift' in c: K = K + c['shift']; q['marks_moved_m'] = c['shift']      # this mark's centre differs: the constant offset to MassDOT's own inlets is taken out (pipes_check_massdot.py)
        K = K[inmap(K)]; _, u = np.unique(np.round(K / 1.5), axis=0, return_index=True); K = K[np.sort(u)]
        q['catch_basins'] = len(K); q['basin_to_road_median_m'] = round(float(np.median(tree.query(K)[0])), 1); save('pdf_catch_basin.geojson', [{'type': 'Point', 'coordinates': p} for p in rnd(K)], 'catch basins, position only')
        if t not in GIS: json.dump({'town': t, 'downloaded_utc': c.get('got', '2026-12-25'), 'access': 'public PDF map on the town website, plain download, no sign-in', 'source': d['url'], 'page': c['p'], 'map_date': c['date'], 'map_by': c['by'],
                   'how': 'vector lines read from the PDF and placed by proto/pipes_pdf_register.py; no sizes, materials or inverts; for planning use only', 'check': q, 'layers': layers}, open(os.path.join(dd, 'provenance_pdf.json'), 'w'), indent=1)
        out[t] = q; print(t, json.dumps(q), flush=True)
    for t, c in BOOKS.items():
        if only and t not in only: continue
        A, lo, hi = roads_near(t); tree = cKDTree(A); L, K, n = [], [], 0; dd = os.path.join(R, 'data/drainage', t); os.makedirs(dd, exist_ok=True)
        for f, p in [(f, p) for f in ([c['f']] if isinstance(c['f'], str) else c['f']) for p in c['ps']]:
            F = os.path.join(D, f"{f}_p{p}.json.gz")
            if not os.path.exists(F): continue
            d = json.load(gzip.open(F)); cor = by_corners(f, p, d['page']['size_pt'][1], d['page'].get('vp', ''))
            if not cor: print(t, p, 'no corners'); continue
            M, tr = cor; n += 1; x0, y0, x1, y1 = FRAME[0]; y0, y1 = sorted((y0, y1)); inside = lambda q: x0 < q[0] < x1 and y0 - d['page']['size_pt'][1] < q[1] < y1 - d['page']['size_pt'][1]      # map frame only, not the legend
            L += [l @ M.T + tr for l in lines(d, c['pipes']) if inside(l.mean(0))]; k = [(np.array(l, float).reshape(-1, 2).min(0) / 2 + np.array(l, float).reshape(-1, 2).max(0) / 2) * [1, -1] for g in d['groups'] if c['cbs'](g) for l in g['lines'] if len(l) >= 4]; K += [q @ M.T + tr for q in k if inside(q)]
        L = [l for l in L if tree.query(l[:1])[0][0] < 400]; seen, U = set(), []                                 # sheets overlap: the same pipe is kept once
        for l in sorted(L, key=lambda l: -np.hypot(*np.diff(l, axis=0).T).sum()):
            k = tuple(sorted(map(tuple, np.round(l[[0, -1]] / 3).astype(int).tolist())))
            if k not in seen: seen.add(k); U.append(l)
        K = np.array(K).reshape(-1, 2)
        if len(K): K = K[tree.query(K)[0] < 400]; _, u = np.unique(np.round(K / 2), axis=0, return_index=True); K = K[np.sort(u)]
        rnd = lambda P: [[round(float(a), 6), round(float(b), 6)] for a, b in np.c_[BACK.transform(P[:, 0], P[:, 1])]]
        q = {'method': f'{n} sheets, each placed by the corner coordinates stored in the PDF', 'pipes': len(U), 'pipe_km': round(sum(float(np.hypot(*np.diff(l, axis=0).T).sum()) for l in U) / 1000, 1), 'pipe_to_road_median_m': round(float(np.median(tree.query(np.vstack([dens(l, 5) for l in U]))[0])), 1), 'catch_basins': len(K), 'basin_to_road_median_m': round(float(np.median(tree.query(K)[0])), 1) if len(K) else None}
        if c.get('part'): q['covers'] = c['part']
        for name, geoms in (('pdf_drain_pipe.geojson', [{'type': 'LineString', 'coordinates': rnd(l)} for l in U]), ('pdf_catch_basin.geojson', [{'type': 'Point', 'coordinates': x} for x in (rnd(K) if len(K) else [])])): geoms and json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'src': 'town pdf map'}, 'geometry': g} for g in geoms]}, open(os.path.join(dd, name), 'w'))
        json.dump({'town': t, 'downloaded_utc': c.get('got', '2026-12-25'), 'access': 'public PDF on the town website, plain download, no sign-in', 'source': c.get('url') or [GEO[f]['url'] for f in ([c['f']] if isinstance(c['f'], str) else c['f'])], 'page': f"{c['ps'][0]}-{c['ps'][-1]}", 'map_date': c['date'], 'map_by': c['by'], 'how': 'vector lines read from the PDF and placed by proto/pipes_pdf_register.py; no sizes, materials or inverts; for planning use only', 'check': q,
                   'layers': [{'file': 'pdf_drain_pipe.geojson', 'what': 'drain pipes, geometry only', 'count_fetched': len(U)}, {'file': 'pdf_catch_basin.geojson', 'what': 'catch basins, position only', 'count_fetched': len(K)}]}, open(os.path.join(dd, 'provenance_pdf.json'), 'w'), indent=1)
        out[t] = q; print(t, json.dumps(q), flush=True)
    F = os.path.join(R, 'docs/proto/drains/PIPE_PDF_CHECK.json'); json.dump({**(json.load(open(F)) if os.path.exists(F) else {}), **out}, open(F, 'w'), indent=1)
if __name__ == '__main__': main()
