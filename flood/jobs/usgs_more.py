"""Hourly river flow, 2014 to 2025, of gauges that usgs_flow.py leaves out because they drain more than 350 km2. On GitHub machines (rebuild_usgs_more.yml).
    python -m flood.jobs.usgs_more 01103500 -> flood/data/usgs_more.npz, hour for hour like usgs_flow.npz (m3/s, middle of each hour, nan where nothing was measured)"""
import json, sys, time, urllib.request as U
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

OUT, Y0, Y1 = Path(__file__).parents[1] / 'data', 2014, 2025      # get and year are those of usgs_flow.py, which runs as soon as it is imported


def get(u, n=5):
    for i in range(n):
        try: return U.urlopen(U.Request(u, headers={'User-Agent': 'flood-research'}), timeout=180).read().decode()
        except Exception as e:
            if getattr(e, 'code', 0) == 404: return ''
            print('retry', i, str(e)[:80], u[:120], flush=True); time.sleep(5 * 2 ** i)
    return ''


def year(k, y):
    x = get(f'https://waterservices.usgs.gov/nwis/iv/?format=json&sites={k}&parameterCd=00060&startDT={y}-01-01T00:00Z&endDT={y}-12-31T23:59Z'); t, v = [], []
    for s in json.loads(x)['value']['timeSeries'][:1] if x else []:
        for q in s['values'][0]['value']:
            f = float(q['value'])
            if f >= 0: t.append(int(np.datetime64(q['dateTime'][:19], 's').astype(int)) - (int(q['dateTime'][-6:-3]) * 3600 if q['dateTime'][-6] in '+-' else 0)); v.append(f)
    return t, v


def main(gauges):
    t0 = int(np.datetime64(f'{Y0}-01-01T00', 's').astype(int)); n = int((np.datetime64(f'{Y1 + 1}-01-01T00', 's').astype(int) - t0) // 3600); out = {}
    for g in gauges:
        with ThreadPoolExecutor(4) as x: P = list(x.map(lambda y: year(g, y), range(Y0, Y1 + 1)))
        t = np.concatenate([np.array(p[0], 'i8') for p in P]); v = np.concatenate([np.array(p[1], float) for p in P]) * .0283168; h = (t - t0 + 1800) // 3600; ok = (h >= 0) & (h < n); s, c = (np.bincount(h[ok], w, n) for w in (v[ok], np.ones(ok.sum()))); out[g] = np.where(c > 0, s / np.maximum(c, 1), np.nan).astype('f4'); print(g, int((c > 0).sum()), 'hours of', n, 'highest', float(np.nanmax(out[g])))
    np.savez_compressed(OUT / 'usgs_more.npz', t0=t0, n=n, **out)


if __name__ == '__main__': main(sys.argv[1:])
