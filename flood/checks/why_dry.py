"""Why a known flood place stays dry in the model: its hollow, its brook, the water that comes, its drains (rules/when.md, 1 January 2027). No water is run here.
python -m flood.checks.why_dry <MassDOT's list as csv> <out.json> [experiment, stored] [basins, comma]"""
import csv, json, re, sys, time
import numpy as np
from pathlib import Path
from flood import core, places
from flood.checks.how_often import TO, named
from flood.pieces import steps, terrain as T


def prepared(conf, place, storm):
    """The tray of an experiment up to the pipes, without a river above and without running the water."""
    core.load_pieces(); tray = dict(storm=storm, place=place)
    for slot, spec in conf['pieces'].items():
        if slot in ('start', 'inflow', 'water', 'roads', 'crossings', 'rank', 'fine'): continue
        name, opt = (spec, {}) if isinstance(spec, str) else (spec['use'], {k: v for k, v in spec.items() if k != 'use'}); p = core.PIECES[f'{slot}.{name}']; tray.update(p['f']({n: tray[n] for n in p['needs']}, **opt))
    return tray


def look(tray, conf, x, y, want, reach):
    N = places.road_names(); Z = tray['ground_m']; S = tray['street_m']; x0, y0 = tray['box'][:2]; R, P = tray['road_points']; d = np.hypot(P[:, 0] - x, P[:, 1] - y); on = np.flatnonzero(d <= reach); on = on[[any(re.search(rf'\b{re.escape(w)}\b', N[r]) for w in want) for r in R[on]]] if len(on) else on
    r, c = ((P[on, 1] - y0) // 2).astype(int), ((P[on, 0] - x0) // 2).astype(int); ok = (r >= 0) & (c >= 0) & (r < Z.shape[0]) & (c < Z.shape[1]); r, c = r[ok], c[ok]; ok = np.isfinite(Z[r, c]); r, c = r[ok], c[ok]
    if not len(r): return None
    F = tray['full']; hold = np.minimum(F[r, c] - S[r, c], 9); i = int(np.argmax(hold)); low, lan, flat, _, _ = steps._squares(tray['grid']); k = tray['grid']['k']; D = tray['grid']['dx']; q = (r // k, c // k); up = tray['land'][q]; out = dict(hold_cm=round(100 * float(hold[i])), road_points=len(r), street_over_ground_m=round(float((S[r, c] - Z[r, c]).max()), 2))
    a, b = r[i] // k, c[i] // k; Y, X = np.indices(low.shape); near = np.hypot(Y - a, X - b) * D <= 100; river = near & (tray['land'] >= 1e6) & lan; out['river_km2'] = round(float(tray['land'][river].max()) / 1e6, 1) if river.any() else 0
    if river.any(): bed = low[river][np.argmax(tray['land'][river])]; out['above_river_m'] = round(float(S[r, c].min() - bed), 2)
    # the hollow itself: every 2 m square that fills with it, its room at 15 cm on the road's lowest point, and what drains to it in the heaviest hour with no pipes
    from scipy.ndimage import label
    n = 400 // 2; s = np.s_[max(r[i] - n, 0):r[i] + n, max(c[i] - n, 0):c[i] + n]; z, f = Z[s], F[s]; lab, _ = label(f - np.where(np.isfinite(z), z, np.inf) > .02); m = lab[r[i] - s[0].start, c[i] - s[1].start]
    if m:
        g = lab == m; level = min(float(S[r, c][i]) + .15, float(F[r[i], c[i]])); out['room_m3'] = round(float(np.maximum(level - z[g], 0).sum()) * 4, 1); rr, cc = np.nonzero(g); sq = np.unique((rr + s[0].start) // k * low.shape[1] + (cc + s[1].start) // k); top = sq[np.argmax(tray['land'].ravel()[sq])]; out['land_ha'] = round(float(tray['land'].ravel()[sq].max()) / 1e4, 1); out['m3_heaviest_hour_no_pipes'] = round(float(tray['come'].ravel()[sq].max())); out['m3_heaviest_hour_with_pipes'] = round(float(tray['left'].ravel()[sq].max())); out['drains_in_it'] = int(np.isin(tray['sags'][:, 0] * low.shape[1] + tray['sags'][:, 1], sq).sum())
    return out


def main(path, out, experiment='stored', only='', storm='design10'):
    from shapely.geometry import Point, shape
    conf = core.settings(core.HERE / f'experiments/{experiment}.yaml'); G = {n: shape(places.place(n)[0]) for n in places.names() if len(n) == 12}; J = {}; Q = {}
    for q in csv.DictReader(open(path)):
        if q['town']: b = next((n for n in G if G[n].contains(Point(float(q['lon']), float(q['lat'])))), None); Q.setdefault(b, []).append(q)
    for b in sorted(Q, key=places.km2):
        if b is None or (only and b not in only.split(',')): continue
        t = time.time(); tray = prepared(conf, b, storm); low, on, flat, _, _ = steps._squares(tray['grid']); D = tray['grid']['dx']; full = lambda v: (lambda A: (A.__setitem__(flat, v), A.reshape(on.shape))[1])(np.zeros(on.size)); A = np.where(on, low, np.nan).astype('f4'); walk = lambda v: T._downhill(A, full(v))[1].reshape(on.shape)
        a = tray['joined_share']; p = tray['paved_mm']; h = int(p.mean(1).argmax()); over = np.where(p[h] > 0, p[h] * np.exp(-tray['pipe_mmh'] / np.maximum(p[h], 1e-6)), 0); soil = tray['soil_mm'][h] * (1 - a); tray |= dict(full=T.fill(tray['ground_m']), land=walk(np.full(len(flat), D * D)), come=walk((p[h] * a + soil) * D * D / 1e3), left=walk((over * a + soil) * D * D / 1e3))
        for q in Q[b]:
            x, y = TO.transform(float(q['lon']), float(q['lat'])); v = look(tray, conf, x, y, named(q['route']), 120 if q['location'] else 1000); J[f'{q["town"]} | {q["route"]} | {q["location"]}'] = dict(basin=b, often=q['times_a_year_by_massdot'], cause=next((c for c in ('debris', 'beavers', 'high_water_table', 'capacity') if q[c] == '1'), ''), **(v or {})); print(b, q['town'], q['route'], q['times_a_year_by_massdot'], v, flush=True)
        print(b, round(time.time() - t), 's, heaviest hour', round(float(p[h].mean()), 1), 'mm', flush=True); Path(out).write_text(json.dumps(J, indent=0))


if __name__ == '__main__': main(*sys.argv[1:])
