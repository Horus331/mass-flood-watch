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
if __name__ == '__main__' and sys.argv[1:2] == ['read']: read(sys.argv[2])
