"""Flow at the river gauges of one storm, model against river: highest flow, and storm water passed by some hour. python -m flood.checks.gauge_flow <gauges file of gauge_rise take> <usgs storm name, such as ev20261228> <first hour of the run> [hour, 44]
In the model all the water that crosses 300 m to each side of the gauge; where that sum cancels in a bend (its top under 0.7 of the fullest square) that square. A measured record with a hole at its top, or more than a tenth of its hours missing, is not counted; shorter holes are bridged."""
import json, sys
import numpy as np
from flood import core
from flood.checks.gauge_rise import ALSO, HELD as NAMED

D = core.HERE / 'data'; HELD = NAMED | ALSO


def passes(m, g):
    """-> [hour] m3/s in the model, how it was read"""
    a, b = m['net_' + g].astype(float), m['flow_' + g].astype(float); return (a, 'sum') if a.max() >= .7 * b.max() else (b, 'square')


def whole(q, most=.1):
    """A measured record without its short holes, or None when it can't be trusted: too many holes, or one beside its highest value."""
    q = np.asarray(q, float); bad = ~np.isfinite(q)
    if bad.mean() > most: return None
    i = np.arange(len(q)); q = np.interp(i, i[~bad], q[~bad]); t = int(q.argmax()); return None if bad[max(t - 1, 0):t + 2].any() else q


def one(q, km2, hour=44): return float(q.max()), int(q.argmax()), float((q[:hour + 1] - q[0]).sum() * 3.6 / km2)


def main(file, usgs, begin, hour=44, r=.01):
    m, u = np.load(file), np.load(D / f'usgs_{usgs}.npz'); B = json.loads((D / 'usgs_basins.json').read_text()); k = int((np.datetime64(begin, 'h') - np.datetime64(str(u['t0'])[:13], 'h')) / np.timedelta64(1, 'h')); out = {}
    for g in sorted(n[4:] for n in m.files if n[:4] == 'net_'):
        if g not in u.files: continue
        v, how = passes(m, g); q = u[g].astype(float)[k:k + len(v)]; q = q[:np.flatnonzero(np.isfinite(q))[-1] + 1] if np.isfinite(q).any() else q; n = len(q); q = whole(q) if n > hour else None; name = B[g]['name'][:40].ljust(40)
        if q is None: print(g, name, 'record with holes, or too short: not counted'); continue
        a, b = one(v[:n], B[g]['km2'], hour), one(q, B[g]['km2'], hour); t = np.arange(hour + 1); fall = b[2] + float((q[0] * (1 - 1 / (1 + r * t))).sum() * 3.6 / B[g]['km2']); out[g] = (a[0] / b[0], a[2], b[2], fall); print(g, name, f'top {a[0]:5.1f} ({how}) measured {b[0]:5.1f} = {a[0] / b[0]:.2f}; mm by {hour} h {a[2]:5.1f}, measured {b[2]:5.1f}, above a falling base {fall:5.1f} = {a[2] / fall:.2f}', HELD.get(g, ''))
    f = [v for g, v in out.items() if g not in HELD]; x = np.array([v[0] for v in f]); y = np.array([v[1] / v[3] for v in f]); print(f'{len(f)} gauges without a dam: top in the middle {np.median(x):.2f} times the measured, {int(((x >= .75) & (x <= 1.33)).sum())} inside 0.75 to 1.33; storm water by hour {hour} {np.median(y):.2f} times, {int(((y >= .75) & (y <= 1.33)).sum())} inside'); return out


if __name__ == '__main__': main(*sys.argv[1:4], *map(int, sys.argv[4:5]))
