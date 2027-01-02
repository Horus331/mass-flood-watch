"""Live flood records for MassDOT District 3 from sources whose terms allow storing and research use (FLOOD_SOURCES1, 31 Dec 2026).
Runs from .github/workflows/flood_sources_log.yml and writes only under docs/proto/obs/flood_sources/:
    YYYY-MM.jsonl   one row per new record          raw/<source>/YYYY-MM.jsonl.gz   the item as it was received (names, house numbers and phones out)
    status.json     last good read of each source   seen.json                      ids already logged

source      what it shows                                                     terms (read 31 Dec 2026)
nws         Boston NWS warnings / statements that say a town HAS flooding      public domain (weather.gov/disclaimer; IEM text archive: public domain)
riverroad   a named road the NWS says floods at gauge height X, X reached      public domain (NWS impact statements, USGS gauge heights). INFERRED, not seen
mbta        track flooding alerts on the Worcester, Fitchburg, Franklin lines  MassDOT developer licence: use, reproduce, redistribute, credit MassDOT
cocorahs    rain observers' answer to "Flooding?" (none / minor / severe)      CC BY 4.0, credit CoCoRaHS. About the observer's surroundings, not one road
worcester   street-flooding calls to the City of Worcester, a day or two late     the city's page: may be freely distributed, credit the City of Worcester (read 1 Jan 2027)

None of these is an answer key: rows are kept apart from every label file and nothing here feeds the model or the site.
    python proto/flood_sources_log.py            poll once          python proto/flood_sources_log.py selftest
    FLOOD_NOW=2023-09-12T06:00+00:00 FLOOD_OUT=/tmp/x python proto/flood_sources_log.py     replay a past day (tests only)"""
import os, sys, re, json, gzip, io, csv, time, hashlib, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.environ.get('FLOOD_OUT') or os.path.join(ROOT, 'docs', 'proto', 'obs', 'flood_sources')
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; UTC = dt.timezone.utc
NOW = dt.datetime.fromisoformat(os.environ['FLOOD_NOW']).astimezone(UTC) if os.environ.get('FLOOD_NOW') else dt.datetime.now(UTC); Z = lambda t: t.astimezone(UTC).strftime('%Y-%m-%dT%H:%MZ')
# gauge, height ft, town, road, place: NWS impact statements read from api.water.noaa.gov on 31 Dec 2026
ROADS = [('01096500', 12, 'PEPPERELL', 'Route 119', 'near Route 111'), ('01096500', 16, 'GROTON', 'Fitchs Bridge Road', ''), ('01096500', 16, 'GROTON', 'Long Hill Road', ''), ('01096500', 16, 'GROTON', 'Route 225', ''),
         ('01103500', 6, 'MEDFIELD', 'Route 109', 'Medfield and Millis town line'), ('01103500', 7, 'MEDWAY', 'Shaw Street', ''), ('01103500', 7, 'MEDWAY', 'Charles River Road', ''), ('01103500', 7, 'MEDFIELD', 'Causeway Street', ''),
         ('01095375', 18.5, 'HOLDEN', 'River Road', 'near Harris Road'), ('01098530', 10, 'WAYLAND', 'Shore Drive', 'near Stonebridge Road'), ('01098530', 10, 'WAYLAND', 'Pelham Island Road', 'near Heards Pond'),
         ('01098530', 11, 'WAYLAND', 'River Road', ''), ('01098530', 11, 'WAYLAND', 'Route 20', 'at Route 27'), ('01098530', 12.5, 'WAYLAND', 'Old Sudbury Road', 'Route 27'),
         ('01096000', 8.5, 'TOWNSEND', 'Turnpike Road', ''), ('01096000', 8.5, 'TOWNSEND', 'Barker Hill Road', ''), ('01096000', 8.5, 'TOWNSEND', 'Squannacook Terrace', '')]
ST = r'(?:st|street|rd|road|ave|avenue|dr|drive|ln|lane|ct|court|cir|circle|way|blvd|ter|terrace|pl|place|hwy|highway|pike|park|pkwy|hill)'
ROAD = re.compile(r"\b((?:Route|Rte\.?|Interstate|I-)\s?\d+[A-Z]?|(?:[A-Z][a-z']+\s){1,3}(?:Street|St|Road|Rd|Avenue|Ave|Drive|Dr|Lane|Ln|Boulevard|Blvd|Parkway|Turnpike|Highway|Bridge))\b")


