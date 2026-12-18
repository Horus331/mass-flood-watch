"""Fetch the high-water marks of USGS OFR 2010-1315 (Zarriello and Bent, March-April 2010 flood,
central and eastern Massachusetts; USGS and MADCR marks) as published, keep the zip as is,
and write every mark with lon/lat and its own attribute fields to docs/proto/depth/ofr2010_hwm.json.
Run on GitHub Actions (pubs.usgs.gov is not reachable from the agent sandbox).
District 3 tagging is done afterwards by proto/ofr2010_d3.py."""
import io, json, os, re, sys, zipfile, datetime as dt
import requests
PAGES = ['https://pubs.usgs.gov/of/2010/1315/', 'https://pubs.usgs.gov/ofr/2010/1315/']
OUTZ = 'data/validation/ofr2010_1315'
OUTJ = 'docs/proto/depth/ofr2010_hwm.json'
H = {'User-Agent': 'mass-flood-watch research script'}

def find_zip():
    log = []
    for p in PAGES:
        try:
            r = requests.get(p, headers=H, timeout=60); log.append([p, r.status_code])
            for href in re.findall(r'href="([^"]+\.zip)"', r.text, re.I):
                return requests.compat.urljoin(r.url, href), log
        except Exception as e:
            log.append([p, str(e)[:120]])
    return None, log

def main():
    url, log = find_zip()
    if not url:
        print('no zip link found', log); sys.exit(1)
    z = requests.get(url, headers=H, timeout=120); z.raise_for_status()
    os.makedirs(OUTZ, exist_ok=True)
    open(f'{OUTZ}/{os.path.basename(url)}', 'wb').write(z.content)
    import shapefile, pyproj
    zf = zipfile.ZipFile(io.BytesIO(z.content))
    names = zf.namelist(); marks = []; layers = {}
    for shp in [n for n in names if n.lower().endswith('.shp')]:
        stem = shp[:-4]
        get = lambda ext: next((io.BytesIO(zf.read(n)) for n in names if n.lower() == (stem + ext).lower()), None)
        rd = shapefile.Reader(shp=get('.shp'), dbf=get('.dbf'), shx=get('.shx'))
        prj = get('.prj'); crs = pyproj.CRS.from_wkt(prj.read().decode('latin-1')) if prj else None
        tr = pyproj.Transformer.from_crs(crs, 'EPSG:4326', always_xy=True) if crs else None
        fields = [f[0] for f in rd.fields[1:]]
        layers[shp] = dict(n=len(rd), fields=fields, crs=crs.name if crs else None)
        for sr in rd.iterShapeRecords():
            if not sr.shape.points: continue
            x, y = sr.shape.points[0]
            lon, lat = tr.transform(x, y) if tr else (x, y)
            rec = {k: (v.isoformat() if hasattr(v, 'isoformat') else v) for k, v in zip(fields, sr.record)}
            marks.append(dict(layer=os.path.basename(stem), lon=round(lon, 6), lat=round(lat, 6), attrs=rec))
    json.dump(dict(source=url, report='USGS Open-File Report 2010-1315 (doi 10.3133/ofr20101315)',
                   fetched=dt.datetime.utcnow().strftime('%Y-%m-%dT%H:%MZ'), files=names, layers=layers,
                   n=len(marks), marks=marks, log=log), open(OUTJ, 'w'), indent=1)
    print('marks', len(marks), layers)

if __name__ == '__main__':
    main()
