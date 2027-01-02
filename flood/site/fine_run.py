"""The fine water of a whole storm, rectangle after rectangle (rects.py), for the map with water everywhere (rules/everywhere.md, only the heavy hours).
python -m flood.site.fine_run windows <list of the hours run, such as site_c_dec28> <storm> <folder of hours files> <plan.json>      which hours every rectangle needs
python -m flood.site.fine_run <list> <storm> <folder of hours files> <out folder> <part>/<parts> <plan.json>      parts as even as their cost allows
python -m flood.site.fine_run plan <list> <storm> <parts>      what every part would cost
Fine squares run while it rains hard and on until the town run's water has topped in the rectangle; the little that rises later is the fine water of the last hour, moved by the town run's own rise."""
import json, sys, time
from pathlib import Path
import numpy as np
from flood import core
from flood.site import everywhere as V, pack, rects

LONG = 36      # hours: a longer storm runs fine in all its hours, since no rule for stopping early held on the slow rivers (rules/everywhere.md, the Assabet on 28 December)
COST = 4 / 3600      # machine hours for a km2 and an hour of storm (Worcester, August 2021)


CORNER = {'010700061206': 'open_edge_alone'}      # basins with a town run of their own, kept in site/corner (the Merrimack comes from far outside), and the experiment that made it


def hours_file(hours, basin, storm):
    """The town run of a basin: from the folder of the list's run, or the corner's own."""
    F = [Path(hours) / f'hours_{basin}_{storm}.npz', *(core.HERE / 'site/corner' / d / f'hours_{basin}_{storm}.npz' for d in ('', 'ordinary') if basin in CORNER)]; f = next((f for f in F if f.exists()), None)
    if f is None: raise FileNotFoundError(f'no town run of {basin} in {storm}: {F}')
    return f


def heavy(rain, much=2.5, some=1.):
    """mm in every hour -> first and last hour of the hours file to run fine: from the hour before the first 1 mm to three hours after the last 2.5 mm; at least the six wettest hours. Hour h of the file is rain[h - 1]."""
    H = len(rain); k, w = np.flatnonzero(rain >= much), np.flatnonzero(rain >= some); c = np.convolve(rain, np.ones(6), 'valid'); a = int(c.argmax()); a, b = (min(a, w[0] - 1), max(a + 5, k[-1] + 3)) if len(k) else (a, a + 5); return int(max(a, 0)) + 1, int(min(b, H - 1)) + 1


