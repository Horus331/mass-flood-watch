"""Hourly river flow, 2014 to 2025, at every USGS stream gauge in and around District 3 that drains 350 km2 or less, with its basin outline.
Runs on GitHub machines (.github/workflows/rebuild_usgs.yml), because USGS is not reachable from everywhere and one gauge takes about 18 minutes.
    python usgs_flow.py part 3 23   fetch every 23rd gauge from number 3 -> parts/
    python usgs_flow.py join        put all parts together -> flood/data/usgs_flow.npz and usgs_basins.json"""
import io, json, sys, time, urllib.request as U
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
OUT = Path(__file__).parents[1] / 'data'; BOX = '-72.45,41.95,-71.30,42.75'; Y0, Y1 = 2014, 2025


def get(u, n=5):
    for i in range(n):
        try: return U.urlopen(U.Request(u, headers={'User-Agent': 'flood-research'}), timeout=180).read().decode()
        except Exception as e:
            if getattr(e, 'code', 0) == 404: return ''
            print('retry', i, str(e)[:80], u[:120], flush=True); time.sleep(5 * 2 ** i)
    return ''


def rows(t): L = [x for x in t.splitlines() if x and x[0] != '#']; h = L[0].split('\t') if L else []; return [dict(zip(h, x.split('\t'))) for x in L[2:]]


def year(k, y):
    x = get(f'https://waterservices.usgs.gov/nwis/iv/?format=json&sites={k}&parameterCd=00060&startDT={y}-01-01T00:00Z&endDT={y}-12-31T23:59Z'); t, v = [], []
    for s in json.loads(x)['value']['timeSeries'][:1] if x else []:
        for q in s['values'][0]['value']:
            f = float(q['value'])
            if f >= 0: t.append(int(np.datetime64(q['dateTime'][:19], 's').astype(int)) - (int(q['dateTime'][-6:-3]) * 3600 if q['dateTime'][-6] in '+-' else 0)); v.append(f)
    return t, v


def one(r):
    """One gauge -> parts/<site>.npz (hourly mean flow, m3/s) and parts/<site>.json (name, area, outline)."""
    k = r['site_no']
    with ThreadPoolExecutor(4) as p: Y = list(p.map(lambda y: year(k, y), range(Y0, Y1 + 1)))
    t = np.array(sum((a for a, _ in Y), [])); v = np.array(sum((b for _, b in Y), []))
    if len(t) < 5000: print(k, 'too short', len(t)); return
    i = (t - T[0] + 1800) // 3600; ok = (i >= 0) & (i < len(T)); n = np.bincount(i[ok], minlength=len(T)); s = np.bincount(i[ok], v[ok], minlength=len(T))
    q = np.where(n > 0, s / np.maximum(n, 1), np.nan) * .0283168; np.savez_compressed(f'parts/{k}.npz', q=np.array([float(f'{x:.3g}') for x in q], 'f4'))
    g = get(f'https://api.water.usgs.gov/nldi/linked-data/nwissite/USGS-{k}/basin?f=json')
    Path(f'parts/{k}.json').write_text(json.dumps(dict(name=r['station_nm'], km2=float(r['drain_area_va']) * 2.59, geometry=json.loads(g)['features'][0]['geometry'] if g else None)))
    print(k, r['station_nm'], round(float(np.isfinite(q).mean()), 2), bool(g), flush=True)


T = np.arange(int(np.datetime64(f'{Y0}-01-01T00', 's').astype(int)), int(np.datetime64(f'{Y1 + 1}-01-01T00', 's').astype(int)), 3600)
if sys.argv[1] == 'part':
    Path('parts').mkdir(exist_ok=True); S = [r for r in rows(get(f'https://waterservices.usgs.gov/nwis/site/?format=rdb&bBox={BOX}&siteType=ST&hasDataTypeCd=iv&parameterCd=00060&siteOutput=expanded'))
                                             if r.get('drain_area_va') and float(r['drain_area_va']) * 2.59 <= 350]
    print(len(S), 'gauges', flush=True)
    with ThreadPoolExecutor(2) as p: list(p.map(one, sorted(S, key=lambda r: r['site_no'])[int(sys.argv[2])::int(sys.argv[3])]))
else:
    P = sorted(Path('parts').rglob('*.npz')); print(len(P), 'gauges'); OUT.mkdir(exist_ok=True)
    np.savez_compressed(OUT / 'usgs_flow.npz', t0=T[0], n=len(T), **{p.stem: np.load(p)['q'] for p in P}); (OUT / 'usgs_basins.json').write_text(json.dumps({p.stem: json.loads(p.with_suffix('.json').read_text()) for p in P}, separators=(',', ':')))
