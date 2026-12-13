"""District 3 flood-event database (docs/proto/events/README.md): every recorded rain event, flooded road and road closure we can find in
public data, any year and any season, linked into storm events.

Network side (GitHub Actions, .github/workflows/events_db.yml; the sandbox proxy blocks these hosts).  Each mode writes small CSV / JSON
(gzipped when large) under docs/proto/obs/events/raw/:

  lsr        IEM archive of NWS Local Storm Reports, Massachusetts, 2004-today (IEM has no MA LSRs before 2004): flood / flash flood /
             heavy rain types, plus any other type whose remark mentions water on a road
  se         NOAA NCEI Storm Events, Massachusetts, 1996-today: Flood / Flash Flood / Heavy Rain rows (full narratives), plus any other
             type whose narrative mentions flooded / closed roads
  nfip       OpenFEMA NFIP flood-insurance claims (FimaNfipClaims), Worcester / Middlesex / Norfolk counties, all years: date of loss and
             the 0.1 deg point FEMA publishes (event discovery; tract-level, not road-level)
  femadecl   OpenFEMA disaster declarations for Massachusetts (flood / storm incident types): named events and dates
  crash_old  MassDOT crash portal, road surface 'Water (standing, moving)', District 3 + 10 km, years before 2018 (2018-2026 already in
             docs/proto/obs/round2/)
  scf_old    SeeClickFix flooding-type issues, District 3 box, 2008-2017 (2018-2026 already in docs/proto/obs/round3/scf_flood_d3.csv)
  acis       daily precipitation (RCC ACIS: COOP, CoCoRaHS, ASOS, GHCN-D) for every station in Worcester, Middlesex and Norfolk counties,
             1990-today, days >= 0.10 in -> station table + daily values (rain-event totals)
  wx1box     every WX1BOX SKYWARN storm-report compilation PDF (reports_<M>_<D>_<YY>.pdf) on wx1box.org -> text

    python proto/events_db.py fetch <mode>
    python proto/events_db.py build          # offline: raw files -> docs/proto/events/ (rain_events.csv, sites.csv, storms.json, ...)

Locked storms (PROTOCOL.md section 2: aug2015, aug2018, aug2020, jul2018, oct2016): raw statewide files are stored like the existing
catalogue files, but `build` drops every report inside a locked storm's window before anything is written or counted, and a locked
storm never enters the database, the counts or the frozen final set.
"""
import os, sys, re, io, csv, gzip, json, time, subprocess, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, 'docs', 'proto', 'obs', 'events', 'raw')
UA = {'User-Agent': 'mass-flood-watch research (github.com/Horus331/mass-flood-watch)'}
COUNTIES = {'25027': 'Worcester', '25017': 'Middlesex', '25021': 'Norfolk'}
LL_BOX = (-72.35, 41.95, -71.15, 42.82)              # District 3 (73 towns) + ~10 km, lon0 lat0 lon1 lat1
WATER_RE = re.compile(r'flood|washed out|washout|wash out|water (over|on|across|covering) (the )?(road|street|rt|route|roadway|highway)|'
                      r'impassable|road(s)? closed|closed due to (high )?water|standing water|culvert|underpass', re.I)
LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); LOG.append(s[:500])


def http(url, params=None, tries=5, timeout=180, method='get', **kw):
    import requests
    for i in range(tries):
        try:
            r = requests.request(method, url, params=params, headers=UA, timeout=timeout, **kw)
            if r.status_code == 429 or r.status_code >= 500:
                log('HTTP', r.status_code, url[:160], 'retry'); time.sleep(10 * (i + 1)); continue
            return r
        except Exception as ex:
            log('error', url[:160], repr(ex)[:200]); time.sleep(8 * (i + 1))
    return None


