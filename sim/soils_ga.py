"""P5 d-greenampt (data only): Green-Ampt infiltration parameters for District 3 from USDA SSURGO (Soil Data Access, free).

Outputs (EPSG:26986, District 3 box 128000,856000,206000,946000 + 2 km, extended east to 216000 for the storm boxes, 30 m):
    mukey30_d3.npz   mukey int32 grid (0 = no map unit)
    ga_params.json   per map unit, dominant component, shallowest horizon with sand/clay (organic surface layers skipped; hz_top_cm): ksat_mmh (SSURGO ksat_r), wsat (SSURGO wsatiated_r, %),
                     sand / clay (%), USDA texture class from sand/clay, and the Rawls, Brakensiek & Miller (1983) texture-class
                     values: total porosity, effective porosity, wetting-front suction (mm).
Nothing here enters the solver: a Green-Ampt rain-excess step is set up on development storms only and kept only if P4 says so.
Run on GitHub Actions (soils_ga.yml); uploaded to Hugging Face data/soils_ga/.
"""
import os, json, time, math
import numpy as np, requests
from shapely import wkt
from rasterio import features
from rasterio.transform import from_origin
from pyproj import Transformer
from shapely.ops import transform as shp_transform

SDA = 'https://sdmdataaccess.sc.egov.usda.gov/tabular/post.rest'
BOX = (126000, 854000, 216000, 948000); RES = 30   # east edge 208000 -> 216000 (14 Dec 2026): the metrowest and northbridge storm boxes reach 213000; origin (west, north) unchanged, so existing cells keep their values
nx, ny = int((BOX[2] - BOX[0]) / RES), int((BOX[3] - BOX[1]) / RES); tr = from_origin(BOX[0], BOX[3], RES, RES)
log = lambda *a: print(time.strftime('%H:%M:%S'), *a, flush=True)
# Rawls, Brakensiek & Miller (1983), J. Hydraul. Eng. 109(1): total porosity, effective porosity, wetting-front suction head (cm)
RAWLS = {'sand': (0.437, 0.417, 4.95), 'loamy sand': (0.437, 0.401, 6.13), 'sandy loam': (0.453, 0.412, 11.01), 'loam': (0.463, 0.434, 8.89),
         'silt loam': (0.501, 0.486, 16.68), 'sandy clay loam': (0.398, 0.330, 21.85), 'clay loam': (0.464, 0.309, 20.88),
         'silty clay loam': (0.471, 0.432, 27.30), 'sandy clay': (0.430, 0.321, 23.90), 'silty clay': (0.479, 0.423, 29.22), 'clay': (0.475, 0.385, 31.63)}


def texture(sand, clay):
    """USDA texture triangle from sand and clay (%); silt = 100 - sand - clay. Silt class folded into silt loam (Rawls has no silt row)."""
    silt = 100 - sand - clay
    if silt + 1.5 * clay < 15: return 'sand'
    if silt + 1.5 * clay >= 15 and silt + 2 * clay < 30: return 'loamy sand'
    if (7 <= clay < 20 and sand > 52 and silt + 2 * clay >= 30) or (clay < 7 and silt < 50 and silt + 2 * clay >= 30): return 'sandy loam'
    if 7 <= clay < 27 and 28 <= silt < 50 and sand <= 52: return 'loam'
    if (silt >= 50 and 12 <= clay < 27) or (50 <= silt < 80 and clay < 12): return 'silt loam'
    if silt >= 80 and clay < 12: return 'silt loam'
    if 20 <= clay < 35 and silt < 28 and sand > 45: return 'sandy clay loam'
    if 27 <= clay < 40 and 20 < sand <= 45: return 'clay loam'
    if 27 <= clay < 40 and sand <= 20: return 'silty clay loam'
    if clay >= 35 and sand > 45: return 'sandy clay'
    if clay >= 40 and silt >= 40: return 'silty clay'
    return 'clay'


def q(sql, tries=5):
    for k in range(tries):
        try:
            r = requests.post(SDA, json=dict(format='JSON', query=sql), timeout=600)
            if r.status_code == 200: return r.json().get('Table', [])
            log('  SDA', r.status_code, r.text[:160])
        except Exception as e: log('  SDA error', repr(e)[:120])
        time.sleep(15 * (k + 1))
    return []


