"""rules/when.md, 'Paving in small storms': the first loss of paving, chosen on Gates Brook, judged at Millbury. python -m flood.checks.first_loss"""
import json
import numpy as np
from scipy.signal import lfilter
from flood import core
from flood.checks.joined_paving import SLOW, quick
from flood.checks.water_split import OUT, land
from flood.pieces.ground import paved_runoff


def series(g, storms, loss):
    """[(river, model)] mm. The film of 1.5 mm is already taken; the rest of the loss is a second film"""
    Q = np.load(core.HERE / 'data/usgs_flow.npz'); t0 = int(Q['t0']); a, group, _, lo, la = land(g, 100); km2 = OUT[g]['km2']; k = np.exp(-1 / SLOW); r = np.exp(-1 / km2 ** .4); got = []
    for s in storms:
        z = np.load(core.HERE / f'data/storms/{s}.npz'); t = (np.datetime64(str(z['t0'])[:13]) - np.datetime64('1970-01-01T00')).astype('timedelta64[h]').astype(int) - t0 // 3600; n = len(z['rain']) + 24; q = Q[g][t - 1:t + n].astype(float); i = np.abs(z['lat'][:, None] - la).argmin(0); j = np.abs(z['lon'][:, None] - lo).argmin(0); pad = lambda v: np.r_[0, v, np.zeros(24)]
        p = z['paved'][:, i, j].astype('f8') / 100; p = paved_runoff(p, first_mm=loss - 1.5) if loss > 1.5 else p; soil = pad((z['soil'][:, group, i, j] / 100. * (1 - a)).mean(1)); w = pad((p * a).mean(1)) + lfilter([1 - k], [1, -k], soil); got.append((quick(q, km2), quick(lfilter([1 - r], [1, -r], w) * km2 / 3.6, km2)))
    return np.array(got)


def main():
    J = json.loads((core.HERE / 'results/joined_paving.json').read_text()); err = lambda v: float(np.abs(np.log((v[:, 0] + .3) / (v[:, 1] + .3))).mean()); out = {}
    for g in ('01095434', '01109730'):
        S = [x[0] for x in J[g]['r']]
        for loss in (1.5, 3, 5, 8, 12): v = series(g, S, loss); a = S.index('aug2021'); out[f'{g} {loss:g}'] = dict(error=round(err(v), 3), total=round(v[:, 0].sum() / v[:, 1].sum(), 2), aug2021=round(v[a, 1] / v[a, 0], 2)); print(g, loss, out[f'{g} {loss:g}'], '(total: river / model; aug2021: model / river)')
    (core.HERE / 'results/first_loss.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main()
