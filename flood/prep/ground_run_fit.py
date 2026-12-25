import fit as X, numpy as np, pandas as pd, json, itertools, sys, os
from multiprocessing import Pool; import warnings; warnings.filterwarnings('ignore')
from flood.pieces import ground as G
CN={1:30,2:55,3:70,4:77,5:55,6:66,7:74}   # woods and grass in fair to good shape, by soil group
def prep():
    T,S,M,Q,B=X.load(); d=[X.P(t if t.endswith('Z') else t+':00Z' if len(t)==16 else t+'Z') for t in json.load(open('sealed_dates.json')).values()]
    fz=json.load(open(X.R+'docs/proto/events/FROZEN_FINAL.json'))['storms']; d+=[X.P(f'{s[2:6]}-{s[6:8]}-{s[8:10]}T12:00Z') for s in fz]+[X.P(t+'T12:00Z') for t in('2015-08-15','2018-08-04','2018-08-11','2018-08-18','2020-08-23','2020-08-27','2020-08-29','2018-07-17','2018-07-26','2016-10-21')]
    blank=np.zeros(len(T),bool)
    for t in d: blank|=np.abs(T-t)<=3*86400+43200
    # Aug 2021 and Sep 2023 are open (tuning) storms, kept
    E=X.storms(T,S,M,Q,B,blank); E['cold']=E.month.isin([11,12,1,2,3,4,5]); E['big']=E.rain>=40; E['ratio']=E.quick/E.rain; g=sorted(E.site.unique()); E['new_gauge']=E.site.map({s:i%3==2 for i,s in enumerate(g)}); E['fit']=(E.year<=2021)&~E.new_gauge
    print('hours blanked',blank.mean().round(3),'gauges',len(g),'of',len(S),'storms',len(E)); print(B.loc[g,['name','km2','cov','tia','eia','aws','ksat','water']].round(2).to_string()); print(E.groupby(['cold','big']).agg(n=('rain','size'),rain=('rain','median'),river=('quick','median'),share=('ratio','median')).round(2)); return T,S,M,Q,B,E,g
def model(name,p,W,B,g):
    r,t,sun,w,eia,s_cn,aws,ks,cnA,tia=W; pv=G.paved_runoff(w)
    if name=='A': return G.old_model(w,cnA,tia)
    if name=='B': soil=G.curve_number(w,s_cn*p[0],first=p[1],dry_gain=p[2])
    if name=='C': soil=G.green_ampt(w,ks*p[0],deficit=p[1],recover_h=p[2])
    if name=='D': soil=G.store(w,t,sun,aws*p[0],shape=p[1],drain=p[2])[0]
    return eia*pv+(1-eia)*soil
def job(a):
    n,p=a; m=model(n,p,W_,B_,g_); c=np.vstack([np.zeros(m.shape[1]),np.cumsum(m,0)]); j=E_.site.map({s:i for i,s in enumerate(g_)}).to_numpy(); return n,p,c[E_.i1.to_numpy(),j]-c[E_.i0.to_numpy(),j]
def say(E,m,t):
    e=E.assign(m=m,q=np.log((m+1)/(E.quick+1))); e['r']=e.m/np.maximum(e.quick,.3); out=dict(n=len(e),err=e.q.abs().mean(),ratio=float(np.median((e.m+1)/(e.quick+1))),total=e.m.sum()/e.quick.sum())
    G4={f"{'cold' if c else 'warm'} {'40+' if b else '<40'}":(len(x),round(float(np.median((x.m+1)/(x.quick+1))),2),round(float(x.m.sum()/x.quick.sum()),2)) for (c,b),x in e.groupby(['cold','big'])}; print(f'  {t:28s} n {len(e):4d} error {out["err"]:.3f} middle ratio {out["ratio"]:.2f} total ratio {out["total"]:.2f}',G4); return out
if __name__=='__main__':
    T,S,M,Q,B,E,g=prep(); ix=[S.index(s) for s in g]; b=B.loc[g]; rain=M['APCP_surface'][:,ix].astype(float); t=M['TMP_2maboveground'][:,ix].astype(float)-273.15; sun=M['DSWRF_surface'][:,ix].astype(float); w,_=G.snow(rain,t)
    F=np.array([[b.loc[s,f'g{i}'] for i in range(1,8)] for s in g]); cn=(F*np.array([CN[i] for i in range(1,8)])).sum(1)/F.sum(1); s_cn=25400/cn-254; ks=np.clip(b.ksat.to_numpy()*3.6,.5,200)
    W_=(rain,t,sun,w,b.eia.to_numpy(),s_cn,b.aws.to_numpy(),ks,cn,b.tia.to_numpy()); B_,g_,E_=b,g,E; import pickle; pickle.dump((W_,E,b,g),open('fitdata.pkl','wb'))
    grid=[('A',())]+[('B',p) for p in itertools.product((.5,1,2),(.05,.2),(0,1,2))]+[('C',p) for p in itertools.product((.03,.1,.3,1),(.1,.3),(24,96))]+[('D',p) for p in itertools.product((.5,1,1.5,2.5),(.1,.3,.8),(.05,.2,.6))]
    with Pool(4) as pool: R=pool.map(job,grid,chunksize=1)
    pickle.dump(R,open('grid.pkl','wb')); f=E.fit.to_numpy()
    for n in 'ABCD':
        q=[(np.abs(np.log((m[f]+1)/(E.quick[f]+1))).mean(),p,m) for k,p,m in R if k==n]; q.sort(key=lambda x:x[0]); err,p,m=q[0]; print(n,'best',p,'next',[(round(x[0],3),x[1]) for x in q[1:4]]); say(E[f],m[f],'fitted storms')
        k=(E.year>=2022).to_numpy(); say(E[k],m[k],'later years, all gauges'); k=E.new_gauge.to_numpy(); say(E[k],m[k],'gauges never fitted')
