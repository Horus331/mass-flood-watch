# noisy training classes from today's maps on a 8 m grid over the District: 1 marsh or swamp, 2 open water, 3 dry, 4 stream outside wetland; 0 unused
import geopandas as gpd,numpy as np,cv2
from rasterio.features import rasterize
from rasterio.transform import from_origin
O='/root/w/out/';t=gpd.read_file(O+'towns.gpkg');b=t.total_bounds;X0,Y0,X1,Y1=[int(np.floor(v/1000)*1000) for v in b];X0-=3000;Y0-=3000;X1+=4000;Y1+=4000;R=8;S=((Y1-Y0)//R,(X1-X0)//R);T=from_origin(X0,Y1,R,R)
ras=lambda g,buf=0:rasterize(((x,1) for x in (g.buffer(buf) if buf else g.geometry) if not x.is_empty),S,transform=T,dtype='uint8')
if __name__=='__main__':
    d=gpd.read_file(O+'dep.gpkg');w=ras(d[d.IT_VALDESC!='OPEN WATER']);o=ras(d[d.IT_VALDESC=='OPEN WATER']);n=gpd.read_file(O+'nwi.gpkg');nw=ras(n[n.WET_TYPE.str.contains('Wetland')]);s=gpd.read_file(O+'soil.gpkg');hy=ras(s[s.DRAINCLASS.isin(['Very poorly drained','Poorly drained'])])
    a=gpd.read_file('/root/dl/x/hydro25k/HYDRO25K_ARC.shp',bbox=(X0,Y0,X1,Y1));print(a.ARC_CODE.value_counts().to_dict());st=ras(a[a.ARC_CODE.isin([1,2,3,4,5,6,7,8])],12)
    e=lambda m,r:cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)));g=lambda m,r:cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))
    any_=(w|o|nw|hy);L=np.zeros(S,'u1');L[e(w&nw,5)>0]=1;L[e(o,5)>0]=2;L[(g(any_|st,12)==0)]=3;L[(st>0)&(g(any_,8)==0)]=4
    np.savez_compressed(O+'lab8.npz',L=L,w=w,o=o,nw=nw,hy=hy,st=st);print(S,np.bincount(L.ravel()))
