"""dedupes, counts, writes the private list and the public town totals"""
import pandas as pd,numpy as np,sys; sys.path.insert(0,'proto/firecalls/study'); import place
P='priv/'; src=sys.argv[1]; O=sys.argv[2]; import os; os.makedirs(O,exist_ok=True)
W=pd.read_pickle(P+src); W=W[~W.aid.isin(['3','4'])|W.street_call].copy()
polys=pd.read_pickle(P+'polys.pkl'); cov=pd.read_pickle(P+'cover.pkl')
def places(s,gap=150,h=24):
    """one place = calls within 150 m of each other and 24 h of each other (single link)"""
    s=s.sort_values('u'); X=s[['sx','sy']].values; T=s.u.values.astype('datetime64[m]').astype(float); n=len(s); lab=np.arange(n)
    def f(i):
        while lab[i]!=i: i=lab[i]
        return i
    for i in range(n):
        q=np.where((np.hypot(*(X[i+1:]-X[i]).T)<=gap)&(np.abs(T[i+1:]-T[i])<=h*60))[0]+i+1
        for j in q: lab[f(j)]=f(i)
    s['place_id']=[f(i) for i in range(n)]; return s
s=W[W.grade.isin(['believable','possible'])].copy(); B=places(s[s.grade=='believable']); Q=places(s[s.grade=='possible'])
e=B.groupby('place_id').agg(town=('town','first'),u=('u','min'),n=('id','size'),db_m=('db_m','min'),db_storm=('db_storm','first'),flag=('flag','first'),road=('road','first'),seg=('seg','first'),q=('place_quality','first'),x=('sx','first'),y=('sy','first'),same_road=('street_in_db','max'),plan=('in_town_plan','max'))
# distinct places over all storms
from scipy.spatial import cKDTree
K=cKDTree(e[['x','y']].values); seen=set(); dist=0
for i in range(len(e)):
    if i in seen: continue
    dist+=1; st=[i]
    while st:
        a=st.pop(); 
        if a in seen: continue
        seen.add(a); st+=K.query_ball_point(e[['x','y']].values[a],150)
new=e.db_m>150; free=e.flag==''
print('believable calls',len(B),'-> flood events at a place',len(e),'distinct places',dist,'| new place',new.sum(),'of these road also not named in the DB for that town',(new&~e.same_road).sum(),'| in town hazard plan',e.plan.sum())
print('flags',e.flag.value_counts().to_dict(),'| usable (no flag)',free.sum(),'new and usable',(new&free).sum()); print('quality',e.q.value_counts().to_dict())
print('storms',e.db_storm.replace('',np.nan).nunique(),'events outside any DB storm',(e.db_storm=='').sum(),sorted({str(d.date()) for d in e.u[e.db_storm=='']}))
print('towns with one',e.town.nunique(),e.town.value_counts().to_dict()); print('possible calls',len(Q),'events',Q.place_id.nunique()); print('largest storms',e.db_storm.value_counts().head(8).to_dict())
b=W[(W.grade=='building')&(W.rain=='heavy')&W.t3.isin(['520','521','812','363'])]; dry=W[(W.grade=='building')&W.t3.isin(['520','521','812','363'])]
dd=b.groupby([b.u.dt.floor('D')]).agg(n=('id','size'),k=('db_storm',lambda v:(v=='').all())); print('flooded-building calls',len(b),'days with 5+',(dd.n>=5).sum(),'of these outside DB storms',((dd.n>=5)&dd.k).sum(),[str(x.date()) for x in dd.index[(dd.n>=5)&dd.k]])
# private list: no house number, no address match text, point = nearest road point, time to the hour
L=pd.concat([B.assign(grade='believable'),Q]); L=pd.DataFrame(dict(id=L.id,date_local=L.t.dt.strftime('%Y-%m-%d'),hour_local=L.t.dt.hour,town=L.town.str.title(),road=L.road,segment=L.seg,lon=np.nan,lat=np.nan,nfirs_type=L.t3,grade=L.grade,rain_checked_by=L.rain_src,rain_1h_max_mm=L.get('m1'),rain_6h_mm=L.get('s6'),rain_24h_mm=L.get('s24'),place_quality=L.place_quality,m_to_known_place=L.db_m.round(0),road_already_in_db=L.street_in_db,in_town_hazard_plan=L.in_town_plan,db_storm=L.db_storm,do_not_use_flag=L.flag,sx=L.sx,sy=L.sy))
lo,la=place.T.transform(L.sx.values,L.sy.values,direction='INVERSE'); L['lon']=np.round(lo,5); L['lat']=np.round(la,5); L.drop(columns=['sx','sy']).round({'rain_1h_max_mm':1,'rain_6h_mm':1,'rain_24h_mm':1}).sort_values(['date_local','town']).to_csv(O+'/street_floods_private.csv',index=False)
t=pd.DataFrame({'street_floods_believable':e.town.value_counts(),'of_these_new_places':e[new].town.value_counts(),'street_calls_possible':Q.drop_duplicates('place_id').town.value_counts(),'flooded_building_calls_heavy_rain':b.town.value_counts(),'all_water_calls':W.town.value_counts()}).reindex(sorted(polys)).fillna(0).astype(int); t['all_calls_per_1000_people_per_year']=cov.per1000.reindex(t.index).round(0).astype(int); t['lowest_year_per_1000']=cov.min_year.reindex(t.index).round(0).astype(int); t.index=t.index.str.title(); t.index.name='town'; t.to_csv(O+'/town_totals.csv')
z=t[t.flooded_building_calls_heavy_rain+t.street_floods_believable<3]; print('towns with almost nothing',list(z.index)); print('towns with no street flood',(t.street_floods_believable==0).sum())
e.to_pickle(P+'events.pkl')
