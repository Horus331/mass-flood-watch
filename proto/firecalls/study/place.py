import pandas as pd,numpy as np,json,re,os,sys
os.chdir('/home/user/mass-flood-watch'); sys.path.insert(0,'proto'); P='priv/'
from pyproj import Transformer; from scipy.spatial import cKDTree
T=Transformer.from_crs(4326,26986,always_xy=True)
AB=dict(st='street',rd='road',ave='avenue',av='avenue',dr='drive',ln='lane',ct='court',cir='circle',blvd='boulevard',tpke='turnpike',tnpk='turnpike',pl='place',ter='terrace',terr='terrace',hwy='highway',pkwy='parkway',sq='square',rte='route',rt='route',ext='extension',ex='extension',mt='mount',wy='way',cswy='causeway',n='north',s='south',e='east',w='west',pk='pike')
def nm(s):
    w=re.sub(r"[^a-z0-9 ]"," ",str(s or '').lower().replace("'",'')).split(); return ''.join(AB.get(a,a) if (i>0 or a in 'nsew' or a in('rte','rt','mt')) else a for i,a in enumerate(w))
def net():
    f=P+'net.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    G=json.load(open('docs/graph_segments.json')); X=[];S=[]
    for i,g in enumerate(G['geo']):
        for part in g:
            x,y=part[0],part[1]; L=[(x,y)]
            for k in range(2,len(part),2): x+=part[k]; y+=part[k+1]; L.append((x,y))
            q=np.array(L)/1e5; a,b=T.transform(q[:,0],q[:,1]); q=np.c_[a,b]
            for u,v in zip(q[:-1],q[1:]):
                n=max(1,int(np.hypot(*(v-u))//15)+1); X.append(u+(v-u)*np.linspace(0,1,n,endpoint=False)[:,None]); S+= [i]*n
            X.append(q[-1:]); S.append(i)
    X=np.vstack(X); S=np.array(S); pr=G['props']
    out=dict(X=X,S=S,road=np.array([r or '' for r in pr['road']]),nm=np.array([nm(r) for r in pr['road']]),town=np.array([t or '' for t in pr['town']]),cls=np.array(pr['cls']),aadt=np.array([a or 0 for a in pr['aadt']],float),len=np.array(pr['len'],float),low=np.array([l if l is not None else np.nan for l in pr['low']],float)); pd.to_pickle(out,f); return out
def snap(x,y,street):
    N=net(); K=cKDTree(N['X']); s=np.array([nm(a) for a in street]); seg=[];d=[];sx=[];sy=[];how=[]
    near=K.query_ball_point(np.c_[x,y],200)
    dn,jn=K.query(np.c_[x,y])
    for i in range(len(x)):
        c=np.array(near[i],int); m=c[N['nm'][N['S'][c]]==s[i]] if len(c) and s[i] else []
        if len(m): q=np.hypot(*(N['X'][m]-[x[i],y[i]]).T); j=m[q.argmin()]; h='same street'; dd=q.min()
        else: j=jn[i]; h='nearest road'; dd=dn[i]
        seg.append(N['S'][j]); d.append(dd); sx.append(N['X'][j,0]); sy.append(N['X'][j,1]); how.append(h)
    return pd.DataFrame(dict(seg=seg,snap_m=np.round(d,0),sx=sx,sy=sy,how=how))
if __name__=='__main__':
    W=pd.read_pickle(P+'w2.pkl').reset_index(drop=True); R=snap(W.x.values,W.y.values,W.street.values); W=pd.concat([W.drop(columns=[c for c in R if c in W]),R],axis=1); N=net()
    W['road']=N['road'][W.seg]; W['aadt']=N['aadt'][W.seg]; W['cls']=N['cls'][W.seg]; W.to_pickle(P+'w3.pkl')
    print(len(W),W.how.value_counts().to_dict(),W.groupby('how').snap_m.describe().round(0).to_string()); print(np.bincount(N['cls']),np.isin(N['road'],['']).mean(),N['len'].sum()/1000)
