"""Ground losses against river gauges, by the rules in PRE_GROUND.md. Step 1: storms and measured water. Step 2: every method, fit and check."""
import json,glob,sys,os,re,pickle,datetime as dt,numpy as np,pandas as pd,itertools
from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import transform
from rasterio.features import rasterize
from rasterio.transform import from_origin
sys.path.insert(0,'.'); from flood.pieces import ground as G
R='./'; P=lambda t:int(dt.datetime.fromisoformat(t.replace('Z','+00:00')).timestamp())
def load():
    J=json.load(open(R+'flood/data/usgs_basins.json')); F=np.load(R+'flood/data/usgs_flow.npz'); Y=[np.load(f) for f in sorted(glob.glob('m_20*.npz'))]; T=np.concatenate([y['time'] for y in Y]); S=[str(x) for x in Y[0]['site']]
    M={v:np.concatenate([y[v] for y in Y]) for v in('APCP_surface','TMP_2maboveground','DSWRF_surface')}; k=((T-int(F['t0']))//3600).astype(int); Q=np.full((len(T),len(S)),np.nan,'f4')
    for j,s in enumerate(S): f=F[s]; ok=(k>=0)&(k<len(f)); Q[ok,j]=f[k[ok]]
    z=np.load('soil20.npz'); b=z['box']; ny,nx=z['imp'].shape; tr=from_origin(b[0],b[3],20,20); to=Transformer.from_crs(4326,26986,always_xy=True).transform; rows=[]
    for s in S:
        g=transform(to,shape(J[s]['geometry'])).buffer(0); m=rasterize([(g,1)],(ny,nx),transform=tr,dtype='uint8')>0; A=g.area; ok=m&(z['group']>=0); L=m&(z['group']>0)&(z['water']==0); gr=z['group'][L]; imp=z['imp'][ok]/100.
        rows.append(dict(site=s,name=J[s]['name'],km2=A/1e6,km2_usgs=J[s]['km2'],cov=ok.sum()*400/A,tia=imp.mean() if ok.any() else np.nan,water=z['water'][ok].mean() if ok.any() else np.nan,aws=z['aws'][L].mean()*10 if L.any() else np.nan,ksat=np.median(z['ksat'][L]) if L.any() else np.nan,**{f'g{i}':(gr==i).mean() if len(gr) else 0 for i in range(1,8)}))
    B=pd.DataFrame(rows).set_index('site'); B['eia']=np.minimum(B.tia,.1*(B.tia*100)**1.5/100); return T,S,M,Q,B
SKIP=['Cochituate','Clinton','Quinsigamond','East Pepperell',' DAM','French River']   # below big lakes or dams; from PRE_GROUND
def sealed():
    W=[]; 
    c=json.load(open(R+'docs/proto/obs/catalog_open.json'))
    return W
def storms(T,S,M,Q,B,blank):
    rain=M['APCP_surface']; tc=M['TMP_2maboveground']-273.15; w,sn=G.snow(rain,tc); out=[]; day=pd.DataFrame(tc).rolling(120,min_periods=1).mean().to_numpy()
    for j,s in enumerate(S):
        if not use(B,s): continue
        r=rain[:,j]; wet=r>.2; A=B.loc[s,'km2']; q=Q[:,j]; h=0; n=len(T); csum=np.cumsum(np.r_[0,wet]); last=-1
        starts=[i for i in np.nonzero(wet)[0] if i>=7 and csum[i]-csum[i-6]==0]
        for a,i in enumerate(starts):
            if i<=last: continue
            # storm end: last rain hour before the next 6 dry hours
            e=i
            while e+1<n and csum[min(e+7,n)]-csum[e+1]>0: e=int(np.nonzero(wet[e+1:e+7])[0][-1]+e+1)
            tot=r[i:e+1].sum()
            if tot<20 or blank[max(i-1,0):e+25].any() or e+25>=n: continue
            lim=e+25; f=q[i-1:lim]
            if np.isnan(f).mean()>.1 or np.isnan(f[0]): continue
            f=pd.Series(f).interpolate().to_numpy(); line=f[0]+.000546*A*np.arange(len(f)); qk=np.maximum(f-line,0); pk=int(np.argmax(qk))
            if (r[i:e+1]*(tc[i:e+1,j]<.5)).sum()/tot>=.1 or day[i,j]<=-1 or sn[i,j]>=5: continue
            z=np.nonzero(qk[pk:]<=0)[0]; end=pk+int(z[0]) if len(z) else len(f)-1
            if qk[end]>.3*max(qk.max(),1e-9): 
                # keep watching until it is back to 30 % or it rains 5 mm again (at most 5 days)
                k=lim
                while k<min(n,e+121) and r[e+1:k+1].sum()<5 and not blank[k] and np.isfinite(q[k]) and q[k]-(q[i-1]+.000546*A*(k-i+1))>.3*qk.max(): k+=1
                if k>=n or not np.isfinite(q[k]) or q[k]-(q[i-1]+.000546*A*(k-i+1))>.3*qk.max(): continue
                f=pd.Series(q[i-1:k+1]).interpolate().to_numpy(); qk=np.maximum(f-(f[0]+.000546*A*np.arange(len(f))),0); end=len(f)-1
            end=min(max(end,e-i+2),len(f)-1)                 # never stop before the last hour of rain: the river may not rise at all, the model must still be counted
            last=e; out.append(dict(site=s,e=int(e),day=str(dt.datetime.fromtimestamp(int(T[i]),dt.timezone.utc).date()),rose=bool(qk.max()>0),i0=int(i),i1=int(i-1+end+1),rain=float(tot),quick=float(qk[:end+1].sum()*3600/A/1e3),peak1=float(r[i:e+1].max()),year=int(dt.datetime.fromtimestamp(int(T[i]),dt.timezone.utc).year),month=int(dt.datetime.fromtimestamp(int(T[i]),dt.timezone.utc).month)))
    return pd.DataFrame(out)
def use(B,s): return B.loc[s,'cov']>=.9 and abs(B.loc[s,'km2']/B.loc[s,'km2_usgs']-1)<.1 and not any(k.lower() in B.loc[s,'name'].lower() for k in SKIP)
