import pandas as pd,numpy as np,shapely
P='priv/'; Z=np.load('/home/user/mass-flood-watch/docs/network/census_blocks_ma.npz',allow_pickle=True); print({k:(Z[k].shape,Z[k].dtype) for k in Z.files})
polys=pd.read_pickle(P+'polys.pkl'); import sys; sys.path.insert(0,P); import place
k=Z.files; lon=[x for x in k if 'lon' in x.lower() or x=='x'][0]; lat=[x for x in k if 'lat' in x.lower() or x=='y'][0]; pop=[x for x in k if 'pop' in x.lower()][0]
sc=10**(len(str(int(abs(Z['lon'][0]))))-2); x,y=place.T.transform(Z['lon']/sc,Z['lat']/sc); pt=shapely.points(x,y); Pn={n:Z[pop][shapely.contains(g,pt)].sum() for n,g in polys.items()}
M=pd.read_pickle(P+'m.pkl'); M['C']=M.city.str.upper().str.strip(); M=M[M.C.isin(polys)]; M['y']=M.month.str[:4]
g=M.pivot_table(index='C',columns='y',values='n',aggfunc='sum',fill_value=0); ny=g.shape[1]; g['pop']=pd.Series(Pn); r=g.drop(columns='pop').div(g['pop'],axis=0)*1000
o=pd.DataFrame({'pop':g['pop'],'calls_yr':g.drop(columns='pop').mean(axis=1).round(0),'per1000':r.mean(axis=1).round(0),'min_year':r.min(axis=1).round(0)}); print(o.sort_values('per1000').head(22)); print(o.per1000.describe().round(0).to_dict(), 'years',ny); o.to_pickle(P+'cover.pkl')