def wcsv(path, rows, cols=None, gz=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cols = cols or (list(rows[0].keys()) if rows else ['empty'])
    f = gzip.open(path, 'wt', newline='', encoding='utf-8') if gz else open(path, 'w', newline='', encoding='utf-8')
    with f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore'); w.writeheader(); w.writerows(rows)
    log('wrote', os.path.relpath(path, ROOT), len(rows), 'rows')


# --------------------------------------------------------------------------------------------------------------- fetch modes
def f_lsr():
    out = []
    for y in range(2004, dt.date.today().year + 1):
        r = http('https://mesonet.agron.iastate.edu/cgi-bin/request/gis/lsr.py', dict(sts=f'{y}-01-01T00:00Z', ets=f'{y}-12-31T23:59Z', fmt='csv', states='MA'))
        rows = list(csv.DictReader(io.StringIO(r.text))) if r is not None and r.status_code == 200 else []
        keep = [x for x in rows if x.get('STATE') == 'MA' and (re.search(r'FLOOD|RAIN', (x.get('TYPETEXT') or '').upper())
                                                             or WATER_RE.search(x.get('REMARK') or ''))]
        log('LSR', y, len(rows), 'kept', len(keep)); out += keep
    wcsv(os.path.join(RAW, 'lsr_ma_2004_now.csv.gz'), out, gz=True)


SE_COLS = ('EVENT_ID', 'EPISODE_ID', 'EVENT_TYPE', 'STATE', 'CZ_TYPE', 'CZ_FIPS', 'CZ_NAME', 'CZ_TIMEZONE', 'BEGIN_DATE_TIME', 'END_DATE_TIME',
           'BEGIN_LAT', 'BEGIN_LON', 'END_LAT', 'END_LON', 'BEGIN_LOCATION', 'END_LOCATION', 'DAMAGE_PROPERTY', 'FLOOD_CAUSE', 'SOURCE',
           'EPISODE_NARRATIVE', 'EVENT_NARRATIVE')


def f_se():
    SE = 'https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/'
    idx = http(SE); out = []
    for y in range(1993, dt.date.today().year + 1):
        fs = sorted(set(re.findall(rf'StormEvents_details-ftp_v1\.0_d{y}_c\d+\.csv\.gz', idx.text))) if idx is not None else []
        if not fs: log('Storm Events', y, 'no file'); continue
        r = http(SE + fs[-1])
        if r is None: log('Storm Events', y, 'download failed'); continue
        rows = list(csv.DictReader(io.StringIO(gzip.decompress(r.content).decode('latin-1'))))
        keep = [{k: x.get(k, '') for k in SE_COLS} for x in rows if x['STATE'] == 'MASSACHUSETTS' and
                (x['EVENT_TYPE'] in ('Flash Flood', 'Flood', 'Heavy Rain') or WATER_RE.search(x.get('EVENT_NARRATIVE') or ''))]
        log('Storm Events', y, fs[-1], 'MA kept', len(keep)); out += keep
    wcsv(os.path.join(RAW, 'stormevents_ma_1993_now.csv.gz'), out, list(SE_COLS), gz=True)


def openfema(ds, flt, sel=None, top=10000, ver='v2'):
    out, skip = [], 0
    while True:
        p = {'$filter': flt, '$top': str(top), '$skip': str(skip)}
        if sel: p['$select'] = sel
        r = http(f'https://www.fema.gov/api/open/{ver}/{ds}', p)
        if r is None or r.status_code != 200: log('openfema fail', ds, None if r is None else (r.status_code, r.text[:200])); break
        rows = r.json().get(ds, []); out += rows; skip += len(rows)
        if len(rows) < top: break
    return out


def f_nfip():
    sel = ('dateOfLoss,yearOfLoss,countyCode,censusTract,reportedZipCode,latitude,longitude,floodEvent,causeOfDamage,occupancyType,'
           'amountPaidOnBuildingClaim,amountPaidOnContentsClaim,buildingDamageAmount,waterDepth,floodZoneCurrent,ratedFloodZone')
    flt = "state eq 'MA' and (" + ' or '.join(f"countyCode eq '{c}'" for c in COUNTIES) + ')'
    rows = []
    for ver, ds in (('v2', 'FimaNfipClaims'), ('v1', 'FimaNfipClaims'), ('v2', 'FimaNfipClaimsV2'), ('v3', 'FimaNfipClaims')):
        r = http(f'https://www.fema.gov/api/open/{ver}/{ds}', {'$top': '1'}, tries=2)
        log('probe', ver, ds, None if r is None else r.status_code, '' if r is None else r.text[:160].replace('\n', ' '))
        if r is not None and r.status_code == 200:
            rows = openfema(ds, flt, sel, ver=ver)
            if rows: break
    if not rows:
        r = http('https://www.fema.gov/api/open/v1/OpenFemaDataSets', {'$filter': "contains(name,'Nfip')", '$select': 'name,version,apiEndpoint'}, tries=2)
        log('datasets', None if r is None else r.text[:1500])
    for r in rows: r['dateOfLoss'] = (r.get('dateOfLoss') or '')[:10]
    rows.sort(key=lambda r: r['dateOfLoss'])
    wcsv(os.path.join(RAW, 'nfip_claims_d3counties.csv.gz'), rows, sel.split(','), gz=True)


def f_femadecl():
    rows = openfema('DisasterDeclarationsSummaries', "state eq 'MA'")
    keep = [r for r in rows if re.search(r'flood|storm|hurricane|rain|snow|winter|severe', str(r.get('incidentType')) + ' ' + str(r.get('declarationTitle')), re.I)]
    cols = ['disasterNumber', 'declarationType', 'declarationDate', 'incidentType', 'declarationTitle', 'incidentBeginDate', 'incidentEndDate',
            'designatedArea', 'fipsCountyCode', 'paProgramDeclared', 'iaProgramDeclared']
    wcsv(os.path.join(RAW, 'fema_declarations_ma.csv'), keep, cols)


def f_crash_old():
    sys.path.insert(0, HERE)
    import labels_round2_fetch as LR
    q = f'{LR.CRASH_BASE}/MassDOT/StatewideCrashesDashboard/MapServer/79/query'; rows = []; info = {}
    try:
        J = LR._j(q, where='1=1', outFields='YEAR', returnDistinctValues='true', returnGeometry='false')
        info['years_in_layer'] = sorted({str(f['attributes'].get('YEAR')) for f in J.get('features', [])})
    except Exception as ex: info['years_in_layer'] = f'error {ex!r}'[:300]
    log('crash layer years', info['years_in_layer'])
    for y in range(2002, 2018):
        try:
            off, got = 0, []
            while True:
                J = LR._j(q, where=f"YEAR = '{y}' AND ROAD_SURF_COND_DESCR LIKE 'Water%'", outFields='*', returnGeometry='false',
                          resultOffset=off, resultRecordCount=1000)
                if 'error' in J: raise RuntimeError(str(J['error'])[:300])
                F = [f['attributes'] for f in J.get('features', [])]; got += F; off += len(F)
                if not F or not J.get('exceededTransferLimit'): break
            n0 = len(rows)
            for a in got:
                if not a.get('CRASH_DATE_TEXT') and a.get('CRASH_DATE'):
                    a['CRASH_DATE_TEXT'] = dt.datetime.utcfromtimestamp(a['CRASH_DATE'] / 1000).strftime('%m %d %Y')
                try: x, yy = float(a['X']), float(a['Y'])
                except (TypeError, ValueError, KeyError): x = yy = None
                if a.get('DISTRICT_NUM') in (3, '3') or (x is not None and LR.D3X[0] <= x < LR.D3X[2] and LR.D3X[1] <= yy < LR.D3X[3]): rows.append(a)
            info[y] = dict(statewide=len(got), d3=len(rows) - n0)
        except Exception as ex: info[y] = f'error {ex!r}'[:300]
        log('crash', y, info[y])
    wcsv(os.path.join(RAW, 'crash_water_d3_2002_2017.csv'), rows, LR.FIELDS)
    json.dump(info, open(os.path.join(RAW, 'crash_water_2002_2017_fetch.json'), 'w'), indent=1)


def f_scf_old():
    sys.path.insert(0, HERE)
    import scf_fetch as S
    T = json.load(open(os.path.join(S.OUT, 'scf_request_types.json')))['request_types']
    ids = sorted({t['id'] for t in T if t['flood_like']}); log('flood-like type ids', len(ids))
    lon0, lat0, lon1, lat1 = S.D3; box = dict(min_lat=lat0, min_lng=lon0, max_lat=lat1, max_lng=lon1); got = {}
    for y in range(2008, 2018):
        for a, b in ((f'{y}-01-01', f'{y}-07-01'), (f'{y}-07-01', f'{y + 1}-01-01')):
            q = dict(box, after=a + 'T00:00:00Z', before=b + 'T00:00:00Z')
            for k in range(0, len(ids), 10):
                for i in S.issues(dict(q, request_types=','.join(str(x) for x in ids[k:k + 10]))): i['via'] = 'type'; got.setdefault(i['id'], i)
            for i in S.issues(dict(q, search='flood')):
                if i['id'] not in got: i['via'] = 'search:flood'; got[i['id']] = i
        log('scf', y, 'running total', len(got))
    rows = [i for i in got.values() if i.get('created_at') and S.FLOOD_RE.search(f"{i['request_type']} {i['summary']} {i['description']}")]
    rows.sort(key=lambda i: i['created_at'])
    for i in rows:
        i['description'] = (i['description'] or '').replace('\n', ' ')[:80]
        i['address'] = (i['address'] or '').replace(', United States', '').replace(', USA', '')
    wcsv(os.path.join(RAW, 'scf_flood_d3_2008_2017.csv'), rows, ['id', 'created_at', 'lat', 'lng', 'address', 'request_type', 'summary', 'description', 'status', 'via'])
    LOG.extend(S.LOG[-50:])


def f_acis():
    meta, vals = {}, []
    y1 = dt.date.today().year
    for c in COUNTIES:
        for a in range(1990, y1 + 1, 6):
            b = min(a + 5, y1)
            body = dict(county=c, sdate=f'{a}-01-01', edate=f'{b}-12-31' if b < y1 else dt.date.today().isoformat(),
                        elems=[dict(name='pcpn', interval='dly')], meta='name,ll,sids,uid,elev')
            r = http('https://data.rcc-acis.org/MultiStnData', method='post', json=body, timeout=300)
            if r is None or r.status_code != 200: log('acis fail', c, a, None if r is None else r.status_code); continue
            n = 0
            for s in r.json().get('data', []):
                m = s['meta']; uid = m.get('uid'); ll = m.get('ll') or [None, None]
                meta.setdefault(uid, dict(uid=uid, name=m.get('name'), lon=ll[0], lat=ll[1], elev=m.get('elev'), sids=' '.join(m.get('sids', [])), county=c))
                d0 = dt.date(a, 1, 1)
                for k, v in enumerate(s['data']):
                    x = v[0] if isinstance(v, list) else v
                    try: p = float(x)
                    except (TypeError, ValueError): continue                   # M, T, S, A flags
                    if p >= 0.10: vals.append(dict(uid=uid, date=(d0 + dt.timedelta(days=k)).isoformat(), pcpn_in=p)); n += 1
            log('acis', c, a, b, 'stations', len(r.json().get('data', [])), 'wet days', n)
    wcsv(os.path.join(RAW, 'acis_stations.csv'), sorted(meta.values(), key=lambda m: m['uid'] or 0))
    vals.sort(key=lambda v: (v['date'], v['uid']))
    wcsv(os.path.join(RAW, 'acis_daily_pcpn_ge010.csv.gz'), vals, ['uid', 'date', 'pcpn_in'], gz=True)


def f_wx1box():
    import requests
    D = os.path.join(RAW, 'wx1box'); os.makedirs(D, exist_ok=True); found = {}
    for term in ('reports', 'report'):
        for page in range(1, 60):
            r = http('https://wx1box.org/wp-json/wp/v2/media', dict(search=term, per_page=100, page=page), tries=3, timeout=60)
            if r is None or r.status_code != 200: log('media', term, page, None if r is None else r.status_code); break
            J = r.json()
            if not J: break
            for m in J:
                u = m.get('source_url', ''); n = os.path.basename(u)
                if re.match(r'.*reports?_\d+_\d+_\d\d.*\.pdf$', n, re.I): found[n] = u
            if len(J) < 100: break
    log('wx1box report PDFs listed', len(found)); idx = []
    for n, u in sorted(found.items()):
        txt = os.path.join(D, re.sub(r'\.pdf$', '.txt', n, flags=re.I))
        if os.path.exists(txt): idx.append(dict(file=n, url=u, status='kept')); continue
        r = http(u, tries=3, timeout=120)
        if r is None or r.status_code != 200: idx.append(dict(file=n, url=u, status=None if r is None else r.status_code)); continue
        pdf = os.path.join('/tmp', n); open(pdf, 'wb').write(r.content)
        try: subprocess.run(['pdftotext', '-layout', pdf, txt], check=True)
        except Exception:
            try:
                from pdfminer.high_level import extract_text
                open(txt, 'w').write(extract_text(pdf))
            except Exception as ex: idx.append(dict(file=n, url=u, status=f'pdf {ex!r}'[:200])); continue
        idx.append(dict(file=n, url=u, status=200, bytes=len(r.content)))
    json.dump(dict(index=idx), open(os.path.join(D, 'index.json'), 'w'), indent=0)


FETCH = dict(lsr=f_lsr, se=f_se, nfip=f_nfip, femadecl=f_femadecl, crash_old=f_crash_old, scf_old=f_scf_old, acis=f_acis, wx1box=f_wx1box)


def main():
    a = sys.argv[1:]
    if a[:1] == ['fetch']:
        m = a[1]; os.makedirs(RAW, exist_ok=True)
        try: FETCH[m]()
        finally:
            os.makedirs(os.path.join(RAW, '_logs'), exist_ok=True)
            json.dump(dict(mode=m, utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec='minutes'), log=LOG[-600:]),
                      open(os.path.join(RAW, '_logs', f'{m}.json'), 'w'), indent=0)
    elif a[:1] == ['build']:
        import events_build
        events_build.main()
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
