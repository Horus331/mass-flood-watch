"""Put the collected past records on District 3 towns, streets and storms, mark the storms that must not be looked at yet, and count what the project did not have.
Offline. Reads docs/proto/datacol/*, docs/proto/events/*; writes docs/proto/datacol/placed/. Opens no model output and changes no label file."""
import json, os, re, csv, gzip, sys, collections, datetime as dt, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT); sys.path.insert(0, 'proto'); sys.path.insert(0, 'proto/datacol')
from flood_sources_log import towns, ROAD, scrub, reported
from scrub import ST
from shapely.geometry import Point, Polygon, LineString
from shapely.strtree import STRtree
from shapely import prepared
D = 'docs/proto/datacol'; OUT = f'{D}/placed'; os.makedirs(OUT, exist_ok=True); KX, KY = 82.3e3, 111.1e3                # metres per degree near 42.3 N
T = {n: [Polygon(r) for r in R if len(r) > 3] for n, R in towns().items()}
def town(lon, lat):
    p = Point(lon, lat)
    for n, P in T.items():
        if sum(q.contains(p) for q in P) % 2: return n
# streets
g = json.load(open('docs/graph_segments.json')); S = []; NAMES = collections.defaultdict(list)
def norm(s):
    s = re.sub(r'[^a-z0-9 ]', '', s.lower()); s = re.sub(r'\b(rte|rt|route|massachusetts route|ma|us|us route|state route)\s*(\d+)', r'route \2', s); s = re.sub(r'\b(interstate|i)\s*(\d+)', r'interstate \2', s)
    for a, b in (('st', 'street'), ('rd', 'road'), ('ave', 'avenue'), ('dr', 'drive'), ('ln', 'lane'), ('blvd', 'boulevard'), ('hwy', 'highway'), ('pkwy', 'parkway')): s = re.sub(rf'\b{a}$', b, s)
    return re.sub(r'\s+', ' ', s).strip()
for i, geo in enumerate(g['geo']):
    L = [];
    for part in (geo if isinstance(geo[0], list) else [geo]):
        x, y = part[0], part[1]; L.append((x / 1e5 * KX, y / 1e5 * KY))
        for k in range(2, len(part) - 1, 2): x += part[k]; y += part[k + 1]; L.append((x / 1e5 * KX, y / 1e5 * KY))
    S.append(LineString(L) if len(L) > 1 else Point(L[0])); n = g['props']['road'][i]
    if n: NAMES[g['props']['town'][i].upper(), norm(n)].append(i)
tree = STRtree(S)
def near_road(lon, lat, r=250):
    p = Point(lon * KX, lat * KY); c = [i for i in tree.query(p.buffer(r)) if S[i].distance(p) <= r]
    if not c: return '', None
    i = min(c, key=lambda i: (S[i].distance(p) + (0 if g['props']['road'][i] else 60))); return g['props']['road'][i], round(S[i].distance(p))
def box_road(w):
    # Groundsource draws a place as a small box. A street box is long and as long as the street; a 132 x 179 m box is only a map pin, which can be a village or town centre
    from shapely import wkt
    P = wkt.loads(w); P = Polygon([(x * KX, y * KY) for x, y in P.exterior.coords]) if P.geom_type == 'Polygon' else None
    if P is None: return ''
    q = list(P.minimum_rotated_rectangle.exterior.coords); a, b = sorted(float(np.hypot(q[i][0] - q[i + 1][0], q[i][1] - q[i + 1][1])) for i in (0, 1))
    if abs(a - 132) < 4 and abs(b - 179) < 4: return ''
    L = collections.Counter(); B = P.buffer(20)
    for i in tree.query(B):
        n = g['props']['road'][i]
        if n: L[n] += S[i].intersection(B).length
    if not L: return ''
    n, m = L.most_common(1)[0]; return n if m >= .6 * b and (len(L) < 2 or m >= 1.5 * L.most_common(2)[1][1]) else ''
