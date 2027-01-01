"""One river system for some storms, basin after basin from the top down, with rivers handed on. ARG file: {"experiment": "...yaml", "jobs": [[[basins wanted], [storms]], ...], "marks": csv, "join": [[basins computed as one, the last gives the name], ...], "given": [npz in the repository with the flow out of basins that another job has run, {basin_storm: m3/s}]}: those basins and all above them are not run again; "given_from": the first job that needs them, the ones before run on their own. The index picks the job.
-> send/marks_<index>.json: highest level near each surveyed mark (rules/marks2010.md), and send/chain_<index>.npz: water handed on by every basin; roads and points of each basin as in basin_run."""
import csv, json, sys, time, traceback
from pathlib import Path
import numpy as np
from pyproj import Transformer
from shapely.geometry import Point, shape
from flood import core, places, run
from flood.jobs.basin_run import keep_points
from flood.pieces import terrain as T


def handed_on(order, storms, files, folder):
    """Puts the flow of basins that another job has run where the basins below look for it. -> the basins that are left to run"""
    Q = {k: v for f in files for z in [np.load(f)] for k, v in z.items()}; have = [p for p in order if all(f'{p}_{s}' in Q for s in storms)]; folder.mkdir(parents=True, exist_ok=True)
    for p in have: [np.savez_compressed(folder / f'{p}_{s}.npz', m3s=Q[f'{p}_{s}']) for s in storms]
    done = set(places.order(have)); print('given:', have, flush=True); return [p for p in order if p not in done]


def main(arg, index, out, more=lambda p, s, tray, out: None):
    """more: a job of its own that also wants to see every basin (hours_run.py)"""
    J = json.loads((core.HERE / arg).read_text()); places.join(J.get('join', [])); want, storms = J['jobs'][index]; conf = core.settings(core.HERE / J['experiment']); O = Path(out, 'send'); O.mkdir(parents=True, exist_ok=True); t = time.time(); rows = []; sent = {}; points = keep_points(O)
    M = list(csv.DictReader(open(places.ROOT / J['marks']))) if J.get('marks') else []; to = Transformer.from_crs(4326, T.CRS, always_xy=True)
    def look(p, s, tray):
        points(p, s, tray); more(p, s, tray, O)
        g = shape(places.place(p)[0]); x0, y0 = tray['box'][:2]; G = tray['grid']; D = G['dx']; low = G['s'][..., 0]; q = tray['outflow']['m3s']; sent[f'{p}_{s}'] = q; print(p, s, 'most water handed on', round(float(q.max()), 1), 'm3/s at hour', int(q.argmax()), 'comes in from', len(tray['inflow']), round(time.time() - t), 's', flush=True)
        for m in M:
            if not g.buffer(.001).contains(Point(float(m['lon']), float(m['lat']))): continue
            x, y = to.transform(float(m['lon']), float(m['lat'])); r, c = np.indices(low.shape); near = (np.hypot((c + .5) * D + x0 - x, (r + .5) * D + y0 - y) <= 60) & (low < 9000)
            if not near.any(): continue
            lev = tray['level_m'][near]; lo = low[near]; wet = lev - lo >= .1; rows.append(dict(mark=m['hwm_id'], river=m['river'], place=p, storm=s, mark_m=float(m['elev_navd88_m']), level_m=float(lev[wet].max()) if wet.any() else None, lowest_m=float(lo.min())))
        (O / f'marks_{index}.json').write_text(json.dumps(rows)); np.savez_compressed(O / f'chain_{index}.npz', **sent)
    lost = []; order = sorted(want) if J.get('alone') else places.order(want)      # alone: without the basins above (its experiment has inflow: none)
    if index >= J.get('given_from', 0) and J.get('given'): order = handed_on(order, storms, [core.HERE / f for f in J['given']], Path('work/outflow'))
    for p in order:        # a basin that fails (one lies outside the lidar) must not take the others with it; it is written down
        try: run.run_place(conf, p, storms, out=O, look=look, sent='work/outflow')
        except Exception as e: traceback.print_exc(); lost.append([p, repr(e)[:200]]); print('LOST', p, flush=True); (O / f'lost_{index}.json').write_text(json.dumps(lost))
    if len(lost) == len(order): raise SystemExit('every basin failed')
    if J.get('apart'):      # several jobs hold the same basin, for other storms
        for f in [*O.glob('0*.npz'), *O.glob('points_*.npz')]: f.rename(f.with_name(f'{f.stem}_job{index}.npz'))
