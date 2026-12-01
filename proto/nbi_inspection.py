"""Descriptive readout (no model change): federal NBI inspection items next to the culvert inspection list (docs/proto/phase1/inspection_v2.json)
and a District 3 summary of NBI structures over water with low ratings.  NBI coding (FHWA Recording and Coding Guide): items 58-62 condition
0-9 (4 = poor, 3 = serious, 2 = critical; N = not applicable), 71 waterway adequacy 0-9 (lower = more frequent overtopping), 113 scour
critical (3 = scour critical, 2 = critical with countermeasures needed ... 8/9 stable, N/U/T other codes).  Source file docs/network/nbi_ma.json
(NBI 2024 Massachusetts, fetched 2026-10-18)."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NB = json.load(open(f'{ROOT}/docs/network/nbi_ma.json')); C = NB['columns']; R = [dict(zip(C, r)) for r in NB['rows']]
X = json.load(open(f'{ROOT}/docs/network/crossings_all_v2.json')); XC = X['columns']; XI = {r[XC.index('id')]: r for r in X['rows']}
INS = json.load(open(f'{ROOT}/docs/proto/phase1/inspection_v2.json'))['top']
def dist(a, b, c, d):
    k = math.cos(math.radians((b + d) / 2)); return math.hypot((a - c) * 111320 * k, (b - d) * 110540)
def pos(t):
    i = t['id']
    if i.startswith('naacc:xy') or (t.get('naacc_code') or '').startswith('xy'):
        s = (t.get('naacc_code') or i.split(':')[1])[2:]; lat = float(s[:2] + '.' + s[2:8]); lon = -float(s[8:10] + '.' + s[10:16]); return lon, lat
    r = XI.get(i); return (r[0], r[1]) if r else (None, None)
def low(v, lim=4):
    try: return int(v) <= lim
    except (TypeError, ValueError): return False
out = dict(source=NB.get('source'), made_by='proto/nbi_inspection.py', list=[], district={})
for t in INS:
    lon, lat = pos(t)
    near = sorted(((dist(lon, lat, r['lon'], r['lat']), r) for r in R if lon is not None), key=lambda z: z[0])[:1]
    d, r = near[0] if near else (None, None)
    row = dict(rank=t['rank'], road=t['road'], town=t['town'], lon=lon, lat=lat)
    if d is not None and d <= 60:
        row.update(nbi_id=r['id'], nbi_dist_m=round(d), year=r['year'], culvert=bool(r['culvert']),
                   **{k: r[k] for k in ('deck_58', 'super_59', 'sub_60', 'channel_61', 'culvert_62', 'waterway_71', 'scour_113', 'adt', 'route')})
    else: row.update(nbi_id=None, nearest_nbi_m=round(d) if d is not None else None)
    out['list'].append(row)
x0, y0, x1, y1 = -72.35, 41.95, -71.25, 42.75     # District 3 box (EPSG:26986 128000,856000 - 206000,946000) in lon/lat, rounded outward
D = [r for r in R if x0 <= r['lon'] <= x1 and y0 <= r['lat'] <= y1]
over_water = [r for r in D if r['waterway_71'] not in (None, 'N', '')]
out['district'] = dict(structures=len(D), over_water=len(over_water), culverts=sum(1 for r in D if r['culvert']),
                       scour_critical_113_le3=sum(1 for r in D if low(r['scour_113'], 3)),
                       waterway_71_le4=sum(1 for r in over_water if low(r['waterway_71'])),
                       channel_61_le4=sum(1 for r in D if low(r['channel_61'])),
                       culvert_62_le4=sum(1 for r in D if low(r['culvert_62'])))
json.dump(out, open(f'{ROOT}/docs/proto/audit/nbi_inspection.json', 'w'), indent=1)
for r in out['list']: print(r)
print(out['district'])
