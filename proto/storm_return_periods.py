"""How rare was each storm's rain?  Descriptive (reporting only): NOAA Atlas 14 partial-duration depths (data/atlas14/na14_d3_pds.npz)
interpolated in log(return period) to give an approximate return period for (a) the 29 held-out District 3 report sites (radar total and
peak hour from docs/proto/district/MISSES_TABLE.md, at the site's own Atlas 14 cell) and (b) the 25 catalogued District 3 storms (box
maximum peak hour and 99th-percentile total from docs/proto/parity/bias_by_storm.json, against the District median Atlas 14 depths).
Storm totals are compared with the 24-h depth (an approximation: most totals fall within ~24 h; a longer storm makes the return period
look larger than it is).  Below the 1-yr value -> '<1 yr'; above the 100-yr value -> '>100 yr'.  Locked storms are not in either file."""
import json, re, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = np.load(f'{ROOT}/data/atlas14/na14_d3_pds.npz'); T = [1, 2, 5, 10, 25, 50, 100]
lon0, lat_top, cs = float(Z['lon0']), float(Z['lat_top']), float(Z['cellsize_deg'])
def depths(d, lon=None, lat=None):
    if lon is None: return [float(np.nanmedian(Z[f'p{t}yr_{d}'])) for t in T]
    r, c = int((lat_top - lat) / cs), int((lon - lon0) / cs); return [float(Z[f'p{t}yr_{d}'][r, c]) for t in T]
def rp(mm, dep):
    if mm is None or not np.isfinite(mm): return None
    if mm < dep[0]: return '<1'
    if mm > dep[-1]: return '>100'
    return round(float(np.exp(np.interp(mm, dep, np.log(T)))), 1)
out = dict(made_by='proto/storm_return_periods.py', note=__doc__.split('\n')[0], sites=[], storms=[])
S = {s['id']: s for s in json.load(open(f'{ROOT}/docs/proto/district/miss_sites.json'))['sites']}
for line in open(f'{ROOT}/docs/proto/district/MISSES_TABLE.md'):
    m = re.match(r'\| (\S+) \|.*\| ([\d.]+) / ([\d.]+) mm \|\s*$', line)
    if not m or m.group(1) not in S: continue
    s = S[m.group(1)]; tot, pk = float(m.group(2)), float(m.group(3))
    out['sites'].append(dict(id=s['id'], storm=s['storm'], town=s['town'], total_mm=tot, peak1h_mm=pk,
                             rp_1h_yr=rp(pk, depths('60m', s['lon'], s['lat'])), rp_24h_yr=rp(tot, depths('24h', s['lon'], s['lat']))))
for s in json.load(open(f'{ROOT}/docs/proto/parity/bias_by_storm.json'))['storms']:
    out['storms'].append(dict(storm=s['storm'], role=s.get('role'), peak1h_max_mm=s.get('peak1h_max_mm'), total_p99_mm=s.get('rain_total_p99_mm'),
                              rp_1h_yr=rp(s.get('peak1h_max_mm'), depths('60m')), rp_24h_yr=rp(s.get('rain_total_p99_mm'), depths('24h')),
                              hits_top3=s.get('hits3'), sites=s.get('sites')))
out['district_median_mm'] = {'1h': dict(zip(T, [round(x, 1) for x in depths('60m')])), '24h': dict(zip(T, [round(x, 1) for x in depths('24h')]))}
json.dump(out, open(f'{ROOT}/docs/proto/audit/storm_return_periods.json', 'w'), indent=1)
for r in out['sites']: print(r)
for r in out['storms']: print(r)
print(out['district_median_mm'])
