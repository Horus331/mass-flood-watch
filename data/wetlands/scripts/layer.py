# former wetland = wetland on an old sheet, neither wetland nor water today. Classes by RULE.md -> former8.npz, table by town
import numpy as np,cv2,json,lab,geopandas as gpd,pandas as pd
N={k:v for k,v in np.load('/root/w/out/now8.npz').items()};A=np.load('/root/w/out/old_a.npz')['G']==1;B=np.load('/root/w/out/old_b.npz')['G']==1;T=N['town']
now=((N['dep']|N['nwi']|N['depwater']|N['nwiwater']|N['soilwater'])>0);d=cv2.distanceTransform((~now).astype('u1'),cv2.DIST_L2,5)*8
second=(N['hydric']|N['swampdep']|N['wetsub'])>0;dry=~now&(T>0);chg=(N['change']>0)&(T>0)
farB,farA=B&(d>=24),A&(d>=100);C=np.zeros(T.shape,'u1');C[dry&(A|B)]=1;C[dry&(farA|farB|(A&B))]=2;C[dry&(farA|farB)&second]=3;C[dry&(N['wetsub']>0)]=3;C[chg]=3
# single stray squares out
n,L,s,_=cv2.connectedComponentsWithStats((C>0).astype('u1'));bad=s[:,4]*64<1500;bad[0]=False;C[bad[L]&~chg]=0
src=(A*1+B*2+(second)*4+(N['fill']>0)*8+chg*16+(N['wetsub']>0)*32).astype('u1')*(C>0)
np.savez_compressed('/root/w/out/former8.npz',C=C,src=src,d=np.minimum(d,2000).astype('u2'))
q=T>0;print('District km2 %.0f'%(q.sum()*64/1e6),{k:round(float((C[q]==v).sum()*64/1e6),1) for k,v in(('low',1),('medium',2),('high',3))},'km2');tn=gpd.read_file('/root/w/out/towns.gpkg').sort_values('TOWN').TOWN.tolist()
k=lambda m:np.bincount(T[m],minlength=78)[1:]*64/1e6
D=pd.DataFrame(dict(town=tn,km2=k(q),today_wetland=k(((N['dep']|N['nwi'])>0)&q),today_water=k(((N['depwater']|N['nwiwater'])>0)&q),wet_soil=k((N['hydric']>0)&q),swamp_deposit=k((N['swampdep']>0)&q),marsh_1880s=k(A&q),marsh_1940s=k(B&q),former_high=k(C==3),former_medium=k(C==2),former_low=k(C==1))).round(3);D.to_csv('/root/w/out/towns.csv',index=False);D['s']=D.former_high+D.former_medium;D['pct']=100*D.s/D.km2;print(D.sort_values('s',ascending=False).head(14).to_string());print((D[['marsh_1880s','marsh_1940s']]==0).sum())
