"""Basin-average hourly rain, temperature, sunlight (AORC) for every gauge basin. python pull2.py YEAR"""
import sys,s3fs,zarr,numpy as np,json
from shapely.geometry import shape,Point
from shapely.prepared import prep
y=int(sys.argv[1]); fs=s3fs.S3FileSystem(anon=True,config_kwargs=dict(max_pool_connections=50)); z=zarr.open_consolidated(s3fs.S3Map(f'noaa-nws-aorc-v1-1-1km/{y}.zarr',s3=fs),mode='r'); la=z['latitude'][:];lo=z['longitude'][:]
B={k:shape(v['geometry']) for k,v in json.load(open('./flood/data/usgs_basins.json')).items() if v['geometry']}
b=np.array([g.bounds for g in B.values()]); i0,i1=np.searchsorted(la,[b[:,1].min()-.02,b[:,3].max()+.02]); j0,j1=np.searchsorted(lo,[b[:,0].min()-.02,b[:,2].max()+.02]); LO,LA=np.meshgrid(lo[j0:j1],la[i0:i1]); W=[]
for g in B.values():
    p=prep(g); m=np.array([p.contains(Point(x,yy)) for x,yy in zip(LO.ravel(),LA.ravel())],float)
    if m.sum()<4: c=g.centroid; m=(np.hypot(LO.ravel()-c.x,LA.ravel()-c.y)<.02).astype(float)
    W.append(m/m.sum())
W=np.array(W,'f4'); T=z['time'][:].astype('int64'); out=dict(time=T,site=np.array(list(B)))
for v in('APCP_surface','TMP_2maboveground','DSWRF_surface'):
    a=z[v]; sc=float(a.attrs.get('scale_factor',1)); of=float(a.attrs.get('add_offset',0)); o=np.zeros((len(T),len(B)),'f4')
    for h in range(0,len(T),720):
        x=a[h:h+720,i0:i1,j0:j1].astype('f4'); x[x<-3e4]=0; o[h:h+720]=(x.reshape(len(x),-1)@W.T)*sc+of
    out[v]=o
np.savez(f'm_{y}.npz',**out); print(y,out['APCP_surface'].sum(0).round()[:6])
