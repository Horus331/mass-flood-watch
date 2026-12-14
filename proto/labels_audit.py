"""Data reassessment, 14 Dec 2026 (Mo: "every single piece of information that we haven't implemented yet ... implement it").

Builds opt-in label files for the scored storms from every flood report the project holds but the headline labels do not use:
    proto/data/audit_<storm>.csv     official and written records: NOAA Storm Events, NWS LSR, news / town records, MEMA DR-4780
                                     town records, Worcester public-records 311 street-flooding calls (source tagged on every row)
    proto/data/audit311_<storm>.csv  SeeClickFix 311 and MassDOT water-surface crashes (lower evidence: a report of water, not a closure)
and a per-source accounting docs/proto/audit/DATA_REASSESS.json / .md (rows received, used before, added now, dropped and why).

Placement (no geocoder; the road graph docs/graph_segments.json only):
    exact / approx rows from the event database keep their coordinates;
    town-only rows: road names read from the row's road field and quote, matched to named roads of the same town in the graph;
        two roads that meet within 40 m -> the meeting point ('intersection'); one road whose named length in the town is <= 800 m
        -> its middle vertex ('short road'); anything else stays unplaced with the reason.
Rows within 30 m of an existing label of the same storm are duplicates (not added). New rows within 30 m of each other are merged.
FROZEN_FINAL storms are not catalogue storms and get no file; their reports stay in the event database as test labels only.

score_v2.py reads these only with SCORE_AUDIT=1 (audit_) or SCORE_AUDIT=2 (audit_ + audit311_); default scoring is unchanged.
    python proto/labels_audit.py [--events /mnt/project-files/mass-flood-watch/events]
"""
import argparse, collections, csv, gzip, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import score_v2 as SV

LABELS = os.path.join(HERE, 'data'); OUTDOC = os.path.join(ROOT, 'docs', 'proto', 'audit')
STORMS = list(SV.HELDOUT) + list(SV.NEW16) + list(SV.DEV)
MATCH_M, X_M, SHORT_M = 30.0, 40.0, 800.0

ABBR = {'st': 'street', 'str': 'street', 'rd': 'road', 'ave': 'avenue', 'av': 'avenue', 'dr': 'drive', 'ln': 'lane', 'rte': 'route', 'rt': 'route',
        'hwy': 'highway', 'pkwy': 'parkway', 'ct': 'court', 'pl': 'place', 'blvd': 'boulevard', 'ter': 'terrace', 'terr': 'terrace', 'cir': 'circle',
        'tpke': 'turnpike', 'tr': 'trail', 'trl': 'trail', 'sq': 'square', 'n': 'north', 's': 'south', 'e': 'east', 'w': 'west', 'mt': 'mount'}
GENERIC = {'street', 'road', 'avenue', 'drive', 'lane', 'route', 'highway', 'way', 'court', 'place', 'main street'}


def norm(s):
    s = re.sub(r"[^a-z0-9 ]", ' ', (s or '').lower().replace("'", ''))
    return ' '.join(ABBR.get(w, w) for w in s.split())


def xy(lon, lat):      # local metres (equirectangular around 42.3 N), enough for 30-800 m tests
    return lon * 111320.0 * math.cos(math.radians(42.3)), lat * 110574.0


class Roads:
    def __init__(self):
        S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); P = S['props']
        self.by_town = collections.defaultdict(lambda: collections.defaultdict(list))     # town -> name -> [(seg, [(x, y, lon, lat)])]
        self.length = collections.defaultdict(float)
        for i, (g, road, town) in enumerate(zip(S['geo'], P['road'], P['town'])):
            if not road: continue
            pts = [(*xy(v[0] / 1e5, v[1] / 1e5), v[0] / 1e5, v[1] / 1e5) for v in g]
            t = town.upper(); n = norm(road)
            self.by_town[t][n].append((i, pts)); self.length[(t, n)] += float(P['len'][i])

    def names_in(self, town, text):
        T = self.by_town.get((town or '').upper()); t = ' ' + norm(text) + ' '
        if not T: return []
        found = [n for n in T if n not in GENERIC and len(n) > 4 and f' {n} ' in t]
        return [n for n in found if not any(n != m and f' {n} ' in f' {m} ' for m in found)]     # drop names inside longer found names

    def place(self, town, names):
        T = self.by_town[(town or '').upper()]
        if len(names) >= 2:
            best = None
            for a in range(len(names)):
                for b in range(a + 1, len(names)):
                    A = [p for _, pts in T[names[a]] for p in pts]; B = [p for _, pts in T[names[b]] for p in pts]
                    for p in A:
                        for q in B:
                            d = math.hypot(p[0] - q[0], p[1] - q[1])
                            if best is None or d < best[0]: best = (d, (p[2] + q[2]) / 2, (p[3] + q[3]) / 2, f'{names[a]} x {names[b]}')
            if best and best[0] <= X_M: return best[1], best[2], 'intersection', best[3]
        for n in names:
            if self.length[((town or '').upper(), n)] <= SHORT_M:
                pts = [p for _, ps in T[n] for p in ps]; cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
                m = min(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2); return m[2], m[3], 'short road', n
        return None