def scrub(s):
    s = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '[email]', s or ''); s = re.sub(r'\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b', '[phone]', s)
    s = re.sub(r'(?i)\b(?<!route )(?<!rt )(?<!rte )(?<!us )(?<!ma )(?<!i-)\d{1,5}[a-z]?(?:\s*-\s*\d{1,5})?\s+(?=(?:[NSEW]\.?\s+)?(?:[A-Z][\w\'.]+\s+){1,3}' + ST + r'\b)', '', s)
    s = re.sub(r'\b(?:Mr|Mrs|Ms|Dr|Officer|Sgt|Chief|Lt)\.?\s+[A-Z][a-z]+', '[name]', s); return re.sub(r'\s+', ' ', s).strip()


def http(url, **p):
    import requests
    for k in range(3):
        try:
            r = requests.get(url, params=p, headers=UA, timeout=60)
            if r.ok: return r
            if r.status_code in (401, 403, 404): break                      # a refusal is an answer: never retried or worked round
        except requests.RequestException: r = None
        time.sleep(4 * (k + 1))
    raise RuntimeError(f"{url.split('?')[0]} -> {r.status_code if r is not None else 'no answer'}")


def towns():
    import numpy as np
    B = json.load(open(os.path.join(ROOT, 'docs', 'major.json')))['origin']; OX, OY, Q = B
    D = json.load(open(os.path.join(ROOT, 'docs', 'data.json'))); names = {f['properties']['name'] for f in D['towns']['features'] if str(f['properties'].get('district')).split('.')[0] == '3'}; T = {}
    for t in json.load(open(os.path.join(ROOT, 'docs', 'towns.json')))['towns']:
        if t['n'] in names: T[t['n']] = [np.c_[np.cumsum(r[0::2]) / Q + OX, np.cumsum(r[1::2]) / Q + OY] for poly in t['p'] for r in poly]
    return T


def town_at(T, lon, lat):
    for n, rings in T.items():
        c = False
        for R in rings:
            x, y = R[:, 0], R[:, 1]; j = len(x) - 1
            for i in range(len(x)):
                if (y[i] > lat) != (y[j] > lat) and lon < (x[j] - x[i]) * (lat - y[i]) / (y[j] - y[i]) + x[i]: c = not c
                j = i
        if c: return n
    return None


SEEN_W = re.compile(r'(?i)\b(report(ed|s|ing)?\b(?! observed)|(is|are|was|were|has been|have been|being) (closed|impassable|flooded|washed out|under ?water|stranded|stuck)|street flooding (was|is|were) |overflowed its banks|rescue[sd]?|water rescues)\b')
WET = re.compile(r'(?i)flood|under ?water|impassable|washed out|washout|high water|submerged|stranded')
# sentences that name a town and water but report nothing: warnings lifted, river stage talk, standing advice, what a river WOULD do at some height
BOILER = re.compile(r'(?i)turn around|do not drive|never |please report|if you|most flood deaths|should |expected to begin|caution|cancell?ed|expire|affecting |alternate routes|flood ?waters inundate|will (be|become|remain|cause|result|begin)|gau?ge|flood stage|bankfull|at (stages?|\d+(\.\d+)?) (feet|ft|near)|receded|no longer|flooding has ended|in (minor|moderate|major) flood\b|(warning|advisory|statement) (for|has|remains)|for the [a-z ]+ river')
AWAY = re.compile(r'(?i)connecticut|\bct\b|hartford|new britain|rhode island|\bri\b|pawcatuck|new hampshire|\bnh\b|vermont')      # Berlin, Franklin, Hopkinton, Hudson and others exist there too
def reported(s, T):
    """The District 3 towns that this sentence says HAVE flooding (not may, not will, not a county)."""
    if not (30 < len(s) < 900 and WET.search(s) and SEEN_W.search(s)) or BOILER.search(s) or (AWAY.search(s) and not re.search(r'\bMA\b|Massachusetts', s, re.I)): return []
    q = s.title() if s.isupper() else s
    return [n for n in T if re.search(r'(?<!North )(?<!West )(?<!East )(?<!South )(?<!New )\b' + n.title() + r'\b(?! (Street|St|Road|Rd|Ave|Avenue|Dam|River|Brook)\b)(?![^.]{0,60}\bCount(y|ies)\b)', q) or (n.count(' ') and n.title() in q)]
