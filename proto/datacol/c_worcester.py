"""Worcester's open list of calls to the city (flood types only). Licence on the city's page: may be freely distributed, credit the City of Worcester. Keeps type, day, hour, street, nearest street point; no house point, no free text, no source. Calls about private property are kept as daily counts only."""
import requests, json, csv, os, gzip, re, collections, time
B = 'https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services'; UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; O = 'docs/proto/datacol/worcester'; os.makedirs(O, exist_ok=True)
STREET = ['Flooding Condition on Street', 'Catch Basin Not Taking Water', 'Manhole Full of Water/Water Coming out of Manhole', 'Washout On Street', 'Catch Basin - Blocked']; HOME = ['Water Flooding On Property', 'Sewer Backing Up in House', 'Water Backing Up In Cellar']
def pull(s, types, n=1000):
    w = 'Request_Type IN (' + ','.join("'%s'" % t for t in types) + ')'; out, k = [], 0
    while True:
        j = requests.get(f'{B}/{s}/FeatureServer/0/query', params=dict(f='json', where=w, outFields='Service_Request_ID,Date_Logged,Time_Logged,Street,Intersecting_at,Request_Type,Status,Source_of_Request,X_Coordinate,Y_coordinate,Closed_Date', orderByFields='ObjectId', resultOffset=k, resultRecordCount=n, returnGeometry='false'), headers=UA, timeout=90).json()
        F = [f['attributes'] for f in j['features']]; out += F; k += len(F); time.sleep(.5)
        if len(F) < n: return out
def main():
    import datetime as dt
    from pyproj import Transformer
    t = Transformer.from_crs(2249, 4326, always_xy=True); R, home = {}, collections.Counter()
    for s in ('Customer_Service_Request_System_(CSRS)_Work_Orders_2015_to_2020', 'CsrsWorkOrders_TEST'):
        A = pull(s, STREET); print(s, len(A), collections.Counter(a['Request_Type'] for a in A)); print('example with street only:', {k: v for k, v in A[0].items() if k not in ('X_Coordinate', 'Y_coordinate', 'Street')}, 'streets with a digit', sum(bool(re.search(r'\d', a['Street'] or '')) for a in A), 'sources', collections.Counter(a['Source_of_Request'] for a in A).most_common(8))
        for a in A: R[str(a['Service_Request_ID'])] = a
        for a in pull(s, HOME): home[day(a['Date_Logged']), a['Request_Type']] += 1
    rows = []
    for i, a in sorted(R.items()):
        d = day(a['Date_Logged']); m = re.match(r'\s*(\d{1,2}):(\d\d)(?::\d\d)?\s*([AP]M)?', str(a['Time_Logged'] or '')); h = ''
        if m: h = int(m[1]) % 12 + (12 if m[3] == 'PM' else 0) if m[3] else int(m[1]); h = f'{h:02d}:{m[2]}'
        try: x, y = float(a['X_Coordinate']), float(a['Y_coordinate']); lon, lat = t.transform(x, y); lon, lat = (round(lon, 4), round(lat, 4)) if 42.1 < lat < 42.5 and -72 < lon < -71.6 else ('', '')
        except (TypeError, ValueError): lon = lat = ''
        st = re.sub(r'^\s*\d+[A-Za-z]?\s+', '', (a['Street'] or '').strip()).title(); rows.append([d, h, a['Request_Type'], st, (a['Intersecting_at'] or '').strip().title(), lat, lon, a['Status'] or ''])
    rows.sort(); w = csv.writer(gzip.open(f'{O}/calls.csv.gz', 'wt', newline='')); w.writerow('date,time,type,street,cross,lat,lon,status'.split(',')); w.writerows(rows)
    w = csv.writer(open(f'{O}/home_calls_by_day.csv', 'w', newline='')); w.writerow(['date', 'type', 'calls']); w.writerows([*k, v] for k, v in sorted(home.items()))
    print('rows', len(rows), 'with a point', sum(r[5] != '' for r in rows), 'no day', sum(not r[0] for r in rows), 'first', rows[0][0], 'last', rows[-1][0], 'years', collections.Counter(r[0][:4] for r in rows if r[2] in STREET[:3]))
def day(s):
    s = str(s or ''); m = re.match(r'(\d{4})-(\d\d)-(\d\d)', s)
    if m: return m[0]
    m = re.match(r'(\d{1,2})/(\d{1,2})/(\d{4})', s); return f'{m[3]}-{int(m[1]):02d}-{int(m[2]):02d}' if m else ''
if __name__ == '__main__': main()
