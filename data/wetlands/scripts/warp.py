# warp one sheet to 4 m EPSG:26986 inside its neat line; save RGB normalised by paper colour
import sys,rasterio,numpy as np,pandas as pd,geopandas as gpd,glob,os
sys.path.insert(0,'/root/w/s')
from crop import crop
from rasterio.features import rasterize
from rasterio.transform import from_origin
g=pd.read_pickle('/root/w/out/sheets.pkl')
def go(f):
    sid=int(f.split('_')[-2]);r=g[g.scan_id==sid].iloc[0]
    from shapely.geometry import Polygon,box
    e=np.linspace(0,1,9);w,ea,n,s=r.westbc,r.eastbc,r.northbc,r.southbc
    P=[(w+(ea-w)*t,s) for t in e]+[(ea,s+(n-s)*t) for t in e]+[(ea-(ea-w)*t,n) for t in e]+[(w,n-(n-s)*t) for t in e]
    p=gpd.GeoSeries([Polygon(P)],crs=4267).to_crs(26986).iloc[0]
    x0,y0,x1,y1=[int(np.floor(v/400)*400) for v in p.bounds];x1+=400;y1+=400
    c=crop(f,x0,y0,x1,y1,4);T=from_origin(x0,y1,4,4)
    m=rasterize([(p.buffer(-25),1)],c.shape[:2],transform=T,dtype='uint8')>0
    q=c[::7,::7][m[::7,::7]].astype('f4');br=q.sum(1);paper=np.median(q[br>np.percentile(br,80)],0).astype('f4')
    v=np.clip(c.astype('f4')/paper,0,1.15);del c;blue=np.clip((v[...,2]-v[...,0]),-.2,.8)
    np.savez('/root/w/warp/'+os.path.basename(f)[:-4]+'.npz',blue=(blue*150).astype('i1'),v=(v*200).astype('u1'),mask=m,x0=x0,y1=y1,paper=paper)
    return os.path.basename(f),paper.round(),np.percentile(blue[::5,::5][m[::5,::5]],[50,90,95,99]).round(2)
os.makedirs('/root/w/warp',exist_ok=True)
if __name__=='__main__':
    from multiprocessing import Pool
    F=sorted(sum([glob.glob('/root/dl/old/'+a) for a in sys.argv[1:]],[]));F=[f for f in F if not os.path.exists('/root/w/warp/'+os.path.basename(f)[:-4]+'.npz')]
    with Pool(3) as p:
        for o in p.imap(go,F): print(*o,flush=True)
