"""LEARN1 answer key (docs/proto/rank/LEARN1_PREREG.md section 1): the rebuild's open key (branch claude/mfw-rebuild-m4iag0,
flood/truth/open.json at fc01b7d7, copied to docs/proto/rank/learn1_key/base_open_fc01b7d7.json) with LABELS_OPEN_AUDIT Amendments 1-2
applied by script.  Open storms only: the held-out key is not read here.  No label file is changed and no row is deleted; every dropped,
flagged or moved row is listed in changes.csv.

    python proto/rank/learn1_key.py            # -> docs/proto/rank/learn1_key/{key_open.json, changes.csv, road_only.csv, summary.json}

Amendment 1: (a) a seeclickfix.com link makes a row crowd; (b) an NWS / NOAA row counts only if its event type is FLOOD, FLASH FLOOD or
HEAVY RAIN; (c) water-main text is out; (d) Sudbury 2 Mar 2018 closures stay, flagged.
Amendment 2: official labels placed at a road's centre vertex (stored point = the centre vertex of the named road, within 2 m) and
"exact" labels whose two names are one road are re-placed from their own text by two blind readers (reader1.json, reader2.json; tool
proto/rank/place_tool.py).  A label keeps a point only when both readers placed it within 150 m of each other (the mean of the two);
otherwise it is "road only" (listed in road_only.csv, out of the point key).  Re-placed labels are matched to roads whose line passes
within 30 m (lines densified to 2 m), inside the storm's scored roads; every other label keeps the original 30 m match of the old run.
Sites are then rebuilt exactly as flood/truth/build.py: reports within 150 m of each other form one site.
"""
import csv, hashlib, json, os, re, sys
from pathlib import Path
import numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; OUT = ROOT / 'docs' / 'proto' / 'rank' / 'learn1_key'
sys.path.insert(0, str(ROOT / 'proto'))
XY = Transformer.from_crs(4326, 26986, always_xy=True).transform; LL = Transformer.from_crs(26986, 4326, always_xy=True).transform
FLOOD_TYPE = re.compile(r'^\s*(FLASH FLOOD|FLOOD|HEAVY RAIN)\b', re.I)
WATER_MAIN = re.compile(r'water main|main break|water line|broken pipe|hydrant|leak', re.I)
SAME_ROAD = {'EV20240109-003', 'EV20240109-005'}     # "Grafton St (Route 122)": the two names are one road (Amendment 2 rule 1)


def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]


def rows_of_key(O, read):
    rows = []
    for d in ('base_v1', 'a2_v1'):
        for p in sorted((ROOT / 'docs/proto/events_open' / d).iterdir()):
            if not (p / 'segpd.json').exists(): continue
            S = json.load(open(p / 'segpd.json')); s = S['storm']
            if s not in O: continue
            L = {f'{f.name}:{r["id"]}': r for f in sorted((ROOT / 'proto' / 'data').glob(f'labels_{s}_*.csv')) for r in csv.DictReader(open(f))}
            for k, v in S['matches'].items():
                if not v or k not in L: continue
                r = L[k]; m = re.search(r'issues/(\d+)', r.get('source_url') or '')
                if m and read.get(m.group(1)) != 'yes': continue
                rows.append(dict(storm=s, key=k, roads0=sorted(v), at=S['segment'], **r))
    return rows


def centre_vertex_dist(geo, r):
    A = geo.seg_pts(r['road'], r['town'] or None, None)
    if A is None: return None
    x, y = XY(float(r['lon']), float(r['lat'])); c = A.mean(0); k = np.hypot(*(A - c).T).argmin()
    return float(np.hypot(A[k, 0] - x, A[k, 1] - y))