def main():
    assert texture(92, 3) == 'sand' and texture(40, 20) == 'loam' and texture(20, 10) == 'silt loam' and texture(20, 50) == 'clay'
    # all horizons starting in the top 50 cm of the major components; the texture comes from the shallowest horizon that has sand and
    # clay (organic surface horizons carry none), Ksat and saturated water content from that same horizon
    rows = q("""SELECT c.mukey, c.cokey, c.comppct_r, h.hzdept_r, h.ksat_r, h.wsatiated_r, h.sandtotal_r, h.claytotal_r FROM component c
                JOIN chorizon h ON h.cokey = c.cokey JOIN mapunit m ON m.mukey = c.mukey JOIN legend l ON l.lkey = m.lkey
                WHERE h.hzdept_r < 50 AND c.majcompflag = 'Yes' AND l.areasymbol LIKE 'MA%'""")
    C = {}
    for mukey, cokey, pct, top, ks, ws, sa, cl in rows:
        C.setdefault((str(mukey), str(cokey)), dict(pct=float(pct or 0), hz=[]))['hz'].append((float(top or 0), ks, ws, sa, cl))
    P = {}
    for (mukey, cokey), c in C.items():
        if mukey in P and c['pct'] <= P[mukey]['pct']: continue
        hz = sorted(c['hz']); pick = next((h for h in hz if h[3] not in (None, '') and h[4] not in (None, '')), hz[0])
        top, ks, ws, sa, cl = pick
        d = dict(pct=c['pct'], hz_top_cm=top, ksat_mmh=None if ks in (None, '') else round(float(ks) * 3.6, 2), wsat_pct=None if ws in (None, '') else float(ws),
                 sand=None if sa in (None, '') else float(sa), clay=None if cl in (None, '') else float(cl))
        if d['sand'] is not None and d['clay'] is not None:
            t = texture(d['sand'], d['clay']); por, epor, psi = RAWLS[t]; d.update(texture=t, rawls_porosity=por, rawls_eff_porosity=epor, rawls_suction_mm=round(psi * 10, 1))
        P[mukey] = d
    log('map units with surface-layer values:', len(P), '| with texture:', sum(1 for v in P.values() if 'texture' in v))
    to_m = Transformer.from_crs(4326, 26986, always_xy=True); to_ll = Transformer.from_crs(26986, 4326, always_xy=True)
    W, S = to_ll.transform(BOX[0], BOX[1]); E, N = to_ll.transform(BOX[2], BOX[3])
    mk = np.zeros((ny, nx), np.int32); step = 0.1; npoly = 0
    for la in np.arange(math.floor(S * 10) / 10, N, step):
        for lo in np.arange(math.floor(W * 10) / 10, E, step):
            poly = f'POLYGON(({lo} {la},{lo + step} {la},{lo + step} {la + step},{lo} {la + step},{lo} {la}))'
            rs = q(f"SELECT mukey, mupolygongeo.STAsText() AS g FROM mupolygon WHERE mupolygongeo.STIntersects(geometry::STGeomFromText('{poly}', 4326)) = 1")
            shp = []
            for mukey, g in rs:
                try: shp.append((shp_transform(to_m.transform, wkt.loads(g)), int(mukey)))
                except Exception: pass
            if shp: features.rasterize(shp, out=mk, transform=tr, default_value=0, all_touched=False)
            npoly += len(rs)
        log(f'lat {la:.1f}: {npoly} polygons')
    used = set(np.unique(mk).tolist()) - {0}
    cov = float((mk > 0).mean()); covt = float(np.isin(mk, [int(k) for k, v in P.items() if 'texture' in v]).mean())
    log(f'done: cells with a map unit {cov:.3f}, with Green-Ampt texture values {covt:.3f}')
    os.makedirs('out', exist_ok=True)
    np.savez_compressed('out/mukey30_d3.npz', mukey=mk)
    json.dump(dict(box=BOX, res_m=RES, crs='EPSG:26986', shape=[ny, nx], coverage=round(cov, 3), coverage_texture=round(covt, 3),
                   source='USDA SSURGO via Soil Data Access, fetched ' + time.strftime('%Y-%m-%d'),
                   rawls_1983=RAWLS, params={k: v for k, v in P.items() if int(k) in used}), open('out/ga_params.json', 'w'))
    if os.environ.get('HF_TOKEN'):
        from huggingface_hub import HfApi
        api = HfApi(token=os.environ['HF_TOKEN'])
        for f in ('mukey30_d3.npz', 'ga_params.json'):
            api.upload_file(path_or_fileobj=f'out/{f}', path_in_repo=f'data/soils_ga/{f}', repo_id='mohabeldokla/mass-flood-watch-tiles', repo_type='dataset')
        log('uploaded to Hugging Face data/soils_ga/')


if __name__ == '__main__':
    main()
