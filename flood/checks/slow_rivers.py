"""How slowly do the slow rivers run, over all storms of 2014 to 2025? rules/when.md, "Is a slow river always slow?". python -m flood.checks.slow_rivers"""
import json
import numpy as np
from flood import core

D = core.HERE / 'data'; KM2 = {'01103500': 183 * 2.59}; NAME = {'01095220': 'Stillwater', '01103280': 'Medway', '01098530': 'Saxonville', '01097000': 'Maynard', '01097300': 'Nashoba', '01103500': 'Dover'}


def storms(q, km2, least=.12, apart=120, before=48):
    """-> [hour 0 of every storm]: the lowest flow in the `before` hours ahead of a top of `least` m3/s per km2 or more"""
    v = np.nan_to_num(q, nan=-1); got = []
    for i in np.argsort(-v):
        if v[i] < least * km2: break
        if i > before and i + apart < len(v) and all(abs(i - g) >= apart for g in got): got.append(int(i))
    return sorted(i - before + int(np.nanargmin(q[i - before:i + 1])) for i in got if np.isfinite(q[i - before:i + 1]).any())


def main(upto=44, whole=120):
    F = dict(np.load(D / 'usgs_flow.npz')); B = json.loads((D / 'usgs_basins.json').read_text())
    if (D / 'usgs_more.npz').exists(): F |= {k: v for k, v in np.load(D / 'usgs_more.npz').items() if k not in ('t0', 'n')}
    G = [g for g in NAME if g in F]; km = {g: KM2.get(g) or B[g]['km2'] for g in G}; S = storms(F['01095220'], km['01095220']); print(len(S), 'storms'); R = {}
    for g in G:
        r = []
        for i in S:
            q = F[g][i:i + whole + 1]; ok = np.isfinite(q).mean() > .9 and np.isfinite(q[0]); w = np.nan_to_num(q - q[0]) * 3.6 / km[g]; r.append((w[:upto + 1].sum(), w.sum(), int(np.nanargmax(q)), float(np.nanmax(q)) / km[g]) if ok else (np.nan,) * 4)
        R[g] = np.array(r, float)
    m = R['01103280']
    for g in G:
        r = R[g]; a = r[:, 0] / r[:, 1]; big = m[:, 0] > 5; x = (r[:, 0] / m[:, 0])[big]; x = x[np.isfinite(x)]; d = r[:, 2] - m[:, 2]; d = d[np.isfinite(d)]; print(f'{NAME[g]:11s} share of its 120 h water passed by hour {upto}: {np.nanmedian(a[r[:, 1] > 1]):.2f}; mm by then over Medway (Medway over 5 mm, {len(x)} storms): middle {np.median(x):.2f}, 10 to 90 % {np.quantile(x, .1):.2f} to {np.quantile(x, .9):.2f}; top after Medway: middle {np.median(d):.0f} h, later in {(d > 0).sum()} of {(d != 0).sum()}; top per km2 {np.nanmedian(r[:, 3]):.3f}')
    return S, R


if __name__ == '__main__': main()
