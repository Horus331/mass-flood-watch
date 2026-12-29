# today's wetlands, wet soils, swamp deposits, fill and roads on one 8 m grid (EPSG:26986). -> now8.npz
import geopandas as gpd,numpy as np;from lab import ras,O,S,T,X0,Y0,X1,Y1
r=lambda n:gpd.read_file(O+n+'.gpkg');D={}
t=r('towns').sort_values('TOWN').reset_index(drop=True)
from rasterio.features import rasterize
D['town']=rasterize(((g,i+1) for i,g in enumerate(t.geometry)),S,transform=T,dtype='uint8')
d=r('dep');D['dep']=ras(d[d.IT_VALDESC!='OPEN WATER']);D['depwater']=ras(d[d.IT_VALDESC=='OPEN WATER'])
n=r('nwi');D['nwi']=ras(n[n.WET_TYPE.str.contains('Wetland')]);D['nwiwater']=ras(n[n.WET_TYPE.isin(['Freshwater Pond','Lake'])])
s=r('soil');print(s.groupby(['HYDRCRATNG','DRAINCLASS']).SHAPE_Area.sum().div(1e6).round(1).to_string())
D['hydric']=ras(s[(s.HYDRCRATNG=='Yes')&~s.MUNAME.str.contains('^Water',na=False)]);D['verypoor']=ras(s[s.DRAINCLASS=='Very poorly drained'])
D['wetsub']=ras(s[s.MUNAME.str.contains('wet substratum',case=False,na=False)]);D['madeland']=ras(s[s.MUNAME.str.contains('Urban land|Udorth|refuse',case=False,na=False)]);D['soilwater']=ras(s[s.MUNAME.str.contains('^Water',na=False)])
f=s[s.FLOODING.notna()];print(s.FLOODING.value_counts(dropna=False).to_dict());D['floodsoil']=ras(s[s.FLOODING.isin(['Frequent','Occasional','Very frequent'])])
g=r('surf');D['swampdep']=ras(g[g.MAPUNIT.isin(['sw','cb'])]);D['fill']=ras(g[g.MAPUNIT=='af']);D['alluv']=ras(g[g.MAPUNIT=='al'])
c=r('chg');D['change']=ras(c);l=r('lu');D['wet1971']=ras(l[l.LU21_1971==4])
np.savez_compressed(O+'now8.npz',**D)
q=D['town']>0;print({k:round(float(v[q].astype(bool).mean()*100),2) for k,v in D.items()},'% of the District')
for k in('dep','nwi','hydric','swampdep'): b=np.bincount(D['town'][D[k]>0],minlength=74)[1:];print(k,'towns with any',(b>0).sum(),'smallest share %',round(100*(b/np.bincount(D['town'].ravel(),minlength=74)[1:]).min(),2))
