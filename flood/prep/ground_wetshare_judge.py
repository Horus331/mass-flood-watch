"""The one judging of the wet share, on October 2007 to 2013. Rule: rules/ground.md, "A wet share that grows". python wetshare_judge.py check (2014 to 2025 again, must give the known numbers) | judge"""
import sys, glob, pickle, json, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
from scipy.signal import lfilter
from flood.pieces import ground as G
import fit as X
which=sys.argv[1]; R0='/home/user/mass-flood-watch/'; P=pickle.load(open('squares.pkl','rb')); _,E0,b,g=pickle.load(open('fitdata.pkl','rb')); DAM=['01172500','01173000','01173180','01095375']; NOW=((1,.03,.1),0); NEW=((2,.01,.03),.04); line=.000546*3.6
files,flow=(sorted(glob.glob('../early/m_20*.npz')),R0+'flood/data/usgs_early.npz') if which=='judge' else (sorted(glob.glob('../m_20*.npz')),R0+'flood/data/usgs_flow.npz')
Y=[np.load(f) for f in files]; T=np.concatenate([y['time'] for y in Y]).astype('int64'); S=[str(x) for x in Y[0]['site']]; F=np.load(flow); use=[s for s in g if s not in DAM] if which=='judge' else list(g); ix=[S.index(s) for s in use]
met=lambda v:np.concatenate([y[v] for y in Y])[:,ix].astype(float); rain,tc,sun=met('APCP_surface'),met('TMP_2maboveground')-273.15,met('DSWRF_surface'); k=((T-int(F['t0']))//3600).astype(int); Q=np.full((len(T),len(use)),np.nan)
for j,s in enumerate(use): f=F[s]; ok=(k>=0)&(k<len(f)); Q[ok,j]=f[k[ok]]
B=pd.DataFrame(dict(km2=b.km2,cov=1.,km2_usgs=b.km2,name='x')).loc[use]; km2=B.km2.to_numpy()
if which=='judge':
    E=X.storms(T,use,dict(APCP_surface=rain,TMP_2maboveground=tc+273.15),Q,B,np.zeros(len(T),bool)); E['cold']=E.month.isin([11,12,1,2,3,4,5]); E['big']=E.rain>=40; E['fit']=True
else: E=E0.reset_index(drop=True)
J=E.site.map({s:i for i,s in enumerate(use)}).to_numpy(); H=len(T); first,last=E.i0.to_numpy()-1,np.minimum(np.maximum(E.i1.to_numpy(),E.e.to_numpy()+25) if 'e' in E else E.i1.to_numpy(),H-1)
w,_=G.snow(rain,tc); row=[g.index(s) for s in use]; pav=G.paved_runoff(w)*P['pav'][row]; keep=P['keep'][row]; r,F_=P['way']['group']; F_=F_[row]; share=F_.sum(1); q=Q/km2; med=pd.Series(np.nanmedian(q,1)); r0=np.array([np.nanmedian(q[max(a,0)]) for a in first]); r0=np.where(np.isfinite(r0),r0,.0085)/.0085
def river():
    o=[]
    for a,z,j in zip(first,last,J): f=pd.Series(Q[a:z+1,j]).interpolate(limit_direction='both').to_numpy(); o.append(np.maximum(f-f[0]-.000546*km2[j]*np.arange(len(f)),0).sum()*3.6/km2[j])
    return np.array(o)
def model(p,c):
    (m,s,d)=p; j,n=np.nonzero(F_>1e-4); a_,_=G.store(w[:,j],tc[:,j],sun[:,j],r[n]*m,shape=s,drain=d); so=np.zeros(w.shape)
    for a,(x,y) in enumerate(zip(j,n)): so[:,x]+=a_[:,a]*F_[x,y]
    o=np.zeros(len(E))
    for i,(a,z,j) in enumerate(zip(first,last,J)): v=min(c*r0[i],.5); pre=max(a-200,0); x=(1-v)*so[a:z+1,j]+v*w[a:z+1,j]*share[j]+pav[a:z+1,j]; full=np.concatenate([so[pre:a,j]+pav[pre:a,j],x]); kk=keep[j]; f=lfilter([1-kk],[1,-kk],full)[a-pre:]; o[i]=np.maximum(f-f[0]-line*np.arange(len(f)),0).sum()
    return o
riv=river(); use_=(~E.site.isin(DAM)&E.fit).to_numpy()&np.isfinite(riv); print(use_.sum(),'storms at',E.site[use_].nunique(),'rivers')
for name,(p,c) in (('now',NOW),('wet share',NEW)):
    m=model(p,c); q_=np.log((m+1)/(riv+1)); e=lambda k:f'error {np.abs(q_[k]).mean():.4f} middle {np.exp(np.median(q_[k])):.2f} total {m[k].sum()/riv[k].sum():.2f} n {k.sum()}'; print(name,p,c,'| all',e(use_))
    for cold in (False,True):
        for big in (False,True): k_=use_&(E.cold==cold).to_numpy()&(E.big==big).to_numpy(); print('   ','cold' if cold else 'warm','40+' if big else '<40',e(k_))
    k_=use_&E.big.to_numpy(); print('    big',e(k_)); k_=use_&E.month.isin([3,4,5]).to_numpy(); print('    March to May',e(k_))
