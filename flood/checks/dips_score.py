"""D5: every street sag as a bucket, with real runoff (rules/dips.md). Run once."""
import json,glob,csv,sys,numpy as np
sys.path.insert(0,'.'); from flood import score as F; from flood.pieces import ground as G, dips as P
from scipy.spatial import cKDTree
from pyproj import Transformer
MET=json.load(open('work/ground/chosen.json'))   # {"p":[room,shape,drain]} of the chosen store method
C={x['road']:x for f in sorted(glob.glob('work/dips/c_*.json')) for x in json.load(open(f))}
DR={int(r['road']):float(r['pipe_mm_h']) for r in csv.DictReader(open('./flood/data/road_drains.csv'))}
rows=[(r,d) for r,x in C.items() for d in x.get('dips',[]) if d['above']<=.5]; road=np.array([r for r,_ in rows]); xy=np.array([(d['x'],d['y']) for _,d in rows]); g=lambda k:np.array([d[k] for _,d in rows],float)
mm=np.array([[np.nan if v is None else v for v in d['mm']] for _,d in rows],float); ha,paved,aws,deep=g('ha'),g('paved'),g('aws'),g('deep'); pipe=np.array([DR.get(r,148.) for r in road])
b=np.load('work/drains/basins.npy'); b=np.unique(np.round(b/2)*2,axis=0); t=cKDTree(b); near=np.array([len(q) for q in t.query_ball_point(xy,10)]); far=t.query(xy)[0]; basins=np.where(far>300,2,np.maximum(near,1)); print(len(rows),'sags on',len(set(road)),'roads; with mapped basins near',(near>0).mean().round(2),'unmapped',(far>300).mean().round(2))
lo,la=Transformer.from_crs(26986,4326,always_xy=True).transform(xy[:,0],xy[:,1]); room=np.maximum(aws,40)*MET['p'][0]
def storm(s):
    import os
    z=np.load(f'work/rain/storms/{s}.npz'); f=f'work/rain/before/{s}.npz'; i=np.abs(z['lat'][:,None]-la).argmin(0); j=np.abs(z['lon'][:,None]-lo).argmin(0)
    if os.path.exists(f):
        q=np.load(f); r=q['rain'][:,i,j].astype(float); T=q['temp'][:,i,j].astype(float); S=q['sun'][:,i,j].astype(float); n=1440
    else: r=z['mm'][:,i,j].astype(float); T=np.full(r.shape,15.); S=np.zeros(r.shape); n=0; T0m=int(str(z['t0'])[5:7])
    w,_=G.snow(r,T); wet0=.6 if n else MET['usual_wetness'][str(T0m)]; soil,wt=G.store(w,T,S,room,shape=MET['p'][1],drain=MET['p'][2],start=wet0); pv=G.paved_runoff(w); d,p=P.fill(ha,paved,mm,deep,basins,pipe,pv[n:],soil[n:]); return d,p
def model(t):
    M={}
    for s,X in t['storms'].items():
        d,p=storm(s); v={}
        for r in X['roads']: x=C.get(r); v[r]=-3. if not x or not x['seen'] else -2+min(x['deep'],.9)
        best={}
        for r,dd,pp in zip(road,d,p): q=dd if dd>0 else -1+min(pp,1)*.999; best[r]=max(best.get(r,-9),q)
        for r in X['roads']:
            if r in best: v[r]=best[r]
        M[s]=v; print(s,'roads over 15 cm',round(100*np.mean([v[r]>.15 for r in X['roads']]),1),'%, over 5 cm',round(100*np.mean([v[r]>.05 for r in X['roads']]),1),'%',flush=True)
    return M
if __name__=='__main__':
    t=F.truth('open'); M=model(t); old=F.load_model('old_model',t); print(F.report('D5',t,M,old))
    rk=lambda v:dict(zip(v,np.argsort(np.argsort(list(v.values())))/len(v))); mix={s:{r:(a[r]+c[r])/2 for r in a} for s in M for a,c in [(rk(M[s]),rk({r:old[s][r] for r in M[s]}))]}; print(F.report('average of D5 and old',t,mix,old))
    np.savez_compressed('work/dips/d5.npz',**{f'{s}/{k}':v for s,m in M.items() for k,v in(('road',np.array(list(m),'i4')),('value',np.array(list(m.values()))))})
