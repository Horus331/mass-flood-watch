import json,pickle,numpy as np,os,sys,csv
os.environ['NORTHUP']='1'; sys.path.insert(0,'work/drains'); import capacity as C
from scipy.spatial import cKDTree
R=pickle.load(open('work/drains/cap.pkl','rb')); P=[];V=[];Tn=[]
for n,r in R.items():
    if r['sized'].mean()<.25: continue
    for i,l in enumerate(r['L']):
        for t in np.arange(0,l.length+5,10): q=l.interpolate(min(t,l.length)); P.append((q.x,q.y)); V.append(min(r['raw'][i],2000))
K=cKDTree(np.array(P)); V=np.array(V); print(len(P))
g=json.load(open('docs/graph_segments.json'))['geo']; out=[]
from shapely.geometry import LineString
for s,geo in enumerate(g):
    q=[]
    for p in (geo if isinstance(geo[0],list) else [geo]):
        a=np.array(p); X,Y=C.to.transform(np.cumsum(a[0::2])/1e5,np.cumsum(a[1::2])/1e5)
        if len(X)<2: q.append((X[0],Y[0])); continue
        l=LineString(np.c_[X,Y]); q+= [l.interpolate(t).coords[0] for t in np.arange(0,l.length+1,10)]
    q=np.array(q); d,k=K.query(q,distance_upper_bound=30); ok=np.isfinite(d); m=q.mean(0); c=np.clip(((m-C.BX[:2])/20).astype(int),0,[C.UNI.shape[1]-1,C.UNI.shape[0]-1]); pave=float(C.UNI[c[1],c[0]])
    if ok.mean()>=.5: out.append((s,round(float(np.percentile(V[k[ok]],25))),'mapped',round(pave,3)))
    else: out.append((s,[213,148,88][int(np.digitize(pave,[.1,.3]))],'standard',round(pave,3)))
print(len(out),sum(o[2]=='mapped' for o in out)); csv.writer(open('work/drains/road_drains.csv','w')).writerows([('road','pipe_mm_h','source','paved')]+out)
v=np.array([o[1] for o in out if o[2]=='mapped']); print(np.percentile(v,[5,10,25,50,75]))
