"""Mapped storm-drain pipes and catch basins for the map test page (work board map-theme-v2; theme=still on next.html only).

Public town GIS layers already in data/drainage/ (provenance.json in each folder): Marlborough, Fitchburg, Gardner, Westborough
pipes + catch basins.  Coordinates rounded to 1e-5 degrees (~1 m); geometry only (k 0 = pipe, 1 = catch basin).  Display only:
nothing here feeds the model.
    python proto/drainage_map_layer.py   # -> docs/site/data/drainage_mapped.json
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..')); D = os.path.join(ROOT, 'data', 'drainage')
SRC = {'Marlborough': ('marlborough/8_drain_pipe.geojson', 'marlborough/15_catch_basin.geojson'),
       'Fitchburg': ('fitchburg/120_fitchburgma_drainpipes_7_22_2026_arcadis.geojson', 'fitchburg/111_fitchburgma_catchbasins_7_22_2026_arcadis.geojson'),
       'Gardner': ('gardner/0_drain_line.geojson', 'gardner/3_catch_basin.geojson'),
       'Westborough': ('westborough/6_gravity_drains.geojson', 'westborough/24_catchbasins.geojson')}


def rc(c): return [round(c[0], 5), round(c[1], 5)]


def main():
    feats = []; counts = {}
    for town, (pp, cb) in SRC.items():
        npipe = ncb = 0
        for f in json.load(open(os.path.join(D, pp)))['features']:
            g = f.get('geometry') or {}
            parts = [g['coordinates']] if g.get('type') == 'LineString' else g.get('coordinates', []) if g.get('type') == 'MultiLineString' else []
            for line in parts:
                pts = [rc(c) for c in line]; pts = [p for i, p in enumerate(pts) if i == 0 or p != pts[i - 1]]
                if len(pts) >= 2: feats.append({'type': 'Feature', 'properties': {'k': 0}, 'geometry': {'type': 'LineString', 'coordinates': pts}}); npipe += 1
        for f in json.load(open(os.path.join(D, cb)))['features']:
            g = f.get('geometry') or {}
            if g.get('type') == 'Point': feats.append({'type': 'Feature', 'properties': {'k': 1}, 'geometry': {'type': 'Point', 'coordinates': rc(g['coordinates'])}}); ncb += 1
        counts[town] = dict(pipes=npipe, catch_basins=ncb)
    out = os.path.join(ROOT, 'docs', 'site', 'data', 'drainage_mapped.json')
    json.dump({'type': 'FeatureCollection', 'counts': counts, 'credit': 'Storm drains: City of Marlborough, City of Fitchburg, City of Gardner, Town of Westborough GIS',
               'features': feats}, open(out, 'w'), separators=(',', ':'))
    print(counts, round(os.path.getsize(out) / 1e6, 2), 'MB')


if __name__ == '__main__':
    main()