def nws_rows(text, T):
    out = []
    for b in re.split(r'\x01|\n(?=\d{3}\s*\n[A-Z]{4}\d\d K)', text):
        h = re.search(r'\b([A-Z]{4}\d\d) KBOX (\d\d)(\d\d)(\d\d)', b)
        if not h: continue
        t = NOW.replace(hour=int(h[3]), minute=int(h[4]), second=0, microsecond=0)
        for d in range(0, 28):
            if (t - dt.timedelta(d)).day == int(h[2]): t -= dt.timedelta(d); break
        body = re.sub(r'\s+', ' ', b)
        for s in re.split(r'(?<=[a-z\)A-Z]\.)\s+|\.\.\.\s*(?=[A-Z])|\* ', body):
            tn = reported(s, T)
            for n in tn: out.append(dict(t=Z(t), town=n, road=' / '.join(dict.fromkeys(ROAD.findall(s)))[:120], text=scrub(s)[:500], evidence='reported to NWS', place='town' if not ROAD.search(s) else 'road name', url='https://mesonet.agron.iastate.edu/wx/afos/', product=h[1]))
    return out


def nws(T):
    R, raw = [], []
    for pil in ('FFWBOX', 'FFSBOX', 'FLWBOX', 'FLSBOX'):
        x = http('https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py', pil=pil, fmt='text', limit=60, sdate=(NOW - dt.timedelta(2)).strftime('%Y-%m-%d'), edate=(NOW + dt.timedelta(1)).strftime('%Y-%m-%d')).text
        a = nws_rows(x, T); R += a
        if a: raw.append(dict(pil=pil, text=scrub(x)[:60000]))
    return R, raw


