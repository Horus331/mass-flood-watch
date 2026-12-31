import pandas as pd,numpy as np
W=pd.read_pickle('priv/w2.pkl'); T5=['520','521','522','363','812']
from zoneinfo import ZoneInfo
W['utc']=W.t.dt.tz_localize('America/New_York',ambiguous=False,nonexistent='shift_forward').dt.tz_convert('UTC'); W.to_pickle('priv/w2.pkl')
st=W[(W.use.eq('street')|W.loc_type.eq('2'))&W.t3.isin(T5)&W.lat.notna()]; ot=W[W.t3.isin(T5)&(W.r>=15)&~W.id.isin(st.id)]
print('street',len(st),'others on >=15 mm days',len(ot))
S=set()
def add(d,shift=0):
    for u,la,lo in zip(d.utc,d.lat,d.lon):
        u=u+pd.Timedelta(days=shift); q=(round(round(la/.05)*.05,2),round(round(lo/.05)*.05,2)); S.add((str(u.date()),)+q); S.add((str((u-pd.Timedelta(days=1)).date()),)+q)
add(ot); n1=len(S); add(st); n2=len(S)
for k in (-21,-14,14,21): add(st,k)
W0=1
F=pd.read_csv('priv/d/side_worcester/worcester_fire.csv.gz',dtype=str); F['dd']=pd.to_datetime(F.date,format='mixed'); F=F[F.type.str[:3].isin(T5)&(F.dd>='2026')]
for d in F.dd.unique():
    for k in (-1,0,1): S.add((str((d+pd.Timedelta(days=k)).date()),42.25,-71.8))
D=pd.DataFrame(sorted(S),columns=['day','lat','lon']); print(n1,n2,len(D)); D.to_csv('/home/user/mass-flood-watch/proto/firecalls/rain_points.csv.gz',index=False)
