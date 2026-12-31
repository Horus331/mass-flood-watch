#!/usr/bin/env python3
"""Uxbridge Stormwater System Network Map Atlas (BETA Group, draft, June 2018; 102 squares at 1 in = 260 ft): the town's own map book on its website.
    python3 proto/pipes_uxbridge.py read OUT.json     # needs the PDF from the town site; runs in pipes_public.yml (mode uxbridge)
    python3 proto/pipes_uxbridge.py                   # places the result and writes data/drainage/uxbridge/
Reading: pipes, basins and manholes are drawn on the photo, so they are found by legend colour in a render of 3 px per point; pipe labels such as 18-RCP
(inches and material) and structure numbers are text in the PDF. Placing: structures printed on two neighbouring squares give the grid step
(822.6 x 549.4 pt, repeat error under 0.5 pt); one shift, scale and turn for the whole town is then fitted to the model's roads."""
import json, os, re, sys
import numpy as np
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
URL = 'https://uxbridge-ma.gov/DocumentCenter/View/950/NPDES-MS4-Stormwater-Atlas'; Z = 3; FRAME = (37, 16, 1064, 777)
def trace(sk):
    P = {(int(x), int(y)) for y, x in np.argwhere(sk)}; N = {p: [(p[0] + a, p[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a or b) and (p[0] + a, p[1] + b) in P] for p in P}; used, out = set(), []
    for s in [p for p in P if len(N[p]) != 2] + list(P):
        for q in N[s]:
            if (s, q) in used: continue
            l = [s, q]; used |= {(s, q), (q, s)}
            while len(N[l[-1]]) == 2:
                w = [x for x in N[l[-1]] if x != l[-2] and (l[-1], x) not in used]
                if not w: break
                used |= {(l[-1], w[0]), (w[0], l[-1])}; l.append(w[0])
            if len(l) > 3: out.append(l[::5] + [l[-1]])
    return out
def spots(m, w, kind, share=.86):
    y, x = np.mgrid[:w, :w] - (w - 1) / 2; K = np.ones((w, w)) if kind == 's' else (np.hypot(x, y) <= w / 2).astype(float)
    s = nd.convolve(m.astype(np.float32), (K / K.sum()).astype(np.float32), mode='constant'); lab, n = nd.label((s > share) & (s == nd.maximum_filter(s, size=int(w * .9) | 1)), np.ones((3, 3)))
    return np.array(nd.center_of_mass(s > 0, lab, range(1, n + 1))).reshape(-1, 2)[:, ::-1]
def page(a):
    from skimage.morphology import skeletonize
    a = a.astype(np.int16); near = lambda c, d=55: np.abs(a - np.array(c)).max(2) < d
    blue = near((0, 92, 230)); red, curb, rnd = near((255, 97, 97), 45), near((255, 255, 115), 40), near((0, 197, 255), 45); black = a.max(2) < 60
    S = {'basin': spots(blue, 13, 's'), 'curb': spots(curb, 12, 's', .9), 'round': spots(rnd, 12, 'r', .9), 'manhole': spots(red, 11, 'r')}
    core = nd.binary_opening(blue, np.ones((2, 2))); t = nd.binary_dilation(core, np.ones((5, 5))); m = core.copy()
    for x, lim in ((black, 260), (red | curb | rnd, 420)):                                  # flow arrows and symbols that lie on a pipe
        lab, n = nd.label(x); size = np.bincount(lab.ravel(), minlength=n + 1); hit = np.bincount(lab[t], minlength=n + 1); ok = (hit > 6) & (size < lim) & (size > 15); ok[0] = False; m |= ok[lab]
    m = nd.binary_closing(m, np.ones((5, 5))); lab, n = nd.label(m, np.ones((3, 3))); size, pc = np.bincount(lab.ravel(), minlength=n + 1), np.bincount(lab.ravel(), core.ravel(), minlength=n + 1); ok = (pc > 60) & (pc > .35 * size); ok[0] = False
    return {k: np.round(v / Z, 2).tolist() for k, v in S.items()}, [np.round((np.array(l) + .5) / Z, 2).tolist() for l in trace(skeletonize(ok[lab]))]
def read(out):
    import pymupdf, urllib.request
    from concurrent.futures import ProcessPoolExecutor
    b = urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'research-download'}), timeout=300).read(); open('/tmp/ux.pdf', 'wb').write(b)
    with ProcessPoolExecutor(4) as ex: R = [r for r in ex.map(one, range(1, len(pymupdf.open('/tmp/ux.pdf')))) if r]
    json.dump({'url': URL, 'pages': R}, open(out, 'w')); print(len(R), sum(len(r['lines']) for r in R), sum(len(r['spots']['basin']) for r in R))