def gauge_heights():
    """USGS_SWEEP1 (2 Jan 2027): 30 days of gage height (00065) at the ROADS gauges through the shared reader proto/usgs_api.py (OGC API;
    it falls back to the old WaterServices only until that is switched off on 22 Feb 2027).  {site: [(UTC datetime, ft), ...]}."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import usgs_api as U
    G, used = U.iv(sites=sorted({r[0] for r in ROADS}), start=NOW - dt.timedelta(30), end=NOW, params=('00065',), meta=False)
    print('usgs via usgs_api:', used, len(G), 'gauges')
    return {c: [(dt.datetime.fromisoformat(t).astimezone(UTC), float(v)) for t, v in (g.get('series') or {}).get('00065', [])] for c, g in G.items()}


def riverroad(T):
    H = gauge_heights()
    H = {c: h for c, h in H.items() if h}
    if not H: raise RuntimeError('no gauge answered')
    return river_rows(H), [dict(site=c, latest=[Z(max(h)[0]), max(h)[1]], highest_30d=max(x for _, x in h)) for c, h in H.items() if any(r[0] == c and max(x for _, x in h) >= r[1] for r in ROADS)]


def _riverroad_direct_heights():   # USGS_SWEEP1: the pre-sweep read, kept only for the equivalence check (python proto/flood_sources_log.py usgscheck)
    H = {}                                                                # the old waterservices.usgs.gov is switched off in the first quarter of 2027: new service first
    for c in sorted({r[0] for r in ROADS}):
        try:
            j = http('https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items', f='json', monitoring_location_id='USGS-' + c, parameter_code='00065', time=f"{Z(NOW - dt.timedelta(30)).replace('Z', ':00Z')}/{Z(NOW).replace('Z', ':00Z')}", limit=10000, skipGeometry='true').json()
            H[c] = [(dt.datetime.fromisoformat(f['properties']['time']).astimezone(UTC), float(f['properties']['value'])) for f in j['features'] if f['properties'].get('value') not in (None, '') and float(f['properties']['value']) > -900]
        except (RuntimeError, KeyError, ValueError) as e: print('usgs', c, str(e)[:120])
        time.sleep(.3)
    if not any(H.values()):
        j = http('https://waterservices.usgs.gov/nwis/iv/', format='json', sites=','.join(sorted({r[0] for r in ROADS})), parameterCd='00065', startDT=Z(NOW - dt.timedelta(30)), endDT=Z(NOW)).json()
        for t in j['value']['timeSeries']: H.setdefault(t['sourceInfo']['siteCode'][0]['value'], []).extend((dt.datetime.fromisoformat(p['dateTime']).astimezone(UTC), float(p['value'])) for v in t['values'] for p in v['value'] if float(p['value']) > -900)
    return {c: h for c, h in H.items() if h}


def river_rows(H):
    """One row per road and high-water spell (30 days read; spells less than 12 h apart are one). `last` and `peak_ft` are as of the moment of logging."""
    out = []
    for g, th, town, road, place in ROADS:
        h = sorted(H.get(g, [])); sp = []
        for t, x in h:
            if x < th: continue
            if sp and t - sp[-1][1] <= dt.timedelta(hours=12): sp[-1][1] = t; sp[-1][2] = max(sp[-1][2], x)
            else: sp.append([t, t, x])
        for a, b, pk in sp:
            if a == h[0][0]: continue                                    # already high when the 30 days begin: logged when it started
            out.append(dict(t=Z(a), last=Z(b), town=town, road=road, place='road name', at=place, text=f'USGS {g} at or above {th} ft; NWS says this road floods from there', peak_ft=pk, evidence='inferred from river height', url=f'https://waterdata.usgs.gov/monitoring-location/{g}/', key=f'{g}|{road}|{a:%Y-%m-%d}'))
    return out


def mbta(T):
    j = http('https://api-v3.mbta.com/alerts', **{'filter[route]': 'CR-Worcester,CR-Fitchburg,CR-Franklin'}).json(); R, raw = [], []
    for a in j['data']:
        A = a['attributes']; t = ' '.join(filter(None, (A.get('header'), A.get('description'))))
        if not re.search(r'(?i)flood|washout|washed out|high water|water on the track', t): continue
        R.append(dict(t=Z(dt.datetime.fromisoformat(A['created_at'])), town=' / '.join(n for n in T if re.search(r'\b' + n.title() + r'\b', t)), road='', text=scrub(t)[:500], place='rail line', evidence='reported by MBTA', url='https://www.mbta.com/alerts/commuter-rail', key=a['id'])); raw.append(json.loads(scrub(json.dumps(a))))
    return R, raw


def coco_rows(text, T, kind):
    rd = csv.reader(io.StringIO(re.sub(r'\n\s*\n', '\n', text)), skipinitialspace=True); H = next(rd, []); R, raw = [], []
    for v in rd:
        if len(v) < 10: continue
        if len(v) > len(H): v = v[:len(H) - 1] + [', '.join(v[len(H) - 1:])]
        d = dict(zip(H, v)); f = (d.get('Flooding') or '').strip(); n = d.get('Notes') or ''
        if not f and not re.search(r'(?i)flood|washed out|road closed|under ?water|impassable', n): continue
        tn = town_at(T, float(d['Longitude']), float(d['Latitude']))
        if not tn: continue
        a = re.sub(r'(?i)^(no|none|no flooding occurred)$', 'none', f).lower() or 'not answered'
        loc = dt.datetime.strptime(d['ObservationDate'] + ' ' + d['ObservationTime'], '%Y-%m-%d %I:%M %p')
        if a == 'none' and float(d['TotalPrecipAmt'] or 0 if d['TotalPrecipAmt'] not in ('NA', 'T') else 0) < 1.0 and not re.search(r'(?i)flood', n): continue     # a "no" says something only after real rain
        R.append(dict(t=loc.strftime('%Y-%m-%dT%H:%M local'), town=tn, road=' / '.join(dict.fromkeys(ROAD.findall(n)))[:120], lat=round(float(d['Latitude']), 3), lon=round(float(d['Longitude']), 3), answer=a, rain_in=d['TotalPrecipAmt'], text=scrub(n)[:500], place='observer (surroundings)', evidence='observer', url='https://www.cocorahs.org/', key=f"{kind}|{d['StationNumber']}|{d['ObservationDate']}|{a}"))
        raw.append({k: x[:6 if k == 'Latitude' else 7] if k in ('Latitude', 'Longitude') else scrub(x) for k, x in d.items() if k not in ('EntryDateTime',)})   # about 100 m: a gauge stands in someone's garden
    return R, raw


def cocorahs(T):
    s, e = NOW - dt.timedelta(3), NOW + dt.timedelta(1); R, raw = [], []
    for k in ('Daily', 'SigWx'):
        x = http('https://data.cocorahs.org/export/exportreports.aspx', ReportType=k, dtf=1, Format='CSV', State='MA', ReportDateType='reportdate', StartDate=f'{s.month}/{s.day}/{s.year}', EndDate=f'{e.month}/{e.day}/{e.year}', TimesInGMT='False', responsefields='all').text
        if 'StationNumber' not in x[:600]: raise RuntimeError('cocorahs answered without its table')
        a, b = coco_rows(x, T, k); R += a; raw += b; time.sleep(1)
    return R, raw


CALLS = {'Flooding Condition on Street': 'street flooded', 'Catch Basin Not Taking Water': 'drain not taking water', 'Manhole Full of Water/Water Coming out of Manhole': 'water out of a manhole', 'Washout On Street': 'street washed out'}
def call_rows(items):
    """Calls about a street only (none about a home); the source, closing notes and exact point stay out. About 100 m: a call can sit on someone's door."""
    out = []
    for a in items:
        st = re.sub(r'^\s*\d+[A-Za-z]?\s+', '', a.get('Street') or '').strip().title(); d, h = str(a['Date_Logged'])[:10], str(a.get('Time_Logged') or '')[:5]
        if a['Request_Type'] in CALLS and d >= '2027-01-01': out.append(dict(t=f'{d}T{h or "12:00"} local', town='WORCESTER', road=st, cross=(a.get('Intersecting_at') or '').strip().title(), text=CALLS[a['Request_Type']], evidence='called in to the city', place='road name', key=str(a['Service_Request_ID']), url='https://opendata.worcesterma.gov', credit='City of Worcester, MA'))
    return out


