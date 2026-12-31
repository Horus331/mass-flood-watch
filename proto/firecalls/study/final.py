"""grades every street call, compares with the events database, writes priv/street.pkl and priv/bldg.pkl"""
import pandas as pd,numpy as np,sys,json; sys.path.insert(0,'proto/firecalls/study'); import place,rainfeat; from scipy.spatial import cKDTree
P='priv/'; EV='/mnt/project-files/mass-flood-watch/events/'; C='/home/user/mass-flood-watch/docs/proto/obs/'
W=pd.read_pickle(P+'w3.pkl'); T5=['520','521','522','363','812']; W=W[W.t3.isin(T5)].copy(); D=rainfeat.series(); print('rain point-days',len(D))
W[['m1','s6','s24']]=rainfeat.feat(W.utc,W.lat,W.lon,D); h=rainfeat.grade(W.m1.values,W.s6.values,W.s24.values); W['daily']=np.where(W.r>=40,'heavy',np.where(W.r>=15,'some','little')); W['rain_src']=np.where(h=='?','daily','hourly'); W['rain']=np.where(h=='?',W.daily,h)
W['street_call']=W.use.eq('street')|W.loc_type.eq('2')
ok=W.addr_type.isin(['PointAddress','StreetAddress','Subaddress','StreetInt','StreetAddressExt']); W['place_quality']=np.where(ok&(W.snap_m<=100),'point near the call',np.where(W.addr_type.isin(['StreetName'])|ok,'street only','town only'))
W['u']=W.utc.dt.tz_localize(None)
# storms
S=pd.read_csv(EV+'storms.csv'); S['a']=pd.to_datetime(S.start_utc).dt.tz_localize(None)-pd.Timedelta(hours=12); S['b']=pd.to_datetime(S.end_utc).dt.tz_localize(None)+pd.Timedelta(hours=12)
W['db_storm']=''; W['flag']=''
for r in S.itertuples(): q=(W.u>=r.a)&(W.u<=r.b); W.loc[q,'db_storm']=r.id; W.loc[q&bool(r.final_test),'flag']='frozen final-test storm'
LOCK='aug2015 aug2018 aug2020 jul2018 oct2016'.split(); H23='aug2023 aug2023b aug2026 jul2021 jul2023 sep2021 sep2022 may2018 aug2018b sep2018 sep2018w sep2018m sep2018b jul2019 aug2019 sep2019 jun2020 jun2020b aug2020b jul2021b jul2023b jul2023c jul2023d'.split()
for e in json.load(open(C+'catalog.json'))['events']:
    a=pd.Timestamp(e['t0']).tz_localize(None); h=24 if e['id'] in LOCK else 12; q=(W.u>=a-pd.Timedelta(hours=h))&(W.u<=a+pd.Timedelta(hours=e['hours']+h))
    if e['id'] in H23: W.loc[q,'flag']='held-out 23 storm'; W.loc[q&(W.db_storm==''),'db_storm']=e['id']
    if e['id'] in LOCK: W.loc[q,'flag']='locked storm'; W.loc[q&(W.db_storm==''),'db_storm']=e['id']
# places already in the database
R=pd.read_csv(EV+'sites.csv'); R=R[R.coord_quality.isin(['exact','approx'])]; x,y=place.T.transform(R.lon.values,R.lat.values); K=cKDTree(np.c_[x,y]); d,_=K.query(np.c_[W.sx,W.sy]); W['db_m']=d
kr={(str(t).upper(),place.nm(r)) for t,r in zip(R.town,R.road)}; H=pd.read_csv(EV+'known_sites/townplans_recurring.csv'); hr={(str(t).upper(),place.nm(r)) for t,r in zip(H.town,H.road)}
W['n']=[place.nm(r) for r in W.road]; W['street_in_db']=[(t,n) in kr for t,n in zip(W.town,W.n)]; W['in_town_plan']=[(t,n) in hr for t,n in zip(W.town,W.n)]
g=[]
for r in W.itertuples():
    if not r.street_call: g.append('building'); continue
    if r.t3=='522': g.append('possible' if r.rain=='heavy' else 'no'); continue
    g.append('believable' if r.rain=='heavy' or (r.t3 in('812','363') and r.rain=='some') else 'possible' if r.rain=='some' else '?' if r.rain=='?' else 'no')
W['grade']=g; W.to_pickle(P+'w4.pkl')
s=W[W.street_call]; print(pd.crosstab(s.t3,s.grade)); print(pd.crosstab(s.d.dt.year,s.grade)); print(s.rain.value_counts().to_dict(),s.rain_src.value_counts().to_dict()); print(pd.crosstab(s.daily,s.rain))
b=s[s.grade=='believable']; print(b.town.value_counts().to_dict()); print(b.flag.value_counts().to_dict(),'no DB storm',(b.db_storm=='').sum()); print(b.place_quality.value_counts().to_dict(),'within 150 m of a DB site',(b.db_m<=150).sum(),'street named in DB',b.street_in_db.sum(),'in town plan',b.in_town_plan.sum())
