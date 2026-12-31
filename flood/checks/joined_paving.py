"""How much of the paving is really joined to a brook? River gauges in storms on dry ground, where the soil gives almost nothing. rules/when.md, 'Too much water at Millbury'. python -m flood.checks.joined_paving"""
import json
import numpy as np
from scipy.signal import lfilter
from flood import core, score as F
from flood.checks.gauge_rise import HELD
from flood.checks.water_split import OUT, land

SLOW, LINE = 6, .000546      # hours of the soil store (experiments/stored.yaml); rise of the line, m3/s per km2 and hour
LEFT_OUT = {**HELD, '01094500_': '', '01095375': 'Worcester reservoirs', '01173180': 'Barre Falls Dam', '01096500': 'Wachusett Reservoir', '01095505': 'Wachusett Reservoir'}


def quick(q, km2): q = np.maximum(q - q[0] - LINE * km2 * np.arange(len(q)), 0); return q.sum() * 3.6 / km2


def main():
    Q = np.load(core.HERE / 'data/usgs_flow.npz'); t0 = int(Q['t0']); S = [*F.truth('open')['storms'], *F.truth('tuning')['storms']]; rows = {}
    for g in Q.files:
        if g not in OUT or g in LEFT_OUT or any(k in OUT[g]['name'].upper() for k in (' DAM', 'COCHITUATE', 'QUINSIGAMOND', 'FRENCH RIVER')): continue
        km2 = OUT[g]['km2']; L = land(g, 100); a, group, _, lo, la = L; k = np.exp(-1 / SLOW); r = np.exp(-1 / km2 ** .4)
        if km2 > 350 or not len(a): continue
        for s in S:
            z = np.load(core.HERE / f'data/storms/{s}.npz'); t = (np.datetime64(str(z['t0'])[:13]) - np.datetime64('1970-01-01T00')).astype('timedelta64[h]').astype(int) - t0 // 3600; n = len(z['rain']) + 24; f = Q[g]
            if t < 1 or t + n > len(f): continue
            q = f[t - 1:t + n].astype(float)
            if not np.isfinite(q).all(): continue
            i = np.abs(z['lat'][:, None] - la).argmin(0); j = np.abs(z['lon'][:, None] - lo).argmin(0); pad = lambda v: np.r_[0, v, np.zeros(24)]; pav = pad((z['paved'][:, i, j] / 100. * a).mean(1)); soil = pad((z['soil'][:, group, i, j] / 100. * (1 - a)).mean(1)); river = lambda v: lfilter([1 - r], [1, -r], v); soil = lfilter([1 - k], [1, -k], soil); m3 = lambda v: river(v) * km2 / 3.6
            both, only = quick(m3(pav + soil), km2), quick(m3(pav), km2)
            if both > .3 and only >= 2 / 3 * both: rows.setdefault(g, dict(name=OUT[g]['name'], km2=round(km2, 1), joined=round(float(a.mean()), 3), r=[]))['r'].append((s, round(quick(q, km2), 2), round(both, 2)))
    out = {g: {**v, 'middle': round(float(np.median([(x + .1) / (m + .1) for _, x, m in v['r']])), 2), 'total': round(sum(x for _, x, _ in v['r']) / sum(m for *_, m in v['r']), 2)} for g, v in rows.items() if len(v['r']) >= 3}
    for g, v in sorted(out.items(), key=lambda x: -x[1]['joined']): print(g, f"{v['name'][:44]:44s} {v['km2']:6.1f} km2  joined {v['joined']:.3f}  storms {len(v['r']):2d}  river / model: middle {v['middle']:.2f} total {v['total']:.2f}")
    up = [v['middle'] for g, v in out.items() if v['joined'] >= .05 and g != '01109730']; print('built-up gauges without Millbury', len(up), 'middle', np.median(up) if up else None); (core.HERE / 'results/joined_paving.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main()
