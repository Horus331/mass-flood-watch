"""The fine water of a whole storm, rectangle after rectangle (rects.py), for the map with water everywhere (rules/everywhere.md, only the heavy hours).
python -m flood.site.fine_run <list of the hours run, such as site_c_dec28> <storm> <folder of hours files> <out folder> <part>/<parts>      parts as even as their cost allows
python -m flood.site.fine_run plan <list> <storm> <parts>      what every part would cost
Only the hours in which it rains hard are run on fine squares; what the rivers do afterwards is the fine water of the last of them, moved by the town run's own rise."""
import json, sys, time
from pathlib import Path
import numpy as np
from flood import core
from flood.site import everywhere as V, pack, rects

COST = 4 / 3600      # machine hours for a km2 and an hour of storm (Worcester, August 2021)


def heavy(rain, much=2.5, some=1.):
    """mm in every hour -> first and last hour of the hours file to run fine: from the hour before the first 1 mm to three hours after the last 2.5 mm; at least the six wettest hours. Hour h of the file is rain[h - 1]."""
    H = len(rain); k, w = np.flatnonzero(rain >= much), np.flatnonzero(rain >= some); c = np.convolve(rain, np.ones(6), 'valid'); a = int(c.argmax()); a, b = (min(a, w[0] - 1), max(a + 5, k[-1] + 3)) if len(k) else (a, a + 5); return int(max(a, 0)) + 1, int(min(b, H - 1)) + 1


def after(o, V_end, ok):
    """Deepest water of the whole storm from that of the hours run fine: o from everywhere.run, V_end the depth at the end of its last hour."""
    h1 = o['hours'][1]; dep, low = o['dep'], np.nan_to_num(o['low']); rest = dep[h1:].max(0); now = dep[h1]; rise = o['up'](np.maximum(rest - now, 0)); G = np.nan_to_num(o['G'], nan=9e9); over = np.maximum(o['up'](rest + low) - G, 0)      # level of the town run later, less the fine ground
    grew = o['up']((rest > now + .01) & (rest > .02)); return np.where(ok & grew, np.maximum(o['top'], np.where((V_end > 0) & o['up'](now > .02), V_end + rise, over)), o['top'])


def rain_of(storm, rect, z=None):
    """Mean rain of the cells in and around a rectangle in every hour, mm."""
    from pyproj import Transformer
    z = z or np.load(core.HERE / f'data/storms/{storm}.npz'); x, y, w, h = rect[:4]; X, Y = np.meshgrid(np.linspace(x, x + w, 5), np.linspace(y, y + h, 5)); lon, lat = Transformer.from_crs(26919, 4326, always_xy=True).transform(X.ravel(), Y.ravel()); i, j = (np.abs(z[k][:, None] - v[None]).argmin(0) for k, v in (('lat', lat), ('lon', lon))); return z['rain'][:, i, j].mean(1) / 100


def parts(list_file, storm, n):
    """-> n lists of (basin, rectangle, (first hour, last hour)), even in cost; the rectangles of a basin stay together as far as that goes, since its ground is read once."""
    z = {k: v for k, v in np.load(core.HERE / f'data/storms/{storm}.npz').items() if k in ('rain', 'lat', 'lon')}; J = [(b, r, heavy(rain_of(storm, r, z))) for b, R in rects.all_of(list_file).items() for r in R]; cost = np.array([r[6] * (h[1] - h[0] + 1) * COST + .03 for _, r, h in J]); at = np.minimum(((np.cumsum(cost) - cost / 2) / cost.sum() * n).astype(int), n - 1); return [[j for j, k in zip(J, at) if k == p] for p in range(n)], [float(cost[at == p].sum()) for p in range(n)]


def main(list_file, storm, hours, out, part):
    k, n = (int(v) for v in part.split('/')); J = parts(list_file, storm, n)[0][k]; conf = Path(json.loads((core.HERE / f'experiments/{list_file}.json').read_text())['experiment']).stem; Path(out).mkdir(parents=True, exist_ok=True); now = None; lost = []
    for b, r, hrs in J:
        t = time.time(); f = Path(out) / f'{b}_{storm}_{r[0]}_{r[1]}.npz'
        if f.exists(): continue
        try:
            if now != b: z = dict(np.load(f'{hours}/hours_{b}_{storm}.npz').items()); tray = V.before_water(b, storm, conf); over = V.culverts(z, b); now = b
            save(f, b, storm, conf, tray, z, over, r, hrs); print(f.name, hrs, round((time.time() - t) / 60, 1), 'min', flush=True)
        except Exception as e: import traceback; traceback.print_exc(); lost.append([b, r[:4], repr(e)[:200]])      # one rectangle must not take the others with it; the job fails in the end and says so
    if lost: (Path(out) / f'lost_{k}.json').write_text(json.dumps(lost)); raise SystemExit(f'{len(lost)} rectangles lost')


def save(f, b, storm, conf, tray, z, over, r, hrs, res=3, fast=5.):
    o = V.run(tray, z, res, *r[:4], tuple(hrs), over, say=lambda *a, **k: None, fast=fast); ok = o['ok']; o['top'] = after(o, o['last'][-1] / 100., ok); h0, h1 = o['hours']; o['hours'] = (1, len(o['dep']) - 1); R, P, cm, cm20 = V.on_roads(o, tray, res, over); H = len(o['dep'])
    wet = o['last'] >= 15; some = wet.any(0); since, until = (np.where(some, v + h0, 255).astype('u1') for v in (wet.argmax(0), len(wet) - 1 - wet[::-1].argmax(0))); deep = o['up'](np.nan_to_num(o['low'])) - np.nan_to_num(o['G'], nan=9e9)
    for h in range(h1 + 1, H): t = ok & (np.where(o['last'][-1] > 0, o['last'][-1] / 100. + o['up'](o['dep'][h] - o['dep'][h1]), np.where(o['up'](o['dep'][h]) > .02, o['up'](o['dep'][h]) + deep, 0)) >= .15); since = np.where(t & (since == 255), h, since).astype('u1'); until = np.where(t, h, until).astype('u1')      # later hours by the town run
    lev = np.where(o['dep'][1:].max(0) > .02, (o['dep'][1:] + np.nan_to_num(o['low'])).max(0), -999.); top20 = np.where(np.isfinite(o['G']), np.maximum(o['up'](lev) - np.nan_to_num(o['G'], nan=9e9), 0), 0); tmp = f.with_suffix('.part.npz')
    np.savez_compressed(tmp, top=pack.code(o['top'] * 100, 3), top20=pack.code(top20 * 100, 3), since=since, until=until, road=R.astype('i4'), xy=P, cm=cm, cm20=cm20, dry=~ok, outside=~np.isfinite(o['G']), about=json.dumps(dict(basin=b, storm=storm, res=res, x0=float(o['X0']), y0=float(o['Y0']), hours=[h0, h1], of=H - 1, seconds=round(o['seconds']), experiment=conf, fast=fast))); tmp.rename(f)


if __name__ == '__main__' and sys.argv[1] == 'plan': J, c = parts(sys.argv[2], sys.argv[3], int(sys.argv[4])); print(len(sum(J, [])), 'rectangles,', round(sum(c)), 'machine hours; the parts', [round(v, 1) for v in c]); q = [h[1] - h[0] + 1 for p in J for _, _, h in p]; print('fine hours, least, middle, most:', min(q), int(np.median(q)), max(q))
elif __name__ == '__main__': main(*sys.argv[1:])
