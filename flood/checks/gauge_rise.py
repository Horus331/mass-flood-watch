"""Does the river rise as much as at the gauge? rules/rivers.md, "Does the river stand at the right height?".
python -m flood.checks.gauge_rise take <folder with hours files> <storm> <gauge file, such as ev20261228> <out.npz>     the level at every gauge, hour by hour (runs where the big files are: rebuild_peek.yml, basin word "gauges")
python -m flood.checks.gauge_rise judge <out.npz> <gauge file> [first hour of the storm, UTC]"""
import json, sys
from pathlib import Path
import numpy as np

D = Path(__file__).parents[1] / 'data'; ALSO = {'01173180': 'Barre Falls Dam, further up'}      # left out of HELD by mistake (rules/ground.md names it): marks written with it are judged with it, and the reading without it is printed beside
HELD = {'01172500': 'Barre Falls Dam', '01173000': 'Barre Falls Dam', '01123360': 'East Brimfield Dam', '01123600': 'Westville Dam', '01125000': 'Hodges Village and Buffumville dams', '01125100': 'Hodges Village and Buffumville dams', '01095503': 'Wachusett Reservoir', '01111200': 'West Hill Dam', '01165000': 'Tully Dam', '01110000': 'Lake Quinsigamond', '01098500': 'Lake Cochituate'}      # the last two were left out of the flow checks too (rules/rivers.md)


def take(folder, storm, gauges, out, near=100):
    from pyproj import Transformer
    q = np.load(D / f'usgs_{gauges}.npz'); to = Transformer.from_crs(4326, 26919, always_xy=True).transform; P = {k[3:]: to(*q[k]) for k in q.files if k[:3] == 'at_'}; best, net = {}, {}
    for f in {f.name: f for f in sorted(Path(folder).rglob(f'hours_*_{storm}.npz'))}.values():      # of two runs of a basin the later one (folders are named by run number)
        z = np.load(f); x0, y0 = z['box'][:2]; low = z['low']; here = {g: p for g, p in P.items() if -near < p[0] - x0 < low.shape[1] * 20 + near and -near < p[1] - y0 < low.shape[0] * 20 + near}
        if not here: continue
        flow = np.hypot(np.abs(z['east']).max(0), np.abs(z['north']).max(0)); Y, X = np.indices(low.shape); dep = z['depth']
        for g, (x, y) in here.items():
            ok = (np.hypot((X + .5) * 20 + x0 - x, (Y + .5) * 20 + y0 - y) <= near) & np.isfinite(low)
            if not ok.any(): continue
            i = np.where(ok, flow, -1).argmax(); r, c = np.unravel_index(i, low.shape)
            if flow[r, c] > best.get(g, (0,))[0]: best[g] = (float(flow[r, c]), low[r, c] + dep[:, r, c] / 100., np.hypot(z['east'][:, r, c].astype(float), z['north'][:, r, c].astype(float))); e, n = z['east'].astype(float), z['north'].astype(float); side = np.abs(e[:, r, c]).max() >= np.abs(n[:, r, c]).max(); cut = e[:, max(r - 15, 0):r + 16, c].sum(1) if side else n[:, r, max(c - 15, 0):c + 16].sum(1); net[g] = np.abs(cut)      # a wide river fills several squares: all that crosses 300 m to each side
    np.savez_compressed(out, **{g: v[1].astype('f4') for g, v in best.items()}, **{f'most_{g}': v[0] for g, v in best.items()}, **{f'flow_{g}': v[2].astype('f4') for g, v in best.items()}, **{f'net_{g}': v.astype('f4') for g, v in net.items()}); print(len(best), 'gauges')


def judge(file, gauges, begin=None):
    m, q = np.load(file), np.load(D / f'usgs_{gauges}.npz'); names = json.loads((D / 'usgs_basins.json').read_text()); k = int((np.datetime64(begin, 'h') - np.datetime64(str(q['t0'])[:13], 'h')) / np.timedelta64(1, 'h')) if begin else 0; out = []
    for g in [x for x in m.files if x[:5] not in ('most_', 'flow_') and x[:4] != 'net_' and 'high_' + x in q.files]:
        R = q['high_' + g].astype(float)[max(k - 1, 0):]; M = m[g].astype(float); n = min(len(M), len(R)); M, R = M[:n], R[:n]      # both from the hour before the storm on
        if n < 20 or not np.isfinite(R[:3]).any() or np.isfinite(R).mean() < .8: continue
        out.append((g, float(np.nanmax(R) - R[np.isfinite(R)][0]), float(M.max() - M[0]), g in HELD))
    for g, r, v, dam in sorted(out, key=lambda a: (a[3], -a[1])): print(g, names[g]['name'][:44].ljust(44), f'rise measured {r:5.2f} m, model {v:5.2f} m', HELD.get(g, ''), '' if r >= .3 else 'rose too little, not counted')
    a = np.array([(r, v) for _, r, v, dam in out if not dam and r >= .3]); e = np.abs(a[:, 1] - a[:, 0]).mean(); mid = np.median(a[:, 1] / a[:, 0]); print(f'{len(a)} gauges without a dam: mean absolute error {e:.2f} m (mark 0.50), middle of model / measured {mid:.2f} (mark 0.75 to 1.33):', 'PASSED' if e <= .5 and .75 <= mid <= 1.33 else 'NOT PASSED')
    b = np.array([(r, v) for g, r, v, dam in out if not dam and g not in ALSO and r >= .3]); print(f'  without Barre Plains, {len(b)}: {np.abs(b[:, 1] - b[:, 0]).mean():.2f} m, {np.median(b[:, 1] / b[:, 0]):.2f}'); return out


if __name__ == '__main__': dict(take=take, judge=judge)[sys.argv[1]](*sys.argv[2:])
