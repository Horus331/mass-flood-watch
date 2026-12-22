"""Lead check (22 Dec 2026, data scouting; reads only): how many of the 30 USGS stream-crossing sites with hydraulic models
(data release doi 10.5066/P9BSB3C1, deprecated; superseded by 10.5066/P14HJGZI, the default here; USGS with UMass Amherst and MassDEP) lie in District 3?  Resolves the DOI to its ScienceBase item,
lists the item and its children, reads any crossing-point table (csv) or point layer (shapefile / geojson in a zip) and counts points
inside the District 3 towns.  Writes docs/proto/culverts/USGS_XING30.json.  No model input.
    python proto/usgs_xing30.py --out docs/proto/culverts/USGS_XING30.json
"""
import os, sys, io, re, json, zipfile, argparse
import requests
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
UA = {'User-Agent': 'mfw-research-check'}
SB = 'https://www.sciencebase.gov/catalog'


def item(i):
    return requests.get(f'{SB}/item/{i}', params={'format': 'json'}, headers=UA, timeout=60).json()


def children(i):
    r = requests.get(f'{SB}/items', params={'parentId': i, 'format': 'json', 'max': 100, 'fields': 'title,files,id'}, headers=UA, timeout=60).json()
    return r.get('items', [])


def points_from(f, log):
    """(lon, lat, name) from a csv or a zipped point layer; [] if none found."""
    url = f.get('url') or f.get('downloadUri'); name = (f.get('name') or '').lower(); out = []
    if not url or (f.get('size') or 0) > 300e6: return out
    if name.endswith('.csv') or name.endswith('.txt'):
        import pandas as pd
        try: D = pd.read_csv(io.BytesIO(requests.get(url, headers=UA, timeout=120).content))
        except Exception as e: log('csv', name, repr(e)[:100]); return out
        cols = {c.lower(): c for c in D.columns}
        lo = next((cols[c] for c in cols if re.search(r'lon|dec_long|^x$', c)), None); la = next((cols[c] for c in cols if re.search(r'lat|dec_lat|^y$', c)), None)
        nm = next((cols[c] for c in cols if re.search(r'site|name|id', c)), None)
        if lo and la:
            for _, r in D.iterrows():
                try: out.append((float(r[lo]), float(r[la]), str(r[nm]) if nm else ''))
                except Exception: pass
        log('csv', name, len(D), 'rows', 'points', len(out))
    elif name.endswith('.zip') or name.endswith('.geojson') or name.endswith('.json'):
        import geopandas as gpd
        b = requests.get(url, headers=UA, timeout=300).content
        try:
            if name.endswith('.zip'):
                z = zipfile.ZipFile(io.BytesIO(b)); shp = [n for n in z.namelist() if n.lower().endswith(('.shp', '.geojson', '.gpkg'))]
                log('zip', name, 'layers', shp[:10])
                tmp = '/tmp/xz'; os.makedirs(tmp, exist_ok=True); z.extractall(tmp)
                for s in shp:
                    G = gpd.read_file(os.path.join(tmp, s)).to_crs(4326)
                    if not len(G) or G.geom_type.iloc[0] not in ('Point', 'MultiPoint'): log(' skip', s, G.geom_type.iloc[0] if len(G) else 'empty'); continue
                    nm = next((c for c in G.columns if re.search(r'(?i)site|name|id', c)), None)
                    for _, r in G.iterrows(): p = r.geometry.centroid; out.append((p.x, p.y, str(r[nm]) if nm else ''))
                    log(' points', s, len(G))
            else:
                G = gpd.read_file(io.BytesIO(b)).to_crs(4326)
                if len(G) and G.geom_type.iloc[0] in ('Point', 'MultiPoint'):
                    for _, r in G.iterrows(): p = r.geometry.centroid; out.append((p.x, p.y, ''))
        except Exception as e: log('layer', name, repr(e)[:150])
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default='docs/proto/culverts/USGS_XING30.json'); ap.add_argument('--doi', default='10.5066/P14HJGZI'); a = ap.parse_args()
    L = []; log = lambda *x: (print(*x, flush=True), L.append(' '.join(map(str, x))))
    r = requests.get('https://doi.org/' + a.doi, headers=UA, timeout=60, allow_redirects=True)
    m = re.search(r'/item/([0-9a-f]{24})', r.url) or re.search(r'catalog/item/([0-9a-f]{24})', r.text)
    if not m: log('DOI did not resolve to a ScienceBase item:', r.url); res = dict(error='no sciencebase item', url=r.url, log=L)
    else:
        root = m.group(1); I = item(root); log('item', root, I.get('title'))
        items = [I] + [item(c['id']) for c in children(root)]
        files = []; pts = []; dd = os.path.join(os.path.dirname(a.out), 'usgs_xing30'); os.makedirs(dd, exist_ok=True)
        for it in items:
            it['files'] = (it.get('files') or []) + [f for fc in (it.get('facets') or []) for f in (fc.get('files') or [])]
            for f in it.get('files', []) or []:
                files.append(dict(item=it.get('title'), name=f.get('name'), size=f.get('size')))
                n = f.get('name') or ''
                if n.lower().endswith(('.xml', '.jpg', '.png')) and (f.get('size') or 0) < 5e6 and f.get('url'):   # metadata + location map (public, small)
                    open(os.path.join(dd, re.sub(r'[^A-Za-z0-9_.-]', '_', n)), 'wb').write(requests.get(f['url'], headers=UA, timeout=120).content)
            for k in ('distributionLinks', 'webLinks'):
                for w in it.get(k, []) or []: files.append(dict(item=it.get('title'), link=w.get('uri'), title=w.get('title'), kind=k))
            for f in it.get('files', []) or []:
                n = (f.get('name') or '').lower()
                if n.endswith(('.csv', '.txt', '.zip', '.geojson')) and re.search(r'(?i)site|cross|point|location|struct|spatial|layer', n + ' ' + (it.get('title') or '')):
                    pts += points_from(f, log)
        from forecast import d3_towns
        from shapely.geometry import Point, Polygon
        from shapely.ops import unary_union
        T = [(n, unary_union([Polygon(r) for r in rings if len(r) >= 4]).buffer(0)) for n, _, rings in d3_towns()]
        seen = set(); rows = []
        for lo, la, nm in pts:
            k = (round(lo, 5), round(la, 5))
            if k in seen or not (-74 < lo < -69 and 41 < la < 43.5): continue
            seen.add(k); town = next((n for n, P in T if P.contains(Point(lo, la))), None)
            rows.append(dict(lon=lo, lat=la, site=nm, d3_town=town))
        res = dict(doi=a.doi, sciencebase_item=root, title=I.get('title'), n_items=len(items), files=files[:200],
                   points=len(rows), in_district3=sum(r['d3_town'] is not None for r in rows), sites=rows, log=L)
    os.makedirs(os.path.dirname(a.out), exist_ok=True); json.dump(res, open(a.out, 'w'), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k not in ('files', 'sites', 'log')}, indent=1))


if __name__ == '__main__':
    main()
