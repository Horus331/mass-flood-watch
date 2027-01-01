"""Measure the Texas State depth maps (CC BY 4.0, Momin, Cho, Cho, Das 2026) on their own roads. Reads only; runs none of their code.
Writes: small tables copied as CSV, one row per road link and storm, county sums, 30 m overviews and a few 3 m windows for pictures."""
import sys, zipfile, pathlib, json, shutil
import numpy as np, pandas as pd, geopandas as gpd, rasterio
from rasterio.features import rasterize
from rasterio.windows import from_bounds, Window
from scipy import ndimage as nd
from concurrent.futures import ProcessPoolExecutor
W, OUT = map(pathlib.Path, sys.argv[1:3]); X = W / "x"; X.mkdir(exist_ok=True); R = X.resolve(); O = OUT / "look3"; O.mkdir(exist_ok=True)
with zipfile.ZipFile(next((W / "zip").rglob("*.zip"))) as Z:
    for i in Z.infolist(): assert (X / i.filename).resolve().is_relative_to(R)
    Z.extractall(X)
for z in list(X.rglob("*.zip")):
    with zipfile.ZipFile(z) as Z:
        for i in Z.infolist(): assert (X / i.filename).resolve().is_relative_to(R)
        Z.extractall(X)
find = lambda n: next(X.rglob(n))
# small tables and pictures
T = O / "tables"; T.mkdir(exist_ok=True)
for p in X.rglob("*"):
    n = str(p.relative_to(X)).replace("/", "__").replace(" ", "_")
    if p.suffix == ".csv" and (p.name.startswith("Link_")): shutil.copy(p, T / p.name)
    elif p.suffix == ".xlsx" and p.stat().st_size < 140000 and "Travel_Demand" not in str(p):
        for s, d in pd.read_excel(p, sheet_name=None, header=None).items(): d.to_csv(T / f"{n[:-5]}__{s}.csv".replace("/", "_").replace(" ", "_"), index=False, header=False)
    elif p.suffix == ".dbf" and "vat" in p.name: gpd.read_file(p).to_csv(T / f"{n}.csv")
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
for n in ("HWM_validation_performance.png", "Ike_simulated_flood_depth_map.jpg", "Network_metrics_by_road_class.png", "Road_functional_class_map.jpg", "Flood_depth_10yr_rainfall_only.jpg", "Flood_depth_10yr_surge_only.jpg"):
    im = Image.open(find(n)).convert("RGB"); im.thumbnail((1400, 1400)); im.save(O / (n.rsplit(".", 1)[0] + "_small.jpg"), quality=80)
od = {}
for p in sorted(X.rglob("TTC_*.csv")) + sorted(X.rglob("DIS_*.csv")):
    v = pd.read_csv(p).iloc[:, 2]; od[p.stem] = dict(n=int(len(v)), blank=int(v.isna().sum()), middle=float(v.median()), mean=float(v.mean()), p90=float(v.quantile(.9)), top=float(v.max()))
(O / "od.json").write_text(json.dumps(od, indent=1))

MAPS = dict(c5="5yr_compound.tif", r10="10yr_rainfall.tif", s10="10yr_surge.tif", c10="Depth_S1.tif", c50="Depth_S3.tif", c100="Depth_S5.tif")
roads = gpd.read_file(find("VISUM_buffered.shp")); county = gpd.read_file(find("Galveston_County.shp")).to_crs(32615)
with rasterio.open(find("10yr_rainfall.tif")) as d: TR, SH = d.transform, d.shape
with rasterio.open(find("GC_LULC_WGS1984_15N.tif")) as d: LC, LT = d.read(1), d.transform
def cover(x, y):
    c, r = ((x - LT.c) / LT.a).astype(int), ((y - LT.f) / LT.e).astype(int); ok = (c >= 0) & (r >= 0) & (c < LC.shape[1]) & (r < LC.shape[0]); return np.where(ok, LC[np.clip(r, 0, LC.shape[0] - 1), np.clip(c, 0, LC.shape[1] - 1)], -1)

