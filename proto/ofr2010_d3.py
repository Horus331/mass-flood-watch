"""Tag the USGS OFR 2010-1315 high-water marks (docs/proto/depth/ofr2010_hwm.json) with the District 3 town they sit in.
Writes docs/proto/depth/ofr2010_d3.csv (marks inside District 3 only, elevation in NAVD 88 metres) and ofr2010_d3.json (counts)."""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forecast import d3_towns
from matplotlib.path import Path
D = 'docs/proto/depth'

def main():
    d = json.load(open(f'{D}/ofr2010_hwm.json'))
    P = [(n, Path(r)) for n, _, rings in d3_towns() for r in rings if len(r) >= 4]
    rows = []
    for m in d['marks']:
        t = next((n for n, p in P if p.contains_point((m['lon'], m['lat']))), None)
        if not t: continue
        a = m['attrs']; usgs = m['layer'] == 'HWMs_USGS'
        ft = a.get('Altitude_f') if usgs else a.get('Elev88_ft')
        rows.append(dict(source='USGS' if usgs else 'MADCR', hwm_id=a.get('HWM_ID'), site_id=a.get('Site_ID', ''), town=t,
                         river=a.get('River') or a.get('Basin'), location=a.get('Location'), date=a.get('Date_') or a.get('Storm'),
                         quality=a.get('Rated') or a.get('Quality'), lat=m['lat'], lon=m['lon'],
                         elev_navd88_ft=ft, elev_navd88_m=round(float(ft) * 0.3048, 3) if ft not in (None, '') else None))
    rows.sort(key=lambda r: (r['river'] or '', r['town'], str(r['hwm_id'])))
    with open(f'{D}/ofr2010_d3.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    by = {}
    for r in rows: by.setdefault(r['river'], 0); by[r['river']] += 1
    s = dict(report=d['report'], source=d['source'], all_marks=d['n'], d3_marks=len(rows), d3_towns=len({r['town'] for r in rows}),
             by_river=by, by_quality={q: sum(r['quality'] == q for r in rows) for q in {r['quality'] for r in rows}},
             dates=sorted({str(r['date']) for r in rows}))
    json.dump(s, open(f'{D}/ofr2010_d3.json', 'w'), indent=1); print(json.dumps(s, indent=1))

if __name__ == '__main__':
    main()