def one(i):
    import pymupdf
    p = pymupdf.open('/tmp/ux.pdf')[i]; pix = p.get_pixmap(matrix=pymupdf.Matrix(Z, Z)); a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3].copy()
    x0, y0, x1, y1 = [v * Z for v in FRAME]; a[:y0] = a[y1:] = 255; a[:, :x0] = a[:, x1:] = 255; S, L = page(a); T, grid = [], None
    for bl in p.get_text('dict')['blocks']:
        for l in bl.get('lines', []):
            for s in l['spans']:
                t = s['text'].strip(); c = [round((s['bbox'][0] + s['bbox'][2]) / 2, 1), round((s['bbox'][1] + s['bbox'][3]) / 2, 1)]
                if c[0] > 1066 and s['size'] > 17 and t.isdigit(): grid = int(t)
                if c[0] < 1066 and re.match(r'^(\d+-[A-Z]+|(CB|MH|OF)-\d+)$', t): T.append([t, *c, [round(v, 2) for v in l['dir']]])
    return {'page': i + 1, 'grid': grid, 'spots': S, 'lines': L, 'text': T}
STEP = np.array([822.6, 549.4]); MID = np.array([550.6, 396.6]); K0 = 260 * 1200 / 3937 / 72       # grid step and frame centre in points; metres per point at 1 in = 260 ft
def cells(D):
    import gzip
    d = json.load(gzip.open(os.path.join(D, 'uxbridge_p1.json.gz'))); o = {}
    for t in d['text']:
        n = t[1].strip()
        if t[5] > 15 and n.isdigit(): o[int(n)] = (round((t[3] + len(n) * 4.6 - 843.6) / 58.55), round((t[4] - 6 - 48.5) / 39.1))
    return o
def cut(l, S, r=5.):
    """Cut a centre line where a structure sits on it."""
    if not len(S): return [l]
    d = np.hypot(*(l[:, None] - S[None]).transpose(2, 0, 1)); k = sorted({int(d[:, j].argmin()) for j in range(len(S)) if d[:, j].min() < r} - {0, len(l) - 1}); k = [0] + k + [len(l) - 1]
    return [l[i:j + 1] for i, j in zip(k[:-1], k[1:]) if j > i]