def named_road(tn, road):
    c = NAMES.get((tn, norm(road)));
    if not c: return None
    ln = sum(g['props']['len'][i] for i in c); m = c[len(c) // 2]; q = S[m].interpolate(.5, normalized=True) if S[m].geom_type == 'LineString' else S[m]; return q.x / KX, q.y / KY, ln
# storms that may not be opened or tuned on
C = json.load(open('docs/proto/obs/catalog.json'))['events']; DEV = {'sep2023', 'aug2021'}; LOCK = {'aug2015', 'aug2018', 'aug2020', 'jul2018', 'oct2016'}; F = set(json.load(open('docs/proto/events/FROZEN_FINAL.json'))['storms']); d8 = lambda s: dt.date.fromisoformat(s[:10]); one = dt.timedelta(1)
W = [(d8(e['start']), d8(e['end']), 'development' if e['id'] in DEV else 'locked' if e['id'] in LOCK else 'held-out 23') for e in C]
ST_ = list(csv.DictReader(open('docs/proto/events/storms.csv'))); W += [(d8(s['start_utc']) - one, d8(s['end_utc']) + one, 'frozen final 38') for s in ST_ if s['id'] in F]; W += [(dt.date(2026, 12, 24), dt.date(2026, 12, 26), 'Dec 2026 live test'), (dt.date(2026, 12, 28), dt.date(2026, 12, 30), 'Dec 2026 live test')]
def role(d):
    r = {k for a, b, k in W if a <= d <= b}
    for k in ('locked', 'held-out 23', 'frozen final 38', 'Dec 2026 live test', 'development'):
        if k in r: return k
    return 'open'
RAIN = [(d8(r['start']), d8(r['end']), float(r['max_total_in'])) for r in csv.DictReader(open('docs/proto/events/rain_events.csv'))]
rain = lambda d: max([x for a, b, x in RAIN if a - one <= d <= b + one], default=0)
OLD = [r for r in csv.DictReader(gzip.open('docs/proto/events/reports.csv.gz', 'rt')) if r['lon'] and r['coord_quality'] in ('exact', 'point', 'approx', 'segment')]
OX = np.array([[float(r['lon']) * KX, float(r['lat']) * KY] for r in OLD]); OD = np.array([d8(r['t_utc']).toordinal() for r in OLD]); STORMD = [(d8(s['start_utc']) - one, d8(s['end_utc']) + one) for s in ST_] + [(a - one, b + one) for a, b, _ in W]          # the storm list and the catalogue
def novelty(lon, lat, d):
    q = np.hypot(*(OX - [lon * KX, lat * KY]).T) <= 150; return (bool(q.any()), bool((q & (abs(OD - d.toordinal()) <= 1)).any()))
rows = []
def add(src, d, tn, road, lon, lat, acc, ev, text, url, t=''):
    kp, kd = novelty(lon, lat, d) if lon and acc in ('street point', 'named road') else (None, None); rn = rain(d)
    rows.append(dict(source=src, date=d.isoformat(), time=t, town=tn, road=road or '', lon=round(lon, 5) if lon else '', lat=round(lat, 5) if lat else '', accuracy=acc, evidence=ev, rain_event_in=rn, storm_role=role(d), storm_known=any(a <= d <= b for a, b in STORMD), place_known='' if kp is None else kp, place_and_day_known='' if kd is None else kd, text=scrub(text)[:400], url=url))
# 1 news archive
V = f'{D}/groundsource/groundsource_d3_v1.csv.gz'
for r in csv.DictReader(gzip.open(V, 'rt')):
    a = float(r['area_km2']); lon, lat = float(r['lon']), float(r['lat']); tn = town(lon, lat)
    if not tn: continue
    d = d8(r['start_date']); rd = box_road(r['wkt']) if a < .1 else ''
    add('news archive (Groundsource)', d, tn, rd, lon, lat, 'street point' if rd else 'map pin' if a < .1 else 'neighbourhood' if a < 5 else 'town or larger', 'news story, read by a machine', f'area {a:.3f} km2; {r["start_date"]} to {r["end_date"]}', 'https://doi.org/10.5281/zenodo.18647054')
# second edition (Nov 2026): stricter, with place names, but no street in District 3. 'Ayamama' is a stream in Istanbul that the archive put in Oxford
N2 = f'{D}/groundsource/groundsource_d3_v2.csv.gz'
for r in csv.DictReader(gzip.open(N2, 'rt')) if os.path.exists(N2) else []:
    tn = town(float(r['lon']), float(r['lat']))
    if tn and 'Ayamama' not in r['english_location_name'] and r['location_type'] != 'ADMIN_AREA2':
        add('news archive, second edition', d8(r['flood_start_date']), tn, '', float(r['lon']), float(r['lat']), 'town or larger' if r['location_type'] == 'LOCALITY' else 'named place', 'news story, read by a machine', f"{r['english_location_name']}; {r['flood_start_date']} to {r['flood_end_date']}", 'https://doi.org/10.5281/zenodo.24553440')
# 2 weather service statements
MON = {m: i + 1 for i, m in enumerate('JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split())}; SEEN = set()
for f in sorted(os.listdir(f'{D}/nwstext')):
    if not f.startswith('sent_'): continue
    for r in csv.DictReader(gzip.open(f'{D}/nwstext/{f}', 'rt')):
        s = r['sentence']; m = re.search(r'(\w{3}) (\d+) (\d{4})$', r['issued_local'])
        if not m: continue
        try: d = dt.date(int(m[3]), MON[m[1].upper()], int(m[2]))
        except (KeyError, ValueError): continue
        q = s.title() if s.isupper() else s
        for tn in reported(s, T):
            hit = [(x, named_road(tn, x)) for x in dict.fromkeys(ROAD.findall(q))]; hit = [(x, y) for x, y in hit if y]
            for x, y in hit or [('', None)]:
                k = (d, tn, x)
                if k in SEEN: continue
                SEEN.add(k); add('NWS statement', d, tn, x, y[0] if y else None, y[1] if y else None, ('named road' if y[2] < 1500 else 'named long road') if y else 'town only', 'reported to the weather service', s, 'https://mesonet.agron.iastate.edu/wx/afos/', r['issued_local'][:11])
# 3 rain observers
for f in sorted(x for x in os.listdir(f'{D}/cocorahs') if x.startswith('cocorahs_')):
    for r in csv.DictReader(gzip.open(f'{D}/cocorahs/{f}', 'rt')):
        a = re.sub(r'(?i)^(no|none|no flooding occurred)$', 'none', r['flooding']).lower(); n = r['notes']; rn = float(r['rain_in']) if re.match(r'^[\d.]+$', r['rain_in']) else 0; w = bool(re.search(r'(?i)(road|street|route|rt|highway|driveway|underpass|intersection)[^.]{0,40}(flood|closed|under ?water|impass|wash)|(flood|under ?water|impass|washed out)[^.]{0,40}(road|street|route|highway|underpass|intersection)', n)) and not re.search(r'(?i)\bno (street |road |visible |significant |signs of )?flood', n)
        if a in ('', 'none') and not w and not (a == 'none' and rn >= 1): continue
        tn = town(float(r['lon']), float(r['lat']))
        if tn: add('rain observer (CoCoRaHS)', d8(r['date']), tn, '', float(r['lon']), float(r['lat']), 'observer surroundings', 'observer: road flooding in the notes' if w else f'observer: flooding {a}', f"{r['rain_in']} in. {n}", 'https://www.cocorahs.org/', r['time_local'])
# 4 insurance claims, by town, block group and day
if os.path.exists(f'{D}/fema/nfip_claims_v3_3counties.csv.gz'):
    K = collections.Counter()
    for r in csv.DictReader(gzip.open(f'{D}/fema/nfip_claims_v3_3counties.csv.gz', 'rt')):
        tn = re.sub(r',.*|\s+(TOWN|CITY) OF.*', '', r['nfipCommunityName'].upper()).strip(); tn = {'NORTHBOROUGH': 'NORTHBOROUGH', 'MARLBORO': 'MARLBOROUGH', 'WESTBORO': 'WESTBOROUGH', 'NORTHBORO': 'NORTHBOROUGH', 'SOUTHBORO': 'SOUTHBOROUGH', 'FOXBORO': 'FOXBOROUGH'}.get(tn, tn)
        if tn in T and r['causeOfDamage'] not in ('1', '3', '7', '8', '9'): K[r['dateOfLoss'][:10], tn, r['censusGeoid'], {'2': 'river or lake overflow', '4': 'rain or snowmelt pooling'}.get(r['causeOfDamage'], 'cause not given')] += 1     # tidal, erosion and landslide codes out
    for (d, tn, bg, cz), n in sorted(K.items()): add('FEMA flood insurance claim', d8(d), tn, '', None, None, 'census block group', 'a flooded building, paid or claimed', f'{n} claim(s), {cz}, block group {bg}', 'https://www.fema.gov/openfema-data-page/nfip-claims-v3')
# 5 rivers at the height where the NWS says a named road floods
p = f'{D}/riverroads/river_road_floods.csv'
if os.path.exists(p):
    for r in csv.DictReader(open(p)):
        y = named_road(r['town'], r['road']); add('river height at a named road', d8(r['start_utc']), r['town'], r['road'], y[0] if y else None, y[1] if y else None, 'named long road' if (y and y[2] >= 1500) else 'named road' if y else 'road not found', 'inferred from river height', f"{r['place']} | {r['start_utc']} to {r['end_utc']}, peak {r['peak_ft']} ft (floods from {r['threshold_ft']} ft), USGS {r['usgs']}", f"https://waterdata.usgs.gov/monitoring-location/{r['usgs']}/", r['start_utc'][11:])
# 6 railway
p = f'{D}/mbta/mbta_flood_alerts_all.csv.gz'
if os.path.exists(p):
    s6 = set()
    for r in csv.DictReader(gzip.open(p, 'rt')):
        t = (r.get('header_text.translation.text') or '') + ' ' + (r.get('description_text.translation.text') or ''); w = r.get('created_datetime') or r.get('active_period.start_datetime') or ''
        if not re.search('CR-(Worcester|Fitchburg|Franklin)', r['routes']) or not w[:4].startswith('20'): continue
        for tn in [n for n in T if re.search(r'(?<!to )(?<!from )\b' + n.title() + r'\b(?! Line)', t) and re.search(r'(?i)flood[^.]{0,60}' + n + '|' + n + r'[^.]{0,40}flood', t)]:
            if (w[:10], tn) not in s6: s6.add((w[:10], tn)); add('MBTA track flooding', d8(w), tn, '', None, None, 'rail line in town', 'reported by the railway', t, 'https://performancedata.mbta.com/', w[11:16])
# 7 weather app reports (mPING part of the US Flood Database, CC BY 4.0), 2012 to 2018; the phone's position, which may be beside the water, not in it
p = f'{D}/usfd/mPing_1030_csv.csv.gz'
for r in csv.DictReader(gzip.open(p, 'rt')) if os.path.exists(p) else []:
    st = 'Street' in r['description']; add('weather app (mPING)', d8(r['obtime']), r['town'], near_road(float(r['lon']), float(r['lat']))[0] if st else '', round(float(r['lon']), 3), round(float(r['lat']), 3), 'street point' if st else 'phone position', 'reported by a person on an app', r['description'], 'https://doi.org/10.5281/zenodo.7545697', r['obtime'][11:16])
rows.sort(key=lambda r: (r['date'], r['source'])); json.dump(None, open('/dev/null', 'w'))
TEST = ('held-out 23', 'frozen final 38', 'locked', 'Dec 2026 live test')          # kept in a file of their own: not to be opened for building or tuning
for fn, q in (('new_records.csv.gz', [r for r in rows if r['storm_role'] not in TEST]), ('TEST_STORMS_do_not_open.csv.gz', [r for r in rows if r['storm_role'] in TEST])):
    with gzip.open(f'{OUT}/{fn}', 'wt', newline='') as f: w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(q)
# counts
Z = {}
for s in dict.fromkeys(r['source'] for r in rows):
    q = [r for r in rows if r['source'] == s]; wet = [r for r in q if r['evidence'] != 'observer: flooding none']; dr = [r for r in wet if float(r['rain_event_in']) >= 1]
    Z[s] = dict(records=len(q), says_no_flood=len(q) - len(wet), first=q[0]['date'], last=max(r['date'] for r in q), towns=len({r['town'] for r in q}), on_a_street=sum(r['accuracy'] in ('street point', 'named road') for r in wet), on_a_rain_day=len(dr), accuracy=dict(collections.Counter(r['accuracy'] for r in wet)), roles=dict(collections.Counter(r['storm_role'] for r in wet)))
pl = [r for r in rows if r['accuracy'] in ('street point', 'named road') and r['evidence'] != 'inferred from river height' and float(r['rain_event_in']) >= 1]
def distinct(R):
    out = []
    for r in R:
        if not any(np.hypot((r['lon'] - x) * KX, (r['lat'] - y) * KY) < 150 for x, y in out): out.append((r['lon'], r['lat']))
    return len(out)
nd = sorted({r['date'] for r in rows if not r['storm_known'] and float(r['rain_event_in']) >= 1 and r['evidence'] not in ('observer: flooding none', 'inferred from river height') and r['accuracy'] != 'observer surroundings'}); gr = []
for d in map(d8, nd):
    if gr and (d - gr[-1][-1]).days <= 1: gr[-1].append(d)
    else: gr.append([d])
strong = {r['date'] for r in rows if r['source'] in ('FEMA flood insurance claim', 'NWS statement', 'MBTA track flooding', 'news archive, second edition')}; g2 = [x for x in gr if any(str(d) in strong for d in x)]
cz = collections.defaultdict(set)
for r in rows:
    if r['source'].startswith('FEMA') and not r['storm_known']: cz[r['date']].add(r['text'].split(', ')[1])
Z['TOTAL'] = dict(storms_new_since_2002_with_rain_pooling_claim=sum(any('rain or snowmelt pooling' in cz[str(d)] for d in x) for x in gr if x[0].year >= 2002), storms_new_since_2002_with_river_claim_only=sum(any('river or lake overflow' in cz[str(d)] for d in x) and not any('rain or snowmelt pooling' in cz[str(d)] for d in x) for x in gr if x[0].year >= 2002), storms_new_with_claim_or_agency_report=len(g2), storms_new_with_claim_or_agency_report_since_2002=sum(x[0].year >= 2002 for x in g2), storms_new_news_only=len(gr) - len(g2), street_places_new_by_role={k: distinct([r for r in pl if not r['place_known'] and r['storm_role'] == k]) for k in sorted({r['storm_role'] for r in pl})}, street_leads_in_test_storms=len({(r['town'], r['road']) for r in pl if not r['place_known'] and r['storm_role'] in TEST}), street_leads_open=len({(r['town'], r['road']) for r in pl if not r['place_known'] and r['storm_role'] not in TEST}), street_records_rain_day=len(pl), street_places=distinct(pl), street_places_never_seen=distinct([r for r in pl if not r['place_known']]), street_records_known_same_day=sum(bool(r['place_and_day_known']) for r in pl), storms_not_in_database=len(gr), storms_not_in_database_since_2002=sum(x[0].year >= 2002 for x in gr), new_storm_days=[str(x[0]) for x in gr][-80:])
json.dump(Z, open(f'{OUT}/summary.json', 'w'), indent=1); print(json.dumps(Z, indent=1))

# are the machine-read street points real? compare with random streets of the same towns
if '--check' in sys.argv:
    rg = np.random.default_rng(1); P = {(r['town'], r['road']): r for r in pl if r['source'].startswith('news')}.values(); BY = collections.defaultdict(list)
    for i, t in enumerate(g['props']['town']): BY[t.upper()].append(i)
    hit = np.mean([r['place_known'] for r in P]); ch = []
    for r in P:
        for i in rg.choice(BY[r['town']], 200): q = S[i].interpolate(.5, normalized=True) if S[i].geom_type == 'LineString' else S[i]; ch.append(bool((np.hypot(*(OX - [q.x, q.y]).T) <= 150).any()))
    print('street places', len(P), 'near an older report', round(hit, 3), 'random streets of the same towns', round(float(np.mean(ch)), 3))
# observers with at least one yes and one no to "Flooding?" outside the test storms: their daily rain is saved in full (c_cocorahs_rain.py), so earlier wet days can be counted
if '--stations' in sys.argv:
    Y = collections.defaultdict(set)
    for f in sorted(os.listdir(f'{D}/cocorahs')):
        if not re.match(r'cocorahs_\d{4}\.csv\.gz$', f): continue
        for r in csv.DictReader(gzip.open(f'{D}/cocorahs/{f}', 'rt')):
            if role(d8(r['date'])) in TEST: continue                              # answers on test-storm days are neither read nor used
            a = r['flooding'].strip().lower()
            if a and town(float(r['lon']), float(r['lat'])): Y[r['station']].add('no' if re.match(r'(no|none|no flooding occurred)$', a) else 'yes')
    ok = sorted(k for k, v in Y.items() if len(v) == 2); json.dump(ok, open(f'{D}/cocorahs/stations_yes_and_no.json', 'w')); print('stations with an answer', len(Y), 'with a yes and a no', len(ok))