def worcester(T):
    w = "Request_Type IN (" + ','.join(f"'{t}'" for t in CALLS) + f") AND Date_Logged >= DATE '{max(NOW - dt.timedelta(30), dt.datetime(2027, 1, 1, tzinfo=UTC)):%Y-%m-%d}'"
    j = http('https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services/CsrsWorkOrders_TEST/FeatureServer/0/query', f='json', where=w, outFields='Service_Request_ID,Date_Logged,Time_Logged,Street,Intersecting_at,Request_Type', orderByFields='ObjectId DESC', resultRecordCount=1000, returnGeometry='false').json()
    if 'features' not in j: raise RuntimeError('worcester: ' + str(j.get('error'))[:150])
    R = call_rows([f['attributes'] for f in j['features']]); return R, [{k: v for k, v in r.items() if k != 'url'} for r in R]


EVERY = dict(nws=0, riverroad=0, mbta=0, cocorahs=3, worcester=6)                 # hours between reads (observers report once a day)
def poll():
    os.makedirs(OUT, exist_ok=True); T = towns(); assert len(T) >= 70, len(T)
    P = lambda f: os.path.join(OUT, f); L = lambda f: json.load(open(P(f))) if os.path.exists(P(f)) else {}
    seen, st, n = L('seen.json'), L('status.json'), 0; before = json.dumps(st, sort_keys=True)
    for name, fn in (('nws', nws), ('riverroad', riverroad), ('mbta', mbta), ('cocorahs', cocorahs), ('worcester', worcester)):
        s = st.setdefault(name, {}); lo = s.get('last_ok')
        if EVERY[name] and lo and NOW - dt.datetime.strptime(lo, '%Y-%m-%dT%H:%MZ').replace(tzinfo=UTC) < dt.timedelta(hours=EVERY[name]): continue
        try: rows, raw = fn(T)
        except Exception as e: s['failing_since'] = s.get('failing_since') or Z(NOW); s['error'] = str(e)[:200]; print(name, 'FAILED', e); continue
        s.pop('failing_since', None); s.pop('error', None); s['last_ok'] = Z(NOW); new = 0
        with open(P(f'{NOW:%Y-%m}.jsonl'), 'a') as f:
            for r in rows:
                k = name + '|' + (r.pop('key', None) or hashlib.sha1((r['t'] + r['town'] + r['text']).encode()).hexdigest()[:16])
                if k in seen: continue
                seen[k] = Z(NOW); new += 1; f.write(json.dumps(dict(logged=Z(NOW), source=name, **r)) + '\n')
        if new:
            os.makedirs(P(f'raw/{name}'), exist_ok=True)
            with gzip.open(P(f'raw/{name}/{NOW:%Y-%m}.jsonl.gz'), 'at') as f: f.write(json.dumps(dict(at=Z(NOW), items=raw)) + '\n')
            s['last_new'] = Z(NOW); s['total'] = s.get('total', 0) + new
        n += new; print(name, 'ok', 'rows', len(rows), 'new', new)
    old = json.loads(before); hb = max((v.get('last_ok', '') for v in old.values()), default='')
    if n or not hb or hb < Z(NOW - dt.timedelta(hours=6)) or any(('error' in st[k]) != ('error' in old.get(k, {})) for k in st):      # quiet polls commit nothing
        json.dump(seen, open(P('seen.json'), 'w')); json.dump(st, open(P('status.json'), 'w'), indent=1)
    if os.path.exists(P(f'{NOW:%Y-%m}.jsonl')) and not os.path.getsize(P(f'{NOW:%Y-%m}.jsonl')): os.remove(P(f'{NOW:%Y-%m}.jsonl'))
    print('new', n)


