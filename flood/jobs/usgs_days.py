"""(Run again 29 Dec for August 2026.) Mean flow of the day before a storm (m3/s per km2) at our river gauges, for storms outside 2014 to 2025. Runs on GitHub (rebuild_usgs_days.yml), because USGS is not reachable from everywhere. -> flood/data/usgs_days.json"""
import datetime as dt, json, time, urllib.request as U
from pathlib import Path
import numpy as np



def get(u):
    for i in range(6):
        try: return U.urlopen(U.Request(u, headers={'User-Agent': 'flood-research'}), timeout=180).read()
        except OSError as e: print('retry', i, str(e)[:80], flush=True); time.sleep(5 * 2 ** i)
    raise SystemExit('USGS did not answer')


D = Path(__file__).parents[1] / 'data'; B = json.loads((D / 'usgs_basins.json').read_text()); out = {}
SOON = {'ev20261228': '2026-12-28'}      # storms whose file is not made yet: name and first day
for name, t in sorted({**SOON, **{f.stem: str(np.load(f)['t0'])[:10] for f in (D / 'storms').glob('*.npz')}}.items()):
    if 2014 <= int(t[:4]) <= 2025: continue
    day = str(dt.date.fromisoformat(t) - dt.timedelta(1)); u = f'https://waterservices.usgs.gov/nwis/dv/?format=json&sites={",".join(B)}&startDT={day}&endDT={day}&parameterCd=00060&statCd=00003'; q = {}
    for s in json.loads(get(u))['value']['timeSeries']:
        k = s['sourceInfo']['siteCode'][0]['value']; v = s['values'][0]['value']
        if v and float(v[0]['value']) >= 0: q[k] = round(float(v[0]['value']) * .0283168 / B[k]['km2'], 5)
    out[name] = dict(day=day, flow=q); print(name, day, len(q), 'gauges, middle', round(float(np.median(list(q.values()))), 4) if q else None)
(D / 'usgs_days.json').write_text(json.dumps(out, indent=0))

# 27 Dec: also for the forecast storm. 29 Dec: also for the storm of 28 December, before its file is made