def until(z, rect, h, near_cm=5, left=.02):
    """The last hour to run fine, from the town run itself: the first hour, not before the heavy ones end, from which on all but 2 % of the squares that ever hold 15 cm in the rectangle have come within 5 cm of their deepest water. A river tops hours after the rain; its water can't be had by a rise put on top (the Blackstone, rules/everywhere.md)."""
    x, y = z['box'][:2]; a, b = max(int(rect[1] - y) // 20, 0), max(int(rect[0] - x) // 20, 0); d = z['depth'][1:, a:int(rect[1] + rect[3] - y) // 20, b:int(rect[0] + rect[2] - x) // 20].astype('i4'); d = d.reshape(len(d), -1); d = d[:, d.max(0) >= 15]
    if not d.shape[1]: return h
    first = (d >= d.max(0) - near_cm).argmax(0) + 1; n = np.sort(first)[min(int(np.ceil((1 - left) * len(first))) - 1, len(first) - 1)]; return h[0], int(max(h[1], n))


def rising(before, now, share=.02, cm=1.):
    """True while 2 % or more of the fine squares over 15 cm have risen by 1 cm or more within the hour: the fine river tops a little after the town run's."""
    wet = now >= .15; return bool(((now - before)[wet] >= cm / 100).sum() >= share * max(wet.sum(), 1))


def after(o, V_end, ok):
    """Deepest water of the whole storm from that of the hours run fine: o from everywhere.run, V_end the depth at the end of its last hour."""
    h1 = o['hours'][1]; dep, low = o['dep'], np.nan_to_num(o['low']); rest = dep[h1:].max(0); now = dep[h1]; rise = o['up'](np.maximum(rest - now, 0)); G = np.nan_to_num(o['G'], nan=9e9); over = np.maximum(o['up'](rest + low) - G, 0)      # level of the town run later, less the fine ground
    grew = o['up']((rest > now + .01) & (rest > .02)); return np.where(ok & grew, np.maximum(o['top'], np.where((V_end > 0) & o['up'](now > .02), V_end + rise, over)), o['top'])


def rain_of(storm, rect, z=None):
    """Mean rain of the cells in and around a rectangle in every hour, mm."""
    from pyproj import Transformer
    z = z or np.load(core.HERE / f'data/storms/{storm}.npz'); x, y, w, h = rect[:4]; X, Y = np.meshgrid(np.linspace(x, x + w, 5), np.linspace(y, y + h, 5)); lon, lat = Transformer.from_crs(26919, 4326, always_xy=True).transform(X.ravel(), Y.ravel()); i, j = (np.abs(z[k][:, None] - v[None]).argmin(0) for k, v in (('lat', lat), ('lon', lon))); return z['rain'][:, i, j].mean(1) / 100


def windows(list_file, storm, hours, out):
    """The hours to run fine of every rectangle, from the rain and the town run -> {basin west south: [first, last]}"""
    bad = rects.off_grid(list_file)
    if bad: raise SystemExit(f'{len(bad)} rectangles off the 3 m grid, the map could not be joined: {bad[:5]}')
    W = {}; rain = {k: v for k, v in np.load(core.HERE / f'data/storms/{storm}.npz').items() if k in ('rain', 'lat', 'lon')}; cost = [0., 0., 0.]
    for b, R in rects.all_of(list_file).items():
        z = np.load(hours_file(hours, b, storm)); z = {k: z[k] for k in ('depth', 'box')}
        for r in R: h = heavy(rain_of(storm, r, rain)); u = (1, len(z['depth']) - 1) if len(z['depth']) - 1 > LONG else until(z, r, h); W[f'{b} {r[0]} {r[1]}'] = list(u); cost = [c + r[6] * n * COST for c, n in zip(cost, (h[1] - h[0] + 1, u[1] - u[0] + 1, len(z['depth']) - 1))]
    Path(out).write_text(json.dumps(W)); print(len(W), 'rectangles; machine hours: heavy hours only', round(cost[0]), ', as planned (all hours of a long storm, else until the town run has topped)', round(cost[1]), ', all hours', round(cost[2])); return W


def parts(list_file, storm, n, plan=None):
    """-> n lists of (basin, rectangle, (first hour, last hour)), even in cost; the rectangles of a basin stay together as far as that goes, since its ground is read once."""
    z = {k: v for k, v in np.load(core.HERE / f'data/storms/{storm}.npz').items() if k in ('rain', 'lat', 'lon')}; W = json.loads(Path(plan).read_text()) if plan else {}; J = [(b, r, tuple(W.get(f'{b} {r[0]} {r[1]}') or heavy(rain_of(storm, r, z)))) for b, R in rects.all_of(list_file).items() for r in R]; cost = np.array([r[6] * (h[1] - h[0] + 1) * COST + .03 for _, r, h in J]); at = np.minimum(((np.cumsum(cost) - cost / 2) / cost.sum() * n).astype(int), n - 1); return [[j for j, k in zip(J, at) if k == p] for p in range(n)], [float(cost[at == p].sum()) for p in range(n)]


def ready(list_file, storm, hours, part, plan=None):
    """Stops where a part lacks a town run."""
    k, n = (int(v) for v in part.split('/')); print([hours_file(hours, b, storm).name for b in sorted({b for b, _, _ in parts(list_file, storm, n, plan)[0][k]})])


def main(list_file, storm, hours, out, part, plan=None):
    k, n = (int(v) for v in part.split('/')); J = parts(list_file, storm, n, plan)[0][k]; conf = Path(json.loads((core.HERE / f'experiments/{list_file}.json').read_text())['experiment']).stem; Path(out).mkdir(parents=True, exist_ok=True); now = None; lost = []
    for b, r, hrs in J:
        t = time.time(); f = Path(out) / f'{b}_{storm}_{r[0]}_{r[1]}.npz'
        if f.exists(): continue
        try:
            if now != b: z = dict(np.load(hours_file(hours, b, storm)).items()); own = CORNER.get(b, conf); tray = V.before_water(b, storm, own); over = V.culverts(z, b); now = b
            save(f, b, storm, own, tray, z, over, r, hrs); print(f.name, hrs, round((time.time() - t) / 60, 1), 'min', flush=True)
        except Exception as e: import traceback; traceback.print_exc(); lost.append([b, r[:4], repr(e)[:200]])      # one rectangle must not take the others with it; the job fails in the end and says so
    if lost: (Path(out) / f'lost_{k}.json').write_text(json.dumps(lost)); raise SystemExit(f'{len(lost)} rectangles lost')


def later_water(o, h, h1, ok):
    """Depth on the fine squares at the end of an hour after the last one run fine, m: the water of that last hour moved by the town run's rise or fall, and the town run's level where it was dry."""
    end = o['last'][-1] / 100.; G = np.nan_to_num(o['G'], nan=9e9); return np.where(ok, np.maximum(np.where(end > 0, end + o['up'](o['dep'][h] - o['dep'][h1]), np.where(o['up'](o['dep'][h]) > .02, o['up'](o['dep'][h]) + o['up'](np.nan_to_num(o['low'])) - G, 0)), 0), 0)


def spans(last, h0, after=(), drawn=None, lines=(15, 30)):
    """First and last hour that ends with 15 cm, and with 30 cm, on every square (255: never). last: [hour from h0 on, y, x] cm; after: (hour, depth in m) of the hours that follow.
    drawn: the deepest water as the map draws it, cm. Where it shows 15 or 30 cm and no hour ends with that much (the top came inside an hour, or the step of 3 cm rounded it up), the square has its line in the one hour that ends deepest: a map by the hour would never show it otherwise."""
    S = {}
    if drawn is not None:
        most, peak = last.max(0).astype('f4'), (last.argmax(0) + h0).astype('u1')
        for h, d in after: t = d * 100 > most; most, peak = np.where(t, d * 100, most), np.where(t, h, peak).astype('u1')
    for c in lines:
        wet = last >= c; some = wet.any(0); since, until = (np.where(some, v + h0, 255).astype('u1') for v in (wet.argmax(0), len(wet) - 1 - wet[::-1].argmax(0)))
        for h, d in after: t = d >= c / 100; since = np.where(t & (since == 255), h, since).astype('u1'); until = np.where(t, h, until).astype('u1')
        if drawn is not None: t = (drawn >= c) & (since == 255); since, until = np.where(t, peak, since), np.where(t, peak, until)
        n = '' if c == 15 else str(c); S[f'since{n}'], S[f'until{n}'] = since, until
    return S


def save(f, b, storm, conf, tray, z, over, r, hrs, res=3, fast=5., raw=False):
    o = V.run(tray, z, res, *r[:4], tuple(hrs), over, say=lambda *a, **k: None, fast=fast, on=rising); ok = o['ok']; o['top'] = after(o, o['last'][-1] / 100., ok); h0, h1 = o['hours']; o['hours'] = (1, len(o['dep']) - 1); by = V.reader(o, tray, res); R, P, cm, cm20 = V.on_roads(o, tray, res, over, by); H = len(o['dep']); later = lambda h: later_water(o, h, h1, ok); S = spans(o['last'], h0, [(h, later(h)) for h in range(h1 + 1, H)], pack.CM[pack.code(o['top'] * 100, 3)])
    at, hourly = V.road_hours(by, [None if h < h0 else (lambda h=h: o['last'][h - h0] / 100.) if h <= h1 else (lambda h=h: later(h)) for h in range(H)], cm, over)
    lev = np.where(o['dep'][1:].max(0) > .02, (o['dep'][1:] + np.nan_to_num(o['low'])).max(0), -999.); top20 = np.where(np.isfinite(o['G']), np.maximum(o['up'](lev) - np.nan_to_num(o['G'], nan=9e9), 0), 0); tmp = f.with_suffix('.part.npz')
    np.savez_compressed(tmp, **(dict(cm_top=np.round(o['top'] * 1000).clip(0, 65535).astype('u2')) if raw else {}), top=pack.code(o['top'] * 100, 3), top20=pack.code(top20 * 100, 3), **S, hour_at=at, hour_cm=hourly, road=R.astype('i4'), xy=P, cm=cm, cm20=cm20, dry=~ok, outside=~np.isfinite(o['G']), about=json.dumps(dict(basin=b, storm=storm, res=res, x0=float(o['X0']), y0=float(o['Y0']), hours=[h0, h1], of=H - 1, seconds=round(o['seconds']), experiment=conf, fast=fast, ways=True, rule='until the fine water has topped'))); tmp.rename(f)


def compare(a, b):
    """Two files of save(), all hours and heavy hours, by the marks of rules/everywhere.md."""
    A, B = np.load(a), np.load(b); ok = ~A['dry']; C = pack.CM; x, y = (z['cm_top'][ok] / 10. if 'cm_top' in z.files else C[z['top']][ok] for z in (A, B)); out = {}      # in tenths of a centimetre where they were kept: the steps of the page are 3 and 6 cm
    for n, p, q in (('squares', x, y), ('road points', A['cm'], B['cm'])):
        for c in (15, 30): t, u = p >= c, q >= c; out[f'{n} {c} cm'] = dict(found=float((t & u).sum() / max(t.sum(), 1)), false=float((u & ~t).sum() / max(u.sum(), 1)), all_hours=int(t.sum()))
    shut = lambda v: set(A['road'][v >= 30].tolist()); p, q = shut(A['cm']), shut(B['cm']); d = (y - x)[(x >= 15) | (y >= 15)]; return out | dict(closed_all_hours=len(p), closed=len(q), same=len(p & q), middle_difference_cm=float(np.median(d)) if len(d) else 0., nine_in_ten_within_cm=float(np.percentile(np.abs(d), 90)) if len(d) else 0.)


def trial(list_file, storm, hours, out, basin, place=1):
    """The rectangle of a basin where most water of the town run tops after the heavy hours (place 2: the second in that order): run both ways and compared. -> <out>/try_<basin>_<storm>.json"""
    R = rects.all_of(list_file)[basin]; z = dict(np.load(f'{hours}/hours_{basin}_{storm}.npz').items()); bx, by = z['box'][:2]; top = z['depth'][1:].max(0).astype(float); worst = []
    for r in R:
        h = heavy(rain_of(storm, r)); S = np.s_[max(int(r[1] - by) // 20, 0):int(r[1] + r[3] - by) // 20, max(int(r[0] - bx) // 20, 0):int(r[0] + r[2] - bx) // 20]; worst.append(int(((top[S] >= 30) & (z['depth'][1:h[1] + 1].max(0)[S] < top[S] - 15)).sum()))
    place = int(place); r = R[int(np.argsort(worst)[-place])]; h = until(z, r, heavy(rain_of(storm, r))); conf = Path(json.loads((core.HERE / f'experiments/{list_file}.json').read_text())['experiment']).stem; tray = V.before_water(basin, storm, conf); over = V.culverts(z, basin); Path(out).mkdir(parents=True, exist_ok=True); F = []
    for n, w in (('heavy', h), ('all', (1, len(z['depth']) - 1))): f = Path(out) / f'{n}.npz'; save(f, basin, storm, conf, tray, z, over, r, w, raw=True); F.append(f); print(n, w, json.loads(str(np.load(f)['about']))['seconds'], 's', flush=True)
    J = dict(basin=basin, storm=storm, rectangle=[int(v) for v in r[:4]], km2=r[6], hours=json.loads(str(np.load(F[0])['about']))['hours'], planned=list(h), squares_that_top_later=sorted(worst)[-place], of=worst, seconds=[json.loads(str(np.load(f)['about']))['seconds'] for f in F]) | compare(F[1], F[0]); (Path(out) / f'try_{basin}_{storm}_{place}.json').write_text(json.dumps(J, indent=0)); print(json.dumps(J))


if __name__ == '__main__' and sys.argv[1] == 'windows': windows(*sys.argv[2:])
elif __name__ == '__main__' and sys.argv[1] == 'ready': ready(*sys.argv[2:])
elif __name__ == '__main__' and sys.argv[1] == 'try': trial(*sys.argv[2:])
elif __name__ == '__main__' and sys.argv[1] == 'plan': J, c = parts(sys.argv[2], sys.argv[3], int(sys.argv[4])); print(len(sum(J, [])), 'rectangles,', round(sum(c)), 'machine hours; the parts', [round(v, 1) for v in c]); q = [h[1] - h[0] + 1 for p in J for _, _, h in p]; print('fine hours, least, middle, most:', min(q), int(np.median(q)), max(q))
elif __name__ == '__main__': main(*sys.argv[1:])