def one(item):
    k, f = item; rows = []; d = rasterio.open(find(f)); a = d.read(1); a[(a == d.nodata) | ~np.isfinite(a) | (a < 0)] = 0
    t = d.transform; ny, nx = (s // 10 * 10 for s in a.shape); b = a[:ny, :nx].reshape(ny // 10, 10, nx // 10, 10)
    np.savez_compressed(O / f"over30_{k}.npz", mean=np.round(b.mean((1, 3)), 2).astype("f2"), share30=(100 * (b >= .3).mean((1, 3))).astype("u1"), left=t.c, top=t.f)
    yy = t.f - 15 - 30 * np.arange(ny // 10); xx = t.c + 15 + 30 * np.arange(nx // 10); G = np.meshgrid(xx, yy); lc = cover(*G); inside = rasterize([(g, 1) for g in county.geometry], lc.shape, transform=rasterio.Affine(30, 0, t.c, 0, -30, t.f)) > 0
    land = inside & (lc != 11) & (lc > 0); dry = land & ~np.isin(lc, (90, 95)); cs = {}
    for n, m in (("land", land), ("land without wetland", dry), ("built-up", inside & np.isin(lc, (21, 22, 23, 24)))):
        cs[n] = dict(km2=float(m.sum() * 900 / 1e6), **{f"share_{int(q * 100)}cm": float((b >= q).mean((1, 3))[m].mean()) for q in (.02, .15, .3, 1.)})
    for no, g in zip(roads["NO"], roads.geometry):
        x0, y0, x1, y1 = g.bounds; c0, r0 = int((x0 - t.c) // 3) - 1, int((t.f - y1) // 3) - 1; c1, r1 = int((x1 - t.c) // 3) + 2, int((t.f - y0) // 3) + 2; c0, r0 = max(c0, 0), max(r0, 0); w = a[r0:r1, c0:c1]
        if not w.size: continue
        tt = rasterio.Affine(3, 0, t.c + 3 * c0, 0, -3, t.f - 3 * r0); m = rasterize([(g, 1)], w.shape, transform=tt) > 0; v = w[m]
        lab, n = nd.label(m & (w >= .3), np.ones((3, 3))); long = [max(s[0].stop - s[0].start, s[1].stop - s[1].start) * 3 for s in nd.find_objects(lab)]; top = np.sort(v)[::-1]
        r, c = np.nonzero(m & (w >= 1)); l = cover(tt.c + 3 * c + 1.5, tt.f - 3 * r - 1.5)
        rows.append(dict(storm=k, no=no, cells=int(m.sum()), top=float(top[0]) if len(v) else 0, top20=float(top[:20].mean()) if len(v) else 0, middle=float(np.median(v)) if len(v) else 0, share2=float((v >= .02).mean()), share15=float((v >= .15).mean()), share30=float((v >= .3).mean()), pools=n, longest_pool_m=max(long, default=0), all_pool_m=sum(long), deep1=int((v >= 1).sum()), deep1_on_open_water=int((l == 11).sum())))
    return k, cs, rows

if __name__ == "__main__":
    C, L = {}, []
    with ProcessPoolExecutor(3) as ex:
        for k, c, r in ex.map(one, MAPS.items()): C[k] = c; L += r; print(k, json.dumps(c), flush=True)
    L = pd.DataFrame(L); L.to_csv(O / "links.csv.gz", index=False, float_format="%.3f"); (O / "county.json").write_text(json.dumps(C, indent=1))
    # cell by cell: does a bigger storm ever give less water? what does the surge add?
    o = {k: rasterio.open(find(f)) for k, f in MAPS.items()}; S = {}
    for a, b in (("c10", "c50"), ("c50", "c100"), ("r10", "c10"), ("c5", "c10")):
        w = np.zeros(6)
        for r in range(0, SH[0], 2000):
            win = Window(0, r, SH[1], min(2000, SH[0] - r)); p, q = (np.where((v := o[k].read(1, window=win)) < 0, 0, v) for k in (a, b)); wet = (p >= .02) | (q >= .02); w += [wet.sum(), (q < p - .05).sum(), (q > p + .05).sum(), ((p >= .3) & (q < .3)).sum(), ((p < .3) & (q >= .3)).sum(), (p >= .3).sum()]
        S[f"{a} to {b}"] = dict(zip(("wet", "less by 5 cm", "more by 5 cm", "falls under 30", "rises over 30", "over 30 in first"), map(int, w)))
    (O / "pairs.json").write_text(json.dumps(S, indent=1)); print(json.dumps(S, indent=1))
    # windows for pictures: the deepest links of the 5-year storm, and the busiest wet ones
    V = L[L.storm == "r10"].merge(roads[["NO", "VOLVEHPR_1", "R_VOLVEH_5"]], left_on="no", right_on="NO"); V["cars"] = V.VOLVEHPR_1 + V.R_VOLVEH_5; pick = list(V.nlargest(6, "deep1").no) + list(V[(V.share30 > .02) & (V.share30 < .3)].nlargest(6, "cars").no); wins = {}
    for no in dict.fromkeys(pick):
        g = roads[roads.NO == no].geometry.iloc[0]; x0, y0, x1, y1 = g.bounds; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; h = 900; a = o["r10"].read(1, window=from_bounds(cx - h, cy - h, cx + h, cy + h, TR), boundless=True, fill_value=0); wins[f"d{no}"] = np.round(np.maximum(a, 0), 2).astype("f2"); wins[f"b{no}"] = np.array([cx - h, cx + h, cy - h, cy + h])
    np.savez_compressed(O / "windows.npz", **wins); roads[["NO", "TYPENO", "NUMLANES", "VOLVEHPR_1", "R_VOLVEH_5", "geometry"]].to_file(O / "roads.gpkg", driver="GPKG"); county[["geometry"]].simplify(20).to_file(O / "county.geojson", driver="GeoJSON")
