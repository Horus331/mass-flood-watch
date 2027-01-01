"""List what is inside the public Texas State record (Zenodo 25303848) and describe every file. Reads only; runs none of their code."""
import sys, json, hashlib, zipfile, pathlib, urllib.request
W, OUT = map(pathlib.Path, sys.argv[1:3])
X = W / "x"; X.mkdir(exist_ok=True); R = X.resolve()
todo = list((W / "zip").rglob("*.zip"))
while todo:
    z = todo.pop(0); D = X if z.is_relative_to(W / "zip") else z.with_suffix(""); print("\nZIP", z.name)
    with zipfile.ZipFile(z) as Z:
        for i in Z.infolist():
            print("%12d  %s" % (i.file_size, i.filename))
            assert (D / i.filename).resolve().is_relative_to(R)
        Z.extractall(D); todo += [D / i.filename for i in Z.infolist() if i.filename.lower().endswith(".zip")]
T = OUT / "text"; T.mkdir(exist_ok=True)
import rasterio, geopandas as gpd, pandas as pd, h5py
for k, v in (("width", 220), ("max_columns", 200), ("max_rows", 250), ("max_colwidth", 60)): pd.set_option("display." + k, v)
for p in sorted(X.rglob("*")):
    if not p.is_file() or p.suffix.lower() == ".zip": continue
    s, rel = p.suffix.lower(), p.relative_to(X)
    print("\n=====", rel, p.stat().st_size)
    try:
        if s in (".md", ".txt", ".py", ".r", ".rmd", ".ipynb", ".json", ".xml", ".prj", ".cpg", ".qmd", ".html", ".dat", ".hms", ".basin", ".met", ".control") and p.stat().st_size < 3e6:
            t = p.read_text(errors="replace")
            if s == ".ipynb":
                nb = json.loads(t); t = ""
                for k, c in enumerate(nb["cells"]):
                    t += f"\n### [{k}] {c['cell_type']}\n" + "".join(c["source"])
                    for o in c.get("outputs", []):
                        x = "".join(o.get("text", []) or o.get("data", {}).get("text/plain", []))
                        if x: t += "\n--- output\n" + x[:3000]
            (T / (str(rel).replace("/", "__") + ".txt")).write_text(t[:400000]); print("text saved, chars", len(t))
        elif s in (".tif", ".tiff", ".img", ".vrt"):
            with rasterio.open(p) as d: print(d.driver, d.shape, d.res, d.crs, d.dtypes, "nodata", d.nodata, d.bounds, d.tags(), d.overviews(1))
        elif s in (".shp", ".gpkg", ".geojson", ".kml"):
            g = gpd.read_file(p); print(len(g), g.crs, g.geom_type.value_counts().to_dict(), g.total_bounds); print(g.dtypes.to_string()); print(g.drop(columns="geometry").head(3).T.to_string())
        elif s in (".csv", ".tsv"):
            d = pd.read_csv(p, low_memory=False, encoding_errors="replace"); print(d.shape); print(d.head(4).T.to_string()); print(d.describe().T.to_string())
        elif s in (".xlsx", ".xls"):
            for n, d in pd.read_excel(p, sheet_name=None, header=None).items(): print("SHEET", n, d.shape); print(d.head(12).to_string()[:6000])
        elif s in (".hdf", ".h5"):
            with h5py.File(p) as h: h.visititems(lambda n, o: print(n, getattr(o, "shape", ""), dict(o.attrs) if len(o.attrs) < 12 else "") )
    except Exception as e: print("COULD NOT READ", type(e).__name__, str(e)[:300])
