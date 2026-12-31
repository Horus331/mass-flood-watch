#!/usr/bin/env python3
"""Drain maps whose symbols are only a picture inside the PDF (Holliston, Rutland, Upton; 25 Dec 2026): read by colour from a sharp render (pipes_pdf_look.py),
placed by the corner coordinates stored in the PDF. Basins and manholes: spots where the symbol's own shape is filled with its legend colour. Pipes: the pipe
colour, with the symbols that sit on it, thinned to its centre line.
    python3 proto/pipes_pdf_raster.py      # writes data/drainage/<town>/pdf_*.geojson + provenance_pdf.json and adds to PIPE_PDF_CHECK.json"""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pipes_pdf_register as R
Image.MAX_IMAGE_PIXELS = None
C = {  # symbol: legend colour, width in px, round or square; pipe colour; colours that may cover a pipe (names, other symbols); reach of one pipe in m
 'holliston': dict(f='holliston_epa', p=21, basin=[((0, 112, 255), 6, 's')], btol=95, date='2018', by='Comprehensive Environmental Inc.'),
 'rutland': dict(f='rutland_epa', p=24, basin=[((163, 255, 115), 11, 's')], node=[((163, 255, 115), 11, 'r')], pipe=(76, 255, 0), date='September 2018', by='Weston & Sampson'),
 'upton': dict(f='upton_v1', p=2, basin=[((115, 223, 255), 10, 's'), ((255, 127, 127), 10, 's')], node=[((0, 92, 230), 8, 'r')], pipe=(0, 92, 230), tol=55, date='town stormwater map', by='BETA Group'),
}
def spots(m, w, kind):
    y, x = np.mgrid[:w, :w] - (w - 1) / 2; K = np.ones((w, w)) if kind == 's' else (np.hypot(x, y) <= w / 2).astype(float)
    s = nd.convolve(m.astype(np.float32), (K / K.sum()).astype(np.float32), mode='constant'); pk = (s > .86) & (s == nd.maximum_filter(s, size=int(w * .9) | 1)); lab, n = nd.label(pk, np.ones((3, 3)))
    return np.array(nd.center_of_mass(pk, lab, range(1, n + 1))).reshape(-1, 2)[:, ::-1], s
