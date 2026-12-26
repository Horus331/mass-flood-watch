"""Hourly river flow from October 2007 to 2013 at the rivers of the soil piece: years nobody has looked at (rules/ground.md, "A wet share that grows"). Runs on GitHub (rebuild_usgs_early.yml). -> flood/data/usgs_early.npz"""
import json, sys, time, urllib.request as U
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
D = Path(__file__).parents[1] / 'data'; T0, N = 1191196800, 54816; SITES = sys.argv[1].split(',')      # 1 Oct 2007 00Z to 1 Jan 2014 00Z


def get(u):
    for i in range(6):
        try: return U.urlopen(U.Request(u, headers={'User-Agent': 'flood-research'}), timeout=180).read().decode()
        except Exception as e:
            if getattr(e, 'code', 0) == 404: return ''
            print('retry', i, str(e)[:80], flush=True); time.sleep(5 * 2 ** i)
    return ''


def part(a):
    k, y, m = a; b = f'{y + (m > 6)}-{(m + 5) % 12 + 1:02d}-01'; x = get(f'https://waterservices.usgs.gov/nwis/iv/?format=json&sites={k}&parameterCd=00060&startDT={y}-{m:02d}-01T00:00Z&endDT={b}T00:00Z'); t, v = [], []
    for s in json.loads(x)['value']['timeSeries'][:1] if x else []:
        for q in s['values'][0]['value']:
            f = float(q['value'])
            if f >= 0: t.append(int(np.datetime64(q['dateTime'][:19], 's').astype(int)) - (int(q['dateTime'][-6:-3]) * 3600 if q['dateTime'][-6] in '+-' else 0)); v.append(f)
    return k, t, v


jobs = [(k, y, m) for k in SITES for y in range(2007, 2014) for m in (1, 7) if (y, m) >= (2007, 7)]; S = {k: (np.zeros(N), np.zeros(N)) for k in SITES}
with ThreadPoolExecutor(4) as p:
    for k, t, v in p.map(part, jobs):
        i = (np.array(t, 'i8') - T0 + 1800) // 3600; ok = (i >= 0) & (i < N); S[k][0][:] += np.bincount(i[ok], np.array(v)[ok], minlength=N); S[k][1][:] += np.bincount(i[ok], minlength=N)
Q = {k: np.array([float(f'{x:.3g}') for x in np.where(n > 0, s / np.maximum(n, 1), np.nan) * .0283168], 'f4') for k, (s, n) in S.items()}
for k, q in Q.items(): print(k, 'hours with a value', round(float(np.isfinite(q).mean()), 2))
np.savez_compressed(D / 'usgs_early.npz', t0=T0, n=N, **Q)
