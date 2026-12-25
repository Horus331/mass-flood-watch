import sys,os,io,json,subprocess,zipfile,numpy as np,rasterio,shapefile,glob
from multiprocessing import Pool
sys.path.insert(0,'/home/user/work'); W='work/'
L=W+'dips/list.json'
if not os.path.exists(L):
    import contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        src=open(W+'lidcov.py').read().split('import glob')[0]; ns={}; os.chdir(W); exec(src,ns)
    d=ns['d3'].buffer(300); r=shapefile.Reader(glob.glob(W+'lidx/*.shp')[0]); F=[f[0] for f in r.fields[1:]]; from shapely.geometry import shape
    o=[dict(zip(F,s.record)) for s in r.iterShapeRecords() if shape(s.shape.__geo_interface__).intersects(d)]; json.dump([x for x in o if '2021' in x['AREA_NAME']],open(L,'w'))
def one(x):
    n=x['TILENAME']; o=W+f'dips/t1/{n}.npz'
    if os.path.exists(o): return 0
    z=W+f'dips/{n}.zip'
    for k in range(3):
        if subprocess.run(['curl','-sS','-m','120','-o',z,x['DEM_URL']]).returncode==0: break
    try:
        with zipfile.ZipFile(z) as q: b=q.read(f'be_{n}.tif')
        with rasterio.MemoryFile(b) as m, m.open() as d: A=d.read(1).astype('f4'); nd=d.nodata; B=d.bounds; e=d.crs.to_epsg()
        A[(A<-100)|(A>3000)]=np.nan
        if nd is not None: A[A==nd]=np.nan
        s=A.shape; A=np.nanmean(A[:s[0]//2*2,:s[1]//2*2].reshape(s[0]//2,2,s[1]//2,2),axis=(1,3)); np.savez_compressed(o,cm=np.where(np.isnan(A),-32768,np.round(A*50)-0).astype('i4').astype('i2') if np.nanmax(A)<650 else np.zeros(1),b=np.array([B.left,B.bottom,B.right,B.top]),e=e)
        return 0
    except Exception as ex: print(n,repr(ex)[:100],flush=True); return 1
    finally:
        if os.path.exists(z): os.remove(z)
if __name__=='__main__':
    T=json.load(open(L)); print(len(T),flush=True)
    import warnings; warnings.filterwarnings('ignore')
    with Pool(8) as p:
        for i,_ in enumerate(p.imap_unordered(one,T)):
            if i%100==0: print(i,flush=True)