def trace(sk):
    """Centre-line pixels to polylines, cut at junctions, thinned to a point every ~6 px."""
    P = {(int(x), int(y)) for y, x in np.argwhere(sk)}; nb = lambda p: [(p[0] + a, p[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a or b) and (p[0] + a, p[1] + b) in P]
    N = {p: nb(p) for p in P}; ends = [p for p in P if len(N[p]) != 2]; used, out = set(), []
    for s in ends + list(P):
        for q in N[s]:
            if (s, q) in used: continue
            l = [s, q]; used |= {(s, q), (q, s)}
            while len(N[l[-1]]) == 2:
                w = [x for x in N[l[-1]] if x != l[-2] and (l[-1], x) not in used]
                if not w: break
                used |= {(l[-1], w[0]), (w[0], l[-1])}; l.append(w[0])
            if len(l) > 3: out.append(l[::6] + [l[-1]])
    return out
def main():
    out = {}
    for t, c in C.items():
        if sys.argv[1:] and t not in sys.argv[1:]: continue
        k = f"{c['f']}_p{c['p']}"; a = np.array(Image.open(os.path.join(R.D, f'fine_{k}.jpg')).convert('RGB')).astype(np.int16); q = R.LOOK[k]; z = a.shape[1] / q['rect'][2]
        A, lo, hi = R.roads_near(t); M, tr = R.by_corners(c['f'], c['p'], q['rect'][3]); tree = cKDTree(A); go = lambda P: (P / z * [1, -1]) @ M.T + tr
        near = lambda rgb, d=42: np.abs(a - np.array(rgb)).max(2) < d
        S, B = {}, []
        for name in ('basin', 'node'):
            L = [spots(near(rgb, c.get('btol', 42)), w, kd)[0] for rgb, w, kd in c.get(name, [])]; S[name] = np.vstack(L) if L else np.zeros((0, 2))
        if len(S['node']) and len(S['basin']): S['node'] = S['node'][cKDTree(S['basin']).query(S['node'])[0] > 6]
        keep = lambda P: P[tree.query(go(P))[0] < 400] if len(P) else P
        S = {n: keep(P) for n, P in S.items()}; e = tree.query(go(S['basin']))[0]; mpp = np.sqrt(abs(np.linalg.det(M))) / z
        r = {'method': 'read by colour from the picture, placed by corner coordinates stored in the PDF', 'metres_per_pixel': round(float(mpp), 2), 'catch_basins': len(S['basin']), 'basin_to_road_median_m': round(float(np.median(e)), 1), 'manholes': len(S['node'])}
        lines = []
        if 'pipe' in c:
            core = near(c['pipe'], c.get('tol', 60)); sym = np.zeros(core.shape, bool)
            for rgb, w, kd in c['basin'] + c.get('node', []): sym |= near(rgb, 50)
            sym = nd.binary_closing(sym, np.ones((3, 3))); touch = nd.binary_dilation(core, np.ones((5, 5)))            # a symbol sits on top of the pipe it belongs to
            lab, n = nd.label(sym); hit = np.unique(lab[touch & sym]); hit = hit[hit > 0]; m = nd.binary_closing(core | np.isin(lab, hit), np.ones((5, 5)))
            lab, n = nd.label(m, np.ones((3, 3))); size = np.bincount(lab.ravel()); pc = np.bincount(lab.ravel(), core.ravel()); ok = (size > 40) & (pc > 15); ok[0] = False
            sk = skeletonize(ok[lab]); lines = [go(np.array(l, float)) for l in trace(sk)]; lines = [l for l in lines if tree.query(l[len(l) // 2])[0] < 150 and np.hypot(*np.diff(l, axis=0).T).sum() > 6]
            r['pipes'] = len(lines); r['pipe_km'] = round(sum(float(np.hypot(*np.diff(l, axis=0).T).sum()) for l in lines) / 1000, 1)
            pix = np.argwhere(near(c['pipe'], 60))[:, ::-1][::7]; G = go(pix); ok = tree.query(G)[0] < 100; D = np.vstack([R.dens(go_, 3) for go_ in lines]); r['share_of_pipe_colour_drawn'] = round(float((cKDTree(D).query(G[ok])[0] < 12).mean()), 2)
        rnd = lambda P: [[round(float(x), 6), round(float(y), 6)] for x, y in np.c_[R.BACK.transform(P[:, 0], P[:, 1])]]
        dd = os.path.join(R.R, 'data/drainage', t); os.makedirs(dd, exist_ok=True); lay = []
        def save(fn, geoms, what):
            json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'src': 'town pdf map'}, 'geometry': g} for g in geoms]}, open(os.path.join(dd, fn), 'w')); lay.append({'file': fn, 'what': what, 'count_fetched': len(geoms)})
        save('pdf_catch_basin.geojson', [{'type': 'Point', 'coordinates': x} for x in rnd(go(S['basin']))], 'catch basins, position only')
        if lines: save('pdf_drain_pipe.geojson', [{'type': 'LineString', 'coordinates': rnd(l)} for l in lines], 'drain pipes, geometry only')
        json.dump({'town': t, 'downloaded_utc': '2026-12-25', 'access': 'public PDF map, plain download, no sign-in', 'source': q['url'], 'page': c['p'], 'map_date': c['date'], 'map_by': c['by'], 'how': 'read by colour from the map picture by proto/pipes_pdf_raster.py; no sizes, materials or inverts; for planning use only', 'check': r, 'layers': lay}, open(os.path.join(dd, 'provenance_pdf.json'), 'w'), indent=1)
        out[t] = r; print(t, json.dumps(r), flush=True)
        np.savez(f'/tmp/raster_{t}.npz', basin=S['basin'], node=S['node'], lines=np.array(lines, dtype=object))
    F = os.path.join(R.R, 'docs/proto/drains/PIPE_PDF_CHECK.json'); json.dump({**json.load(open(F)), **out}, open(F, 'w'), indent=1)
if __name__ == '__main__': main()
