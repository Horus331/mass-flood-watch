"""Hourly river flow (m3/s), height (m above the gauge's own zero, high_<gauge>) and place (at_<gauge>) at every gauge of usgs_basins.json for a storm that has just passed. Runs on GitHub (rebuild_usgs_storm.yml).
python flood/jobs/usgs_storm.py <storm> <first hour, UTC> <hours> -> flood/data/usgs_<storm>.npz"""
import json, sys, time, urllib.request as U
from pathlib import Path
import numpy as np
D = Path(__file__).parents[1] / 'data'; name, first, n = sys.argv[1], np.datetime64(sys.argv[2], 'h'), int(sys.argv[3]); B = list(json.loads((D / 'usgs_basins.json').read_text())); Q = {}


def get(u):
    for i in range(6):
        try: return U.urlopen(U.Request(u, headers={'User-Agent': 'flood-research'}), timeout=180).read().decode()
        except Exception as e: print('retry', i, str(e)[:80], flush=True); time.sleep(5 * 2 ** i)


for a in range(0, len(B), 10):
    x = get(f'https://waterservices.usgs.gov/nwis/iv/?format=json&sites={",".join(B[a:a + 10])}&parameterCd=00060,00065&startDT={first - 1}:00Z&endDT={first + n}:00Z')
    for s in json.loads(x)['value']['timeSeries'] if x else []:
        S, N = np.zeros(n), np.zeros(n)
        for q in s['values'][0]['value']:
            v, off = float(q['value']), int(q['dateTime'][-6:-3]) if q['dateTime'][-6] in '+-' else 0; h = int(np.round((np.datetime64(q['dateTime'][:19], 's') - np.timedelta64(off, 'h') - first.astype('datetime64[s]')) / np.timedelta64(1, 'h') + 1e-6))
            if v >= 0 and 0 <= h < n: S[h] += v; N[h] += 1
        k = s['sourceInfo']['siteCode'][0]['value']; high = s['variable']['variableCode'][0]['value'] == '00065'; Q['high_' * high + k] = np.where(N > 0, S / np.maximum(N, 1), np.nan).astype('f4') * np.float32(.3048 if high else .0283168); at = s['sourceInfo']['geoLocation']['geogLocation']; Q['at_' + k] = np.array([at['longitude'], at['latitude']], float); print('high_' * high + k, 'hours', int((N > 0).sum()), 'of', n)
np.savez_compressed(D / f'usgs_{name}.npz', t0=str(first), n=n, **Q)
