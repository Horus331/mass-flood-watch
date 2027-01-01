"""Hourly river flow, 2014 to 2025, of gauges that usgs_flow.py leaves out because they drain more than 350 km2. On GitHub machines (rebuild_usgs_more.yml).
    python -m flood.jobs.usgs_more 01103500 -> flood/data/usgs_more.npz, hour for hour like usgs_flow.npz (m3/s, middle of each hour, nan where nothing was measured)"""
import sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from flood.jobs import usgs_flow as U


def main(gauges):
    t0 = int(np.datetime64(f'{U.Y0}-01-01T00', 's').astype(int)); n = int((np.datetime64(f'{U.Y1 + 1}-01-01T00', 's').astype(int) - t0) // 3600); out = {}
    for g in gauges:
        with ThreadPoolExecutor(4) as x: P = list(x.map(lambda y: U.year(g, y), range(U.Y0, U.Y1 + 1)))
        t = np.concatenate([np.array(p[0], 'i8') for p in P]); v = np.concatenate([np.array(p[1], float) for p in P]) * .0283168; h = (t - t0) // 3600; ok = (h >= 0) & (h < n); s, c = (np.bincount(h[ok], w, n) for w in (v[ok], np.ones(ok.sum()))); out[g] = np.where(c > 0, s / np.maximum(c, 1), np.nan).astype('f4'); print(g, int((c > 0).sum()), 'hours of', n, 'highest', float(np.nanmax(out[g])))
    np.savez_compressed(U.OUT / 'usgs_more.npz', t0=t0, n=n, **out)


if __name__ == '__main__': main(sys.argv[1:])
