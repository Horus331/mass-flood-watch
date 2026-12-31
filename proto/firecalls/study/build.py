"""reads all yearly boxes -> priv/w.pkl: water calls whose point is in a District 3 town (or, with no point, whose city is)"""
import pandas as pd,numpy as np,glob,sys,json
sys.path.insert(0,'/home/user/mass-flood-watch/proto'); import os; os.chdir('/home/user/mass-flood-watch')
from pyproj import Transformer; from shapely.geometry import Polygon; from shapely.ops import unary_union; import shapely
P='priv/'
E=[]
B=json.load(open('docs/major.json'))['origin']; OX,OY,Q=B; D=json.load(open('docs/data.json'))
names={f['properties']['name'] for f in D['towns']['features'] if str(f['properties'].get('district')).split('.')[0]=='3'}
T=Transformer.from_crs(4326,26986,always_xy=True); polys={}
for t in json.load(open('docs/towns.json'))['towns']:
    if t['n'] not in names: continue
    R=[]
    for poly in t['p']:
        for r in poly: R.append(Polygon(np.column_stack(T.transform(np.cumsum(r[0::2])/Q+OX,np.cumsum(r[1::2])/Q+OY))).buffer(0))
    polys[t['n']]=unary_union(R)
print(len(polys)); pd.to_pickle(polys,P+'polys.pkl')
W=pd.concat([pd.read_csv(f,dtype=str) for f in sorted(glob.glob(P+'d/nfirs_*/water_*.gz'))],ignore_index=True)
for c in ('lon','lat','score'): W[c]=pd.to_numeric(W[c],errors='coerce')
W=W[~W.id.duplicated()].reset_index(drop=True); x,y=T.transform(W.lon.values,W.lat.values); W['x']=x; W['y']=y
W['town']=''; pts=shapely.points(np.nan_to_num(x,posinf=0,neginf=0),np.nan_to_num(y,posinf=0,neginf=0))
for n,g in polys.items(): shapely.prepare(g); W.loc[shapely.contains(g,pts),'town']=n
W['t3']=W.type.str[:3]; W['t']=pd.to_datetime(W.alarm.str.zfill(12),format='%m%d%Y%H%M',errors='coerce'); W['d']=pd.to_datetime(W.date.str.zfill(8),format='%m%d%Y',errors='coerce').dt.normalize()
A=W[W.town!=''].copy(); A.to_pickle(P+'w.pkl'); print('MA',len(W),'D3',len(A), 'no alarm time',A.t.isna().sum())
M=pd.concat([pd.read_csv(f,dtype=str).assign(n=lambda d:d.n.astype(int)) for f in glob.glob(P+'d/nfirs_*/month_*.gz')]); M.to_pickle(P+'m.pkl')
De=pd.concat([pd.read_csv(f,dtype=str) for f in glob.glob(P+'d/nfirs_*/dept_*.gz')]).drop_duplicates('fdid',keep='last'); De.to_pickle(P+'dept.pkl')