def catalogue_map(events):
    M = collections.defaultdict(set)
    for r in csv.DictReader(open(os.path.join(events, 'storms.csv'))):
        for c in (r['in_catalogue'] or '').split(): M[c].add(r['id'])
    return M


def existing(storm):
    out = []
    for f in SV.label_files(storm):
        for r in csv.DictReader(open(f)):
            try: out.append(xy(float(r['lon']), float(r['lat'])))
            except (TypeError, ValueError, KeyError): pass
    for pat in ('crashwater_', 'scf_', 'crowd_'):        # earlier opt-in label sources: count as already used
        f = os.path.join(LABELS, f'{pat}{storm}.csv')
        if os.path.exists(f):
            for r in csv.DictReader(open(f)):
                try: out.append(xy(float(r['lon']), float(r['lat'])))
                except (TypeError, ValueError, KeyError): pass
    return out


def src_group(s):
    s = s or ''
    if 'SeeClickFix' in s or 'crash' in s.lower(): return 'low'
    return 'official'


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--events', default='/mnt/project-files/mass-flood-watch/events'); a = ap.parse_args()
    E = a.events; R = Roads(); CAT = catalogue_map(E)
    rows = []          # (ev_storm, source, town, road_field, text, lon, lat, coord, url, t)
    for r in csv.DictReader(open(os.path.join(E, 'sites.csv'))):
        rows.append(dict(ev=r['storm'], source=r['sources'] or r['how'], town=r['town'], road=r['road'], text=r['quote'] or '', lon=r['lon'], lat=r['lat'],
                         coord=r['coord_quality'], url=r['url'], t=r['t_utc'], kind=r['kind'], how=r['how']))
    pr = os.path.join(E, 'reports_plus_worcester_prr.csv.gz')
    if os.path.exists(pr):                                       # Worcester PRR W099082 rows placed by the records thread (14 Dec)
        for r in csv.DictReader(gzip.open(pr, 'rt')):
            if r['source'].startswith('Worcester PRR'):
                rows.append(dict(ev=r['storm'], source=r['source'], town=r['town'], road=r['text'].split(':')[0], text=r['text'], lon=r['lon'], lat=r['lat'],
                                 coord=r['coord_quality'], url=r['url'], t=r['t_utc'], kind=r['kind'], how='Worcester PRR placed'))
    wa = os.path.join(E, 'raw', 'worcester_prr_W099082', 'assessed_311.csv'); placed_w = {norm(x['road']) for x in rows if x['source'].startswith('Worcester PRR')}
    if os.path.exists(wa):                                       # the calls that thread could not place: try cross streets in the text
        for r in csv.DictReader(open(wa)):
            if r['kind'] not in ('street_flood', 'washout') or norm(r['street']) in placed_w: continue
            rows.append(dict(ev='ev20210818' if r['storm'] == 'aug' else 'ev20210901', source='Worcester PRR W099082 (unplaced call)', town='WORCESTER',
                             road=r['street'], text=f"{r['street']} {r['description']}", lon='', lat='', coord='town', url='', t=r['intake_local'],
                             kind='city_311_' + r['kind'], how='Worcester PRR unplaced'))
    me = os.path.join(E, 'raw', 'mema_dr4780_wpi_response', 'mema_dr4780_sites_2026-12-04.csv')
    if os.path.exists(me):
        for r in csv.DictReader(open(me)):
            if r['in_district3_model_area'] != 'yes': continue
            rows.append(dict(ev='ev20230909', source='MEMA DR-4780 (' + r['source'] + ')', town=r['town'], road=r['location'],
                             text=f"{r['location']} {r['description']}", lon=r['lat'] and r['lon'], lat=r['lat'], coord='exact' if r['lat'] else 'town',
                             url='', t='2023-09-11', kind=r['damage_type'], how='MEMA records'))
    ACC = collections.defaultdict(collections.Counter); OUT = {}
    ev2cat = collections.defaultdict(list)
    for c, evs in CAT.items():
        if c in STORMS:
            for e in evs: ev2cat[e].append(c)
    for r in rows:
        key = r['source'].split(' (')[0] if r['source'].startswith(('MEMA', 'Worcester')) else (r['source'] or '?').split(',')[0].split('/')[0].strip()
        A = ACC[key]; A['received'] += 1
        cats = ev2cat.get(r['ev'])
        if not cats: A['not a scored storm (kept in event DB)'] += 1; continue
        A['in a scored storm'] += 1
        lon = lat = None; how = 'given'
        try: lon, lat = float(r['lon']), float(r['lat'])
        except (TypeError, ValueError): pass
        if lon is not None and r['coord'] == 'approx' and 'centre vertex' in (r.get('how') or ''):
            L = R.length.get(((r['town'] or '').upper(), norm(r['road'])))      # event DB put it at the middle of the named road
            if not L or L > SHORT_M: A['dropped: only placed at the middle of a long road'] += 1; continue
        if lon is None or r['coord'] == 'town':
            names = R.names_in(r['town'], r['text']) or R.names_in(r['town'], r['road'])
            if not names: A['dropped: no road name in the report'] += 1; continue
            P = R.place(r['town'], names)
            if not P: A['dropped: one long road, no cross street'] += 1; continue
            lon, lat, how, _ = P; A[f'placed now ({how})'] += 1
        for c in cats:
            OUT.setdefault(c, []).append(dict(r, lon=lon, lat=lat, placed=how, key=key))
    written = {}; per_storm = {}
    for c in STORMS:
        ex = existing(c); kept = {'official': [], 'low': []}; dup = 0
        for r in sorted(OUT.get(c, []), key=lambda r: src_group(r['source']) != 'official'):
            p = xy(r['lon'], r['lat'])
            if any(math.hypot(p[0] - q[0], p[1] - q[1]) <= MATCH_M for q in ex): ACC[r['key']]['already a label (within 30 m)'] += 1; dup += 1; continue
            allk = kept['official'] + kept['low']
            if any(math.hypot(p[0] - xy(k['lon'], k['lat'])[0], p[1] - xy(k['lon'], k['lat'])[1]) <= MATCH_M for k in allk): ACC[r['key']]['merged with another new row'] += 1; continue
            kept[src_group(r['source'])].append(r); ACC[r['key']]['added as new label row'] += 1
        per_storm[c] = dict(heldout=c in SV.HELDOUT + SV.NEW16, official=len(kept['official']), low=len(kept['low']), duplicates=dup)
        for grp, pre in (('official', 'audit'), ('low', 'audit311')):
            f = os.path.join(LABELS, f'{pre}_{c}.csv')
            if not kept[grp]:
                if os.path.exists(f): os.remove(f)      # our own generated file only
                continue
            with open(f, 'w', newline='') as h:
                w = csv.writer(h); w.writerow(['id', 'name', 'road', 'town', 'type', 'time_local', 'time_quality', 'lon', 'lat', 'coord_quality', 'source_url', 'quote', 'source'])
                for i, r in enumerate(kept[grp], 1):
                    cq = 'exact' if (r['placed'] == 'given' and r['coord'] == 'exact') else 'approx'
                    w.writerow([f'{pre.upper()}-{c}-{i:03d}', (r['road'] or '')[:80], r['road'], r['town'].title(), r['kind'] or 'flooded', r['t'], 'report',
                                f"{r['lon']:.6f}", f"{r['lat']:.6f}", cq, r['url'], ('city 311 call (text kept off the public repo; events/raw/worcester_prr_W099082)' if r['source'].startswith('Worcester PRR') else (r['text'] or '')[:200].replace('\n', ' ')), f"audit2026: {r['source']} [{r['placed']}]"])
            written[f] = len(kept[grp])
    os.makedirs(OUTDOC, exist_ok=True)
    J = dict(built='2026-12-14', sources={k: dict(v) for k, v in sorted(ACC.items())}, storms=per_storm, files={os.path.relpath(k, ROOT): v for k, v in written.items()})
    json.dump(J, open(os.path.join(OUTDOC, 'DATA_REASSESS.json'), 'w'), indent=1)
    print(json.dumps(J['sources'], indent=1)); print(json.dumps(per_storm, indent=0))


if __name__ == '__main__':
    main()
