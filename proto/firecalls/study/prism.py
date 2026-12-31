import json,gzip,numpy as np,pandas as pd
G=json.load(gzip.open('priv/d/side_rain/prism_daily.json.gz','rt')); m=G['meta']; print(m.keys())
lat=np.array(m['lat']); lon=np.array(m['lon']); print(lat.shape,lat[0][:2],lat[-1][:2],lon[0][:3])
days=[];A=[]
for y in range(2014,2026):
    for d,a in G[str(y)]: days.append(d); A.append(np.array(a,float))
A=np.array(A,np.float32); A[A<0]=np.nan; print(A.shape,np.nanmax(A)); np.savez_compressed('priv/prism.npz',days=np.array(days),p=A*25.4,lat=lat,lon=lon)