def line_index():
    import labels_expand as LE
    G = json.load(open(ROOT / 'docs' / 'graph_segments.json')); P = []; S = []
    for i, g in enumerate(G['geo']):
        for part in LE._decode(g):
            x, y = XY([p[0] for p in part], [p[1] for p in part]); A = np.column_stack([x, y])
            for a, b in zip(A[:-1], A[1:]):
                n = max(int(np.hypot(*(b - a)) // 2) + 1, 1); t = np.linspace(0, 1, n + 1)[:, None]; P.append(a + (b - a) * t); S.append(np.full(n + 1, i))
    return cKDTree(np.vstack(P)), np.concatenate(S)


def main():
    O = json.load(open(OUT / 'base_open_fc01b7d7.json'))['storms']
    read = {r['id']: r['answer'] for r in csv.DictReader(open(OUT / 'base_readings_fc01b7d7.csv'))}
    rows = rows_of_key(O, read)
    import events_build as EB
    geo = EB.Geo()
    R1 = {x['id']: x for x in json.load(open(OUT / 'reader1.json'))}; R2 = {x['id']: x for x in json.load(open(OUT / 'reader2.json'))}
    kd, kseg = line_index()
    changes, road_only, kept = [], [], []
    for r in rows:
        rid = r['id']; why = []
        who = 'official' if (r.get('src_class') or 'official') == 'official' else 'crowd'
        if 'seeclickfix.com' in (r.get('source_url') or '') and who == 'official': who = 'crowd'; why.append('A1a seeclickfix link: crowd')
        if ('NWS' in r['source'] or 'NOAA' in r['source']) and not FLOOD_TYPE.match(r['quote'] or ''):
            changes.append(dict(id=rid, storm=r['storm'], action='dropped', reason='A1b NWS/NOAA event type is not flood: ' + (r['quote'] or '').split(':')[0][:30])); continue
        if WATER_MAIN.search((r['quote'] or '') + ' ' + (r['name'] or '')):
            changes.append(dict(id=rid, storm=r['storm'], action='dropped', reason='A1c water main / leak text')); continue
        flag = ['sudbury_20180302'] if rid.startswith('EV20180302') else []
        if flag: changes.append(dict(id=rid, storm=r['storm'], action='flagged', reason='A1d Sudbury 2 Mar 2018 closure with no cause'))
        lon, lat, roads = float(r['lon']), float(r['lat']), r['roads0']
        cv = centre_vertex_dist(geo, r) if who == 'official' and r['coord_quality'] == 'approx' else None
        if (cv is not None and cv < 2) or rid in SAME_ROAD:
            a, b = R1.get(rid), R2.get(rid); base = dict(id=rid, storm=r['storm'], old_lon=lon, old_lat=lat, reader1=a and a['method'], reader2=b and b['method'])
            pa = a and a.get('lon') is not None; pb = b and b.get('lon') is not None
            gap = float(np.hypot(*np.subtract(XY(a['lon'], a['lat']), XY(b['lon'], b['lat'])))) if pa and pb else None
            if gap is None or gap > 150:
                road_only.append(dict(id=rid, storm=r['storm'], town=r['town'], road=r['road'], who=who, flag=';'.join(flag),
                                      reason=('readers disagree: ' if (pa or pb) else 'no usable point: ') + ' / '.join(filter(None, [a and (a.get('reason') or a.get('detail')), b and (b.get('reason') or b.get('detail'))]))[:300]))
                changes.append(dict(base, action='road_only', reason='A2 ' + ('one reader placed it, the other did not' if (pa or pb) else 'neither reader found a point'))); continue
            lon, lat = (a['lon'] + b['lon']) / 2, (a['lat'] + b['lat']) / 2; x, y = XY(lon, lat)
            roads = sorted({int(s) for s in kseg[kd.query_ball_point([x, y], 30.0)]} & set(r['at']))
            changes.append(dict(base, action='moved', new_lon=round(lon, 6), new_lat=round(lat, 6), gap_m=round(gap, 1),
                                moved_m=round(float(np.hypot(*np.subtract((x, y), XY(r['lon'], r['lat'])))), 0), new_roads=len(roads),
                                reason=f"A2 {a['method']}: {a['detail'][:120]}"))
            if not roads: road_only.append(dict(id=rid, storm=r['storm'], town=r['town'], road=r['road'], who=who, flag=';'.join(flag), reason='new point has no scored road within 30 m')); continue
        kept.append(dict(storm=r['storm'], id=rid, lon=lon, lat=lat, roads=roads, who=who, flag=flag))
    storms = {}
    for s in sorted({k['storm'] for k in kept}):
        K = [k for k in kept if k['storm'] == s]; xy = np.array([XY(k['lon'], k['lat']) for k in K])
        p = cKDTree(xy).query_pairs(150, output_type='ndarray').reshape(-1, 2)
        c = connected_components(coo_matrix((np.ones(len(p)), (p[:, 0], p[:, 1])), shape=(len(K),) * 2), directed=False)[1]
        sites = []
        for g in np.unique(c):
            ks = [k for k, x in zip(K, c) if x == g]
            sites.append(dict(id=ks[0]['id'], roads=sorted({x for k in ks for x in k['roads']}), who='official' if any(k['who'] == 'official' for k in ks) else 'crowd',
                              flag=sorted({f for k in ks for f in k['flag']}), reports=[k['id'] for k in ks]))
        storms[s] = dict(roads=O[s]['roads'], sites=sites)
    J = dict(name='learn1_open', sealed=False, base='rebuild flood/truth/open.json @ fc01b7d7 (sha256 ' + sha(OUT / 'base_open_fc01b7d7.json') + ')',
             about='Open storms, LABELS_OPEN_AUDIT Amendments 1-2 applied by proto/rank/learn1_key.py; sites flagged sudbury_20180302 are reported with and without.',
             storms=storms)
    (OUT / 'key_open.json').write_text(json.dumps(J, separators=(',', ':')))
    for name, L in (('changes.csv', changes), ('road_only.csv', road_only)):
        cols = sorted({k for x in L for k in x}, key=lambda k: ['id', 'storm', 'action'].index(k) if k in ('id', 'storm', 'action') else 9)
        with open(OUT / name, 'w', newline='') as f: w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(L)
    n_sites = sum(len(v['sites']) for v in storms.values()); n_off = sum(x['who'] == 'official' for v in storms.values() for x in v['sites'])
    n_flag = sum(bool(x['flag']) for v in storms.values() for x in v['sites'])
    agree = [x for x in changes if x['action'] in ('moved', 'road_only') and x['id'] in R1]
    same = sum(1 for x in agree if (R1[x['id']].get('lon') is None) == (R2[x['id']].get('lon') is None) and
               (R1[x['id']].get('lon') is None or np.hypot(*np.subtract(XY(R1[x['id']]['lon'], R1[x['id']]['lat']), XY(R2[x['id']]['lon'], R2[x['id']]['lat']))) <= 150))
    S = dict(base_storms=len(O), base_sites=sum(len(v['sites']) for v in O.values()), base_rows=len(rows), storms=len(storms), sites=n_sites, official_sites=n_off,
             crowd_sites=n_sites - n_off, flagged_sites=n_flag, sites_without_flagged=n_sites - n_flag,
             dropped=sum(x['action'] == 'dropped' for x in changes), moved=sum(x['action'] == 'moved' for x in changes), road_only=len(road_only),
             readers_rows=len(agree), readers_agree=same, readers_agree_share=round(same / len(agree), 3) if agree else None,
             hashes={f: sha(OUT / f) for f in ('base_open_fc01b7d7.json', 'base_readings_fc01b7d7.csv', 'reader1.json', 'reader2.json', 'key_open.json')})
    json.dump(S, open(OUT / 'summary.json', 'w'), indent=1); print(json.dumps(S, indent=1))


if __name__ == '__main__': main()
