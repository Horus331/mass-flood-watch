import pandas as pd,numpy as np,sys; sys.path.insert(0,'proto/firecalls/study'); import place
W=pd.read_pickle('priv/w3.pkl'); T5=['520','521','522','363','812']
F=pd.read_csv('priv/d/side_worcester/worcester_fire.csv.gz',dtype=str); F['t3']=F.type.str[:3]; F=F[F.t3.isin(T5)]; F['t']=pd.to_datetime(F.date+' '+F.time,format='mixed',errors='coerce'); F=F.dropna(subset='t'); F['n']=[place.nm(s) for s in F.street]
F=F.drop_duplicates(['t','n','t3'])
w=W[(W.town=='WORCESTER')&W.t3.isin(T5)].copy(); w['n']=[place.nm(s) for s in w.street]
print('city by year',F.t.dt.year.value_counts().sort_index().to_dict()); print('fed  by year',w.t.dt.year.value_counts().sort_index().to_dict())
m=F.merge(w[['t','n','use','prop_use','id','loc_type']],on='n',suffixes=('','_f')); m['dt']=(m.t_f-m.t).abs().dt.total_seconds()/60; k=m[m.dt<=30].sort_values('dt').drop_duplicates(['t','n'])
G=F[F.t.dt.year.between(2015,2025)&(F.t.dt.year!=2022)]; print('city calls 2015-25 (no 2022)',len(G),'found in the federal file',len(k[k.t.dt.year!=2022]))
print('of those the federal file says',k.use.value_counts(normalize=True).round(3).to_dict())
q=F[F.t>='2026']; print('2026 rows',len(q),q.t3.value_counts().to_dict()); print(q.t.dt.date.value_counts().head(8))
F.to_pickle('priv/worc.pkl')
