"""NWS river gauges (public domain): the sentence NWS keeps for each stage, which often names the road that floods there. District 3 gauges."""
import requests, json, os, time
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/nwps'; os.makedirs(OUT, exist_ok=True); A = 'https://api.water.noaa.gov/nwps/v1/gauges'
r = requests.get(A, params={'bbox.xmin': -72.35, 'bbox.ymin': 41.95, 'bbox.xmax': -71.15, 'bbox.ymax': 42.82, 'srid': 'EPSG_4326'}, headers=UA, timeout=100); G = r.json().get('gauges', []); print(r.status_code, len(G))
O = []
for g in G:
    x = requests.get(f"{A}/{g['lid']}", headers=UA, timeout=60)
    if not x.ok: continue
    d = x.json(); f = d.get('flood') or {}; O.append(dict(lid=d['lid'], usgs=d.get('usgsId'), name=d.get('name'), lat=d.get('latitude'), lon=d.get('longitude'), categories=f.get('categories'), impacts=f.get('impacts'), crests=f.get('crests'), datums=d.get('datums'))); time.sleep(.3)
json.dump(O, open(f'{OUT}/nwps_impacts.json', 'w'), indent=1)
for o in O:
    if o['impacts']: print('\n', o['lid'], o['usgs'], o['name']); [print('  ', i.get('stage'), i.get('statement')) for i in o['impacts']]