def place():
    import pipes_pdf_register as R
    from scipy.spatial import cKDTree
    from scipy.signal import fftconvolve
    J = json.load(open(os.path.join(R.D, 'uxbridge_atlas.json'))); C = cells(R.D); L, B, M, labels = [], [], [], [0, 0]; ln = lambda l: float(np.hypot(*np.diff(l, axis=0).T).sum())
    for p in J['pages']:
        c = np.array(C[p['grid']]) * STEP; own = lambda q: (np.abs(np.asarray(q) - MID) <= STEP / 2).all(-1); T = p['text']; S = np.array(sum(p['spots'].values(), []) or np.zeros((0, 2))).reshape(-1, 2)
        X = [np.array(l) for l in p['lines']]; X = [y for l in X for y in cut(l, S) if ln(y) > 4]; at = [None] * len(X); P = np.vstack(X) if X else np.zeros((0, 2)); own_l = np.concatenate([np.full(len(l), i) for i, l in enumerate(X)]) if X else []
        for t, x, y, dr in T:                                                                   # label -> the pipe beside it that runs the same way
            m = re.match(r'(\d+)-([A-Z]+)', t)
            if not m or t[:2] in ('CB', 'MH', 'OF'): continue
            labels[0] += bool(own([x, y])); d = np.hypot(*(P - [x, y]).T) if len(P) else np.array([])
            for i in np.argsort(d)[:60]:
                l = X[own_l[i]]; v = l[-1] - l[0]
                if d[i] > 16: break
                if at[own_l[i]] is None and abs(np.dot(v, dr)) / (np.hypot(*v) + 1e-9) > .9: at[own_l[i]] = (int(m[1]) or None, m[2]); labels[1] += bool(own([x, y])); break
        for l, a in zip(X, at):
            k = own(l); e = np.flatnonzero(np.diff(k.astype(int))) + 1
            for part, kk in zip(np.split(l, e), np.split(k, e)):
                if kk[0] and len(part) > 1: L.append((part + c, a))
        ids = [(t, np.array([x, y])) for t, x, y, _ in T if t.startswith('CB')]; used = set()
        for kind in ('basin', 'curb', 'round'):
            for q in p['spots'][kind]:
                n = sorted((np.hypot(*(v - q)), t) for t, v in ids if t not in used)
                if n and n[0][0] < 30: used.add(n[0][1])
                if own(q): B.append((np.array(q) + c, kind, n[0][1] if n and n[0][0] < 30 else None))
        M += [np.array(q) + c for q in p['spots']['manhole'] if own(q)]
    A, lo, hi = R.roads_near('uxbridge'); tree = cKDTree(A); P = np.vstack([l for l, _ in L]) * [1, -1] * K0; cell = 20.
    H = np.zeros(((hi - lo) / cell).astype(int) + 1); H[tuple(((A - lo) / cell).astype(int).T)] = 1; q0 = P.min(0); I = np.zeros(((P.max(0) - q0) / cell).astype(int) + 1); I[tuple(((P - q0) / cell).astype(int).T)] = 1
    X = fftconvolve(H - H.mean(), I[::-1, ::-1]); k = np.unravel_index(X.argmax(), X.shape); tr = lo + (np.array(k) - np.array(I.shape) + 1) * cell - q0; W = np.eye(2); test = np.random.default_rng(0).random(len(P)) < .3; mid = P.mean(0)
    for r in [80] * 5 + [40] * 6 + [25] * 10:
        e, j = tree.query((P - mid) @ W.T + mid + tr); u = (e < r) & ~test; F = np.linalg.lstsq(np.c_[P[u] - mid, np.ones(u.sum())], A[j[u]], rcond=None)[0]
        s_ = np.sqrt(abs(np.linalg.det(F[:2]))); th = np.arctan2(F[0, 1] - F[1, 0], F[0, 0] + F[1, 1]); W = s_ * np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]); tr = F[2] - mid
    go = lambda Q: (np.asarray(Q) * [1, -1] * K0 - mid) @ W.T + mid + tr
    e = tree.query((P - mid) @ W.T + mid + tr)[0][test]; BX = go([b[0] for b in B]); q = {'method': '102 squares joined by structures printed twice, then one shift, scale and turn fitted to roads', 'map_scale': 3120, 'scale_change': round(float(s_), 4), 'turn_deg': round(float(np.degrees(th)), 3),
        'pipe_to_road_median_m': round(float(np.median(e)), 1), 'pipes': len(L), 'pipe_km': round(sum(ln(l) for l, _ in L) * K0 / 1000, 1), 'pipes_with_size': sum(bool(a and a[0]) for _, a in L), 'size_labels': labels[0], 'size_labels_used': labels[1],
        'catch_basins': len(B), 'basins_with_number': sum(b[2] is not None for b in B), 'basin_to_road_median_m': round(float(np.median(tree.query(BX)[0])), 1), 'manholes': len(M)}
    f = os.path.join(R.R, 'data/drainage/massdot_roads'); near = lambda Q: Q[((Q > BX.min(0) - 100) & (Q < BX.max(0) + 100)).all(1)]
    for n in sorted(os.listdir(f)):
        if 'inlet' in n.lower() and n.endswith(('.geojson', '.geojson.gz')):
            import gzip
            G = json.load((gzip.open if n.endswith('gz') else open)(os.path.join(f, n))); V = np.array([g['geometry']['coordinates'][:2] for g in G['features'] if g['geometry']]); V = near(np.c_[R.TO.transform(V[:, 0], V[:, 1])]); d = cKDTree(BX).query(V)[0]; d = d[d < 15]
            q['massdot_inlets_matched'] = len(d); q['distance_to_massdot_inlet_median_m'] = round(float(np.median(d)), 1) if len(d) else None
    dd = os.path.join(R.R, 'data/drainage/uxbridge'); os.makedirs(dd, exist_ok=True); rnd = lambda Q: [[round(float(x), 6), round(float(y), 6)] for x, y in np.c_[R.BACK.transform(Q[:, 0], Q[:, 1])]]; lay = []
    def save(fn, F, what): json.dump({'type': 'FeatureCollection', 'features': F}, open(os.path.join(dd, fn), 'w')); lay.append({'file': fn, 'what': what, 'count_fetched': len(F)})
    save('pdf_drain_pipe.geojson', [{'type': 'Feature', 'properties': {'src': 'town map atlas', 'diam_in': a and a[0], 'material': a and a[1]}, 'geometry': {'type': 'LineString', 'coordinates': rnd(go(l))}} for l, a in L], 'drain pipes, with size (inches) and material where the map prints them')
    save('pdf_catch_basin.geojson', [{'type': 'Feature', 'properties': {'src': 'town map atlas', 'id': b[2], 'kind': b[1]}, 'geometry': {'type': 'Point', 'coordinates': c}} for b, c in zip(B, rnd(BX))], 'catch basins, with the town number')
    save('pdf_manhole.geojson', [{'type': 'Feature', 'properties': {'src': 'town map atlas'}, 'geometry': {'type': 'Point', 'coordinates': c}} for c in rnd(go(M))], 'drain manholes')
    json.dump({'town': 'uxbridge', 'downloaded_utc': '2026-12-25', 'access': 'public PDF on the town website, plain download, no sign-in', 'source': URL, 'page': '2-103', 'map_date': 'June 2018, draft', 'map_by': 'BETA Group', 'terms': 'the sheets say: intended for general planning and information purposes only', 'how': 'proto/pipes_uxbridge.py', 'check': q, 'layers': lay}, open(os.path.join(dd, 'provenance_pdf.json'), 'w'), indent=1)
    F = os.path.join(R.R, 'docs/proto/drains/PIPE_PDF_CHECK.json'); json.dump({**json.load(open(F)), 'uxbridge': q}, open(F, 'w'), indent=1); print(json.dumps(q, indent=0))
if __name__ == '__main__': read(sys.argv[2]) if sys.argv[1:2] == ['read'] else place()
