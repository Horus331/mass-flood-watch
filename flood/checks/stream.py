"""One whole basin, one real storm, against its river gauge. Runoff is scaled to the measured volume, so only the movement is tested. python basin.py SITE STORM K HOURS"""
import sys,json,os,time,numpy as np,datetime as D
sys.path.insert(0,'.'); os.environ['FLOOD_TILES']='work/dips/t1'
from flood import water; from flood.pieces import terrain as T, ground as G; from pyproj import Transformer
site,storm,k,H=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); g=json.load(open('./flood/data/usgs_basins.json'))[site]['geometry']
x0,y0,w,h=T.box(g,step=2*k*10); nx,ny=w//2,h//2; Z=T.mosaic(x0,y0,nx,ny); Z,n=T.openings(Z,x0,y0); m=T.inside(g,x0,y0,nx,ny,2); from scipy.ndimage import binary_dilation
print('squares',nx//k*(ny//k),'km2',m.sum()*4/1e6,'crossings cut',n,'no lidar',float(np.isnan(Z[m]).mean()),flush=True); Zm,nh=T.hidden_culverts(np.where(m,Z,np.nan),T.roads(x0,y0,nx,ny)); print('hidden culverts cut',nh)
F=np.load('./flood/data/usgs_flow.npz'); v=F[site]; t=int(F['t0'])+3600*np.arange(len(v)); ok=np.isfinite(v); t,v=t[ok],v[ok]
r=np.load(f'work/rain/before/{storm}.npz'); s=np.load(f'work/rain/storms/{storm}.npz'); t0=D.datetime.fromisoformat(str(s['t0'])).replace(tzinfo=D.timezone.utc).timestamp()-3600
M,N=ny//k,nx//k; cx,cy=np.meshgrid(x0+(np.arange(N)+.5)*2*k,y0+(np.arange(M)+.5)*2*k); lo,la=Transformer.from_crs(6348,4326,always_xy=True).transform(cx.ravel(),cy.ravel()); iy=np.abs(s['lat'][:,None]-la).argmin(0); ix=np.abs(s['lon'][:,None]-lo).argmin(0)
so=np.load('work/ground/soil20.npz'); X,Y=Transformer.from_crs(6348,26986,always_xy=True).transform(cx.ravel(),cy.ravel()); B=so['box']; c=np.clip(((X-B[0])//20).astype(int),0,so['imp'].shape[1]-1); rr=np.clip(((Y-B[1])//20).astype(int),0,so['imp'].shape[0]-1); from scipy.ndimage import uniform_filter; I=so['imp'][::-1]/100.; imp=I[rr,c]*np.minimum(1,.1*np.sqrt(np.maximum(uniform_filter(I.astype('f4'),25)[rr,c]*100,0))); aws=np.maximum(so['aws'][::-1][rr,c],0)*10
inn=np.isfinite(Zm).reshape(ny,nx)[:M*k,:N*k].reshape(M,k,N,k).any((1,3)).ravel(); L=len(r['rain'])-1440; run=np.zeros((H,M*N),'f4'); RR=np.zeros((L,M*N),'f4'); A=[r[n].astype(float) for n in('rain','temp','sun')]
for cc in np.array_split(np.nonzero(inn)[0],max(inn.sum()//8000,1)):
    p,te,su=[q[:,iy[cc],ix[cc]] for q in A]; p,_=G.snow(p,te); soil,_=G.store(p,te,su,np.maximum(aws[cc],60)); u=(imp[cc]*G.paved_runoff(p)+(1-imp[cc])*soil)[1440:]; RR[:,cc]=p[1440:]; n=min(L,H); run[:n,cc]=u[:n]
land=np.isfinite(Zm).reshape(ny,nx)[:M*k,:N*k].reshape(M,k,N,k).mean((1,3)); run=run.reshape(H,M,N)*land; area=land.sum()*(2*k)**2
i=(t>=t0)&(t<=t0+H*3600); hh=(t[i]-t0)/3600; base=v[i][0]+.000546*area/1e6*hh; quick=np.maximum(v[i]-base,0); vol=np.trapezoid(quick,hh*3600); have=run.sum()*(2*k)**2/1e3; print('rain mm',float((RR.reshape(-1,M,N)*land).sum()*(2*k)**2/area),'measured quick mm',vol/area*1e3,'model runoff before scaling mm',have/area*1e3,flush=True); run*=vol/have
PP,at=T.street_drains(Zm,T.roads(x0,y0,nx,ny),k); print('street drains',len(PP),flush=True)
SC=len(sys.argv)<6
if not SC: run*=have/vol
grid=water.prepare(Zm[:M*k,:N*k],k=k,rough=.08); low=grid['s'][...,0]; 
# outlet: the square nearest the gauge at the edge of the basin with the lowest ground
o=np.unravel_index(np.where(land>0,low,9e9).argmin(),low.shape); sink=np.zeros((M,N),'f4'); a,b=o; sink[max(a-1,0):a+2,max(b-1,0):b+2]=1e7; print('outlet',o,low[o],flush=True)
V=None; out=[]; tk=0; tt=time.time()
V=np.zeros((M,N))
for hr in range(H):
    z=water.run(grid,run[hr:hr+1] if hr<len(run) else run[:1]*0,1,sink=sink,pipes=PP,pipe_m3s=np.full(len(PP),.03),start=V,open_edge=False); V=z['left']; tk=z['taken'].sum()*(2*k)**2/3600; out.append(tk); car=globals().get('car',0)+z['carried'].sum(); print(hr+1,'flow',round(tk,2),'measured',round(float(np.interp(hr+.5,hh,quick)),2),'steps',z['steps'],'s',round(time.time()-tt),'bal %.0e'%z['balance'],flush=True)
np.savez(f'basin_{site}_{storm}_{k}{"" if SC else "_raw"}.npz',model=out,hh=hh,quick=quick)

print('held on the ground at the end mm',V.sum()*(2*k)**2/area*1e3,'carried by street drains mm',car/area*1e3,'out mm',sum(out)*3600/area*1e3); m_=np.array(out); q_=np.interp(np.arange(H)+.5,hh,quick); print('peak model',m_.max().round(2),'at',m_.argmax()+1,'measured',q_.max().round(2),'at',q_.argmax()+1,'fit (Nash)',round(1-((m_-q_)**2).sum()/((q_-q_.mean())**2).sum(),2))