def selftest():
    T = towns(); assert town_at(T, -71.80, 42.27) == 'WORCESTER' and town_at(T, -71.06, 42.36) is None
    x = '\x01\n123 \nWGUS51 KBOX %s2322\nFFWBOX\n* At 722 PM EDT, emergency management reported heavy rain in Leominster, with Main Street flooded and impassable. Please report observed flooding to police. Worcester County was reported flooded in spots.\n' % NOW.strftime('%d')
    r = nws_rows(x, T); assert [a['town'] for a in r] == ['LEOMINSTER'] and r[0]['road'] == 'Main Street', r
    for no in ('Floodwaters inundate a portion of Route 119 in Pepperell, and roads are flooded.', 'The Flood Warning for the Assabet River At Maynard has been cancelled, flooding was reported.', 'Flooding was reported in Franklin and Hampshire Counties this afternoon by spotters.', 'SIGNIFICANT URBAN FLOODING HAS BEEN REPORTED IN BERLIN AND WEST HARTFORD WHERE CARS WERE STRANDED.'): assert not reported(no, T), no
    for yes, n in (('A trained spotter reported that the portion of Route 9 was flooded up to one foot in Natick.', 'NATICK'), ('Reports of several roads in Worcester are closed due to flooding.', 'WORCESTER')): assert reported(yes, T) == [n], yes
    h = {'01098530': [(NOW - dt.timedelta(hours=3), 9.9), (NOW - dt.timedelta(hours=2), 10.4), (NOW, 9.8)]}; r = river_rows(h); assert {a['road'] for a in r} == {'Shore Drive', 'Pelham Island Road'} and r[0]['t'] == Z(NOW - dt.timedelta(hours=2)), r
    hd = 'ObservationDate,ObservationTime,StationNumber,StationName,Latitude,Longitude,TotalPrecipAmt,A,B,C,Flooding,Notes\n\n'
    r, w = coco_rows(hd + '2026-12-28, 07:00 AM, MA-WR-1, X, 42.27, -71.80, 2.10, , , , Minor, 95 Park Avenue flooded, call 508-555-1212\n2026-12-28, 07:00 AM, MA-WR-2, X, 42.27, -71.80, 0.20, , , , No, \n2026-12-28, 07:00 AM, MA-WR-3, X, 42.27, -71.80, 2.0, , , , No flooding occurred, \n', T, 'Daily')
    assert [a['answer'] for a in r] == ['minor', 'none'] and '95' not in r[0]['text'] and '508' not in json.dumps(w) and r[0]['road'] == 'Park Avenue', r
    q = dict(Date_Logged='2027-07-10', Time_Logged='13:37:00', Street='12 PARK AVE', Intersecting_at=None, Request_Type='Flooding Condition on Street', Service_Request_ID=5); r = call_rows([q, dict(q, Request_Type='Water Flooding On Property'), dict(q, Date_Logged='2026-12-28')])
    assert len(r) == 1 and r[0]['road'] == 'Park Ave' and r[0]['t'] == '2027-07-10T13:37 local', r
    print('flood_sources_log selftest ok')


def usgscheck():
    """USGS_SWEEP1 check: the same 30 days of gage height read the old way (direct) and through usgs_api.py must agree per gauge
    (same latest value and time, same highest value, point counts within 2 %).  Exits 1 on any difference."""
    A, B = _riverroad_direct_heights(), {c: h for c, h in gauge_heights().items() if h}; bad = 0
    for c in sorted(set(A) | set(B)):
        a, b = sorted(A.get(c, [])), sorted(B.get(c, []))
        ok = bool(a) and bool(b) and a[-1] == b[-1] and max(x for _, x in a) == max(x for _, x in b) and abs(len(a) - len(b)) <= 0.02 * max(len(a), 1)
        bad += not ok
        print(c, 'direct', len(a), a[-1] if a else None, max((x for _, x in a), default=None), '| usgs_api', len(b), b[-1] if b else None, max((x for _, x in b), default=None), 'OK' if ok else 'DIFF')
    print('gauges', len(set(A) | set(B)), 'differ', bad); sys.exit(1 if bad else 0)


if __name__ == '__main__': selftest() if sys.argv[1:] == ['selftest'] else usgscheck() if sys.argv[1:] == ['usgscheck'] else poll()
