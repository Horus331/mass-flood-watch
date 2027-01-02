"""Hourly river flow (m3/s), height (m above the gauge's own zero, high_<gauge>) and place (at_<gauge>) at every gauge of usgs_basins.json for some hours. Runs on GitHub (rebuild_usgs_storm.yml).
python flood/jobs/usgs_storm.py <storm> <first hour, UTC> <hours> -> flood/data/usgs_<storm>.npz
python flood/jobs/usgs_storm.py check <storm> ...      fetches the hours of a saved file once more and compares; writes nothing
From USGS's new service, read by proto/usgs_api.py (the old one, waterservices, shuts on 22 February 2027)."""
import json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).parents[2]; D = ROOT / 'flood/data'; sys.path.insert(0, str(ROOT / 'proto'))


def hourly(series, first, n, factor):
    """[(time in UTC, value)] -> mean of the values nearest to every hour."""
    S, N = np.zeros(n), np.zeros(n)
    for t, v in series:
        h = int(np.round((np.datetime64(t[:19], 's') - first.astype('datetime64[s]')) / np.timedelta64(1, 'h') + 1e-6))
        if v is not None and v >= 0 and 0 <= h < n: S[h] += v; N[h] += 1
    return np.where(N > 0, S / np.maximum(N, 1), np.nan).astype('f4') * np.float32(factor), int((N > 0).sum())


def fetch(first, n, source='ogc'):
    import usgs_api as U
    B = list(json.loads((D / 'usgs_basins.json').read_text())); G, used = U.iv(sites=B, start=f'{first - 1}:00:00Z', end=f'{first + n}:00:00Z', source=source); Q = {}; print('from', used, len(G), 'of', len(B), 'gauges')
    for g, o in G.items():
        for code, name, factor in (('00060', g, .0283168), ('00065', 'high_' + g, .3048)):
            if o.get('series', {}).get(code): Q[name], k = hourly(o['series'][code], first, n, factor); print(name, 'hours', k, 'of', n)
        if o.get('lon') is not None: Q['at_' + g] = np.array([o['lon'], o['lat']], float)
    return Q


def check(storm):
    z = np.load(D / f'usgs_{storm}.npz'); first, n = np.datetime64(str(z['t0'])[:13], 'h'), int(z['n']); Q = fetch(first, n); worst = {}
    for kind in ('', 'high_'):
        K = [k for k in z.files if k not in ('t0', 'n') and not k.startswith('at_') and k.startswith('high_') == bool(kind)]; d = []
        for k in K:
            if k not in Q: print(storm, 'missing now:', k); continue
            a, b = z[k], Q[k]; m = np.isfinite(a) & np.isfinite(b); d.append((float(np.abs(b[m] - a[m]).max() / max(np.abs(a[m]).max(), 1e-3)) if m.any() else np.nan, k, int(np.isfinite(a).sum()), int(np.isfinite(b).sum())))
        d.sort(key=lambda x: -np.nan_to_num(x[0], nan=9)); print(storm, kind or 'flow', len(d), 'of', len(K), 'series; within 1 %:', sum(x[0] <= .01 for x in d), 'the worst (share of its highest, gauge, hours then, hours now):', d[:6])


if __name__ == '__main__' and sys.argv[1] == 'check': [check(s) for s in sys.argv[2:]]
elif __name__ == '__main__': name, first, n = sys.argv[1], np.datetime64(sys.argv[2], 'h'), int(sys.argv[3]); np.savez_compressed(D / f'usgs_{name}.npz', t0=str(first), n=n, **fetch(first, n, 'auto'))
