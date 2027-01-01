"""Pictures of fine water over an area in the clean look: near-white ground, grey houses, thin dark streets, water in four clear blues, before (town run) and after (fine run). Beside the page, for showing only.
python -m flood.site.clean <file of everywhere.py small> <out.png> <title> [x y side of a close view, m]"""
import functools, json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from flood import core
from flood.site import base, pack

STEPS, BLUES = (2, 15, 30, 100), ((196, 222, 248), (116, 176, 238), (30, 104, 214), (10, 38, 110))      # cm and colors: 2 to 15, 15 to 30, 30 cm to 1 m, more
OUTSIDE, LAKE = (241, 241, 239), (202, 212, 216)
GROUND, HOUSE, STREET, MAIN, INK = (250, 250, 248), (226, 225, 221), (150, 152, 156), (52, 54, 60), (22, 26, 34)
@functools.cache
def _block(i, j): f = core.HERE / f'site/page/data/map/b_{i}_{j}.bin'; return np.unpackbits(pack.read(f)['pond'])[:2252 * 2252].reshape(2252, 2252) > 0 if f.exists() else np.zeros((2252, 2252), bool)


def ponds(x, y):
    """Which of these places (columns x, rows y, m) lie in a lake or pond, from the page's own land blocks: 4 m squares, the state's map and the flat water of the laser map (ponds.py)."""
    out = np.zeros((len(y), len(x)), bool); I, J = (x // 9000).astype(int), (y // 9000).astype(int)
    for i in np.unique(I):
        for j in np.unique(J): c, r = np.flatnonzero(I == i), np.flatnonzero(J == j); out[np.ix_(r, c)] = _block(int(i), int(j))[np.ix_(((y[r] - j * 9000) // 4 + 1).astype(int), ((x[c] - i * 9000) // 4 + 1).astype(int))]
    return out


FONT = lambda n, w='Medium': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', n)


def panel(z, top, x0, y0, side, px, names=True, S=2):
    """A square of `side` metres from the corner x0, y0, `px` wide, drawn twice as large and made small."""
    a = json.loads(str(z['about'])); r = a['res']; cm = np.asarray(pack.CM, float)[top]; n = px * S; i = np.clip(((y0 + side - (np.arange(n) + .5) * side / n - a['y0']) / r).astype(int), 0, top.shape[0] - 1); j = np.clip(((x0 + (np.arange(n) + .5) * side / n - a['x0']) / r).astype(int), 0, top.shape[1] - 1); dry, D = z['dry'][i[:, None], j[None]], cm[i[:, None], j[None]]
    A = np.empty((n, n, 3), 'u1'); A[:] = GROUND; A[dry] = HOUSE; A[z['outside'][i[:, None], j[None]]] = OUTSIDE
    for s, c in zip(STEPS, BLUES): A[(D >= s) & ~dry] = c
    A[ponds(x0 + (np.arange(n) + .5) * side / n, y0 + side - (np.arange(n) + .5) * side / n)] = LAKE; I = Image.fromarray(A); d = ImageDraw.Draw(I); own, L, R = base.roads(); k = n / side; drawn = []
    for cls in (0, 1, 2):
        for o, p in zip(own, L):
            if min(R['cls'][o], 2) != cls or p[:, 0].max() < x0 or p[:, 0].min() > x0 + side or p[:, 1].max() < y0 or p[:, 1].min() > y0 + side: continue
            q = [(float((x - x0) * k), float((y0 + side - y) * k)) for x, y in p]; d.line(q, fill=MAIN if cls else STREET, width=max(1, round((1.1, 2., 3.)[cls] * S * (1.5 if side < 2500 else 1)))); drawn.append((cls, o, q))
    I = I.resize((px, px), Image.LANCZOS); d = ImageDraw.Draw(I)
    if names:      # few names: one per street, longest and largest first, none on top of another
        best = {}; taken = []
        for cls, o, q in drawn:
            t = R['name'][o].split(' (')[0]; l = sum(np.hypot(b[0] - a_[0], b[1] - a_[1]) for a_, b in zip(q, q[1:]))
            if t and (cls or side < 2500) and l > best.get(t, (0,))[0]: best[t] = (l + 1e4 * cls, q)
        for t, (l, q) in sorted(best.items(), key=lambda v: -v[1][0])[:16]:
            m = q[len(q) // 2]; x, y = m[0] / S, m[1] / S; f = FONT(19, 'SemiBold'); b = d.textbbox((x, y), t, font=f, anchor='mm')
            if b[0] < 6 or b[2] > px - 6 or b[1] < 6 or b[3] > px - 6 or any(b[0] < u[2] + 30 and b[2] > u[0] - 30 and b[1] < u[3] + 30 and b[3] > u[1] - 30 for u in taken): continue
            taken.append(b); d.text((x, y), t, font=f, anchor='mm', fill=INK, stroke_width=4, stroke_fill=(255, 255, 255))
    d.rectangle((0, 0, px - 1, px - 1), outline=(190, 192, 196)); return I


def main(path, out, title, x=None, y=None, side=None, px=1200):
    z = np.load(path); a = json.loads(str(z['about'])); ny, nx = z['top'].shape; whole = (a['x0'], a['y0'], min(nx, ny) * a['res']); views = [whole] + ([(float(x), float(y), float(side))] if x else []); gap, head = 40, 190; W, H = 2 * px + 3 * gap, head + len(views) * (px + gap + 40) + 90; I = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(I); d.text((gap, 34), title, font=FONT(46, 'Bold'), fill=INK)
    for k, t in enumerate(('Before: 20 m squares, no buildings', f'After: {a["res"]} m squares, water runs around buildings')): d.text((gap + k * (px + gap), 118), t, font=FONT(34, 'SemiBold'), fill=INK)
    for v, w in enumerate(views):
        Y = head + v * (px + gap + 40)
        for k, t in enumerate((z['top20'], z['top'])):
            p = panel(z, t, *w, px); I.paste(p, (gap + k * (px + gap), Y)); m = 1000 if w[2] > 2500 else 200; l = m / w[2] * px; X = gap + k * (px + gap) + 24; d.rectangle((X - 10, Y + px - 64, X + l + 12, Y + px - 12), fill=(255, 255, 255)); d.line((X, Y + px - 24, X + l, Y + px - 24), fill=INK, width=4); d.text((X, Y + px - 60), f'{m // 1000} km' if m >= 1000 else f'{m} m', font=FONT(24), fill=INK)
        if v == 0 and len(views) > 1:
            x1, y1, s1 = views[1]; f = px / w[2]
            for k in (0, 1): X = gap + k * (px + gap); d.rectangle((X + (x1 - w[0]) * f, Y + (w[1] + w[2] - y1 - s1) * f, X + (x1 + s1 - w[0]) * f, Y + (w[1] + w[2] - y1) * f), outline=(208, 32, 48), width=5)
    X, Y = gap, H - 88; d.text((X, Y + 8), 'Deepest water in the storm', font=FONT(30, 'SemiBold'), fill=INK); X += 450
    for c, t in zip(BLUES, ('2 to 15 cm', '15 to 30 cm', '30 cm to 1 m', 'over 1 m')): d.rectangle((X, Y + 4, X + 60, Y + 44), fill=c); d.text((X + 76, Y + 8), t, font=FONT(30), fill=INK); X += 330
    d.rectangle((X, Y + 4, X + 60, Y + 44), fill=LAKE); d.text((X + 76, Y + 8), 'lakes and ponds', font=FONT(30), fill=INK); X += 340
    if z['outside'].any(): d.rectangle((X, Y + 4, X + 60, Y + 44), fill=OUTSIDE, outline=(200, 200, 200)); d.text((X + 76, Y + 8), 'not computed', font=FONT(30), fill=INK)
    I.save(out); print(out, I.size)


if __name__ == '__main__': main(*sys.argv[1:])
