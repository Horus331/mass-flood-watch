import sys;sys.path.insert(0,'/root/w/s')
import numpy as np,cv2,lab,geopandas as gpd,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.patches import Patch,Rectangle;from three import panel,F,N
K=F['C'];D_=N['town']>0;import roads as Rd;c_=Rd.at(K,Rd.P);t_=Rd.at(N['town'],Rd.P)>0;SUB='77 towns. %.0f square km of old wetland, with %.0f km of road on it (%.1f %% of the road length).\nOld maps: USGS sheets of 1885-87 and 1935-46. Today: state and federal wetland maps.'%((K[D_]>=2).sum()*64/1e6,(c_[t_]>=2).sum()*2/1000,100*(c_[t_]>=2).mean());print(SUB)
ink,mut='#1f2328','#5c6470';plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink})
t=gpd.read_file('/root/w/out/towns.gpkg');C=F['C'];W=((N['dep']|N['nwi']|N['depwater']|N['nwiwater'])>0)&(N['town']>0);f=5;h,w=(C.shape[0]//f)*f,(C.shape[1]//f)*f;agg=lambda m:m[:h,:w].reshape(h//f,f,w//f,f).mean((1,3))
a=agg(W);b=agg(C>=2);im=np.ones((h//f,w//f,3));g=np.array([150,196,176])/255.;o=np.array([196,62,16])/255.;k=np.clip(a*1.3,0,1)[...,None];im=im*(1-k)+g*k;b=cv2.dilate((b>.3).astype('u1'),np.ones((2,2),'u1'))>0;im[b]=o
fig=plt.figure(figsize=(11,13.6),facecolor='white');ax=fig.add_axes([.02,.335,.96,.585]);ax.imshow(im,extent=(lab.X0,lab.X0+w*8,lab.Y1-h*8,lab.Y1),interpolation='nearest');t.boundary.plot(ax=ax,color='#9aa1ab',lw=.5);gpd.GeoSeries([t.union_all()]).boundary.plot(ax=ax,color=ink,lw=1.1)
B=t.total_bounds;ax.set_xlim(B[0]-1500,B[2]+1500);ax.set_ylim(B[1]-1800,B[3]+1500);ax.axis('off')
for n in('WORCESTER','FRAMINGHAM','LEOMINSTER','WESTFORD','NATICK','SUDBURY','HOPKINTON','GARDNER','STURBRIDGE','FRANKLIN','MARLBOROUGH','AYER','WINCHENDON','WEBSTER','BARRE'):
    p=t[t.TOWN==n]
    if len(p): p=p.geometry.iloc[0].representative_point();ax.text(p.x,p.y,n.title(),ha='center',va='center',fontsize=9.5,weight='bold',clip_on=False,bbox=dict(boxstyle='round,pad=.15',fc='white',ec='none',alpha=.78))
x,y=209400,894700;ax.add_patch(Rectangle((x-2200,y-2200),4400,4400,fill=False,ec=ink,lw=1.8));ax.legend(handles=[Patch(color=o,label='Wetland on an old map, dry land today (patches drawn a little larger than life)'),Patch(color=g,label='Wetland or water today')],loc='lower left',bbox_to_anchor=(-.02,-.035),frameon=False,fontsize=10.5,ncol=2)
ax.plot([B[0],B[0]+20000],[B[1]-900]*2,color=ink,lw=2);ax.text(B[0]+10000,B[1]-500,'20 km',ha='center',fontsize=9)
fig.text(.03,.963,'Old wetlands that are dry land today, MassDOT District 3',fontsize=19,weight='bold');fig.text(.03,.93,SUB,fontsize=10.5,color=mut)
A=[fig.add_axes([.03+i*.32,.035,.3,.243]) for i in range(3)];panel(A,x,y,900,'x');
for q in A: q.set_title('')
for q,s in zip(A,('1886: a marsh','1943: farms and a sewage plant','Today: dry land under the roads')): q.set_title(s,fontsize=11.5,loc='left')
fig.text(.03,.302,'Close-up: the square on the map, Framingham and Natick line, by Route 9',fontsize=12.5,weight='bold');fig.text(.03,.012,'Dark orange: surer (a second source agrees). Orange: likely. Pale: may be only the drawing error of the old map; left out of the numbers. Green: wetland today.',fontsize=9,color=mut)
fig.savefig('/root/w/pub/district_map.png',dpi=130)
R=[("Dated flood reports\n(281 places, 68 storms)",1.01,.53,1.55),("Towns' own lists\n(118 places, 25 towns)",1.14,.57,2.06)]
fig,ax=plt.subplots(figsize=(9,3.7),facecolor='white')
for i,(n,r,lo,hi) in enumerate(R): ax.plot([lo,hi],[-i,-i],color='#2a78d6',lw=2.5,solid_capstyle='round');ax.plot(r,-i,'o',ms=11,color='#2a78d6',mec='white',mew=2);ax.text(r,-i+.17,f'{r:.2f}',ha='center',fontsize=12,weight='bold')
ax.axvline(1,color=mut,lw=1.2);ax.axvline(1.5,color=mut,lw=1.2,ls=(0,(4,3)));ax.text(1,.86,'no difference',ha='center',fontsize=9.5,color=mut);ax.text(1.5,.86,'pass mark',ha='center',fontsize=9.5,color=mut)
ax.set_yticks([0,-1],[r[0] for r in R],fontsize=10.5);ax.set_ylim(-1.5,.8);ax.set_xlim(0,2.3);ax.set_xlabel('Times more often on old wetland than similar roads (line: 95 % range)',color=mut)
for s in('top','right','left'): ax.spines[s].set_visible(False)
ax.tick_params(left=False);fig.suptitle('Roads on old wetland did not flood more often than similar roads',x=.02,ha='left',fontsize=14,weight='bold');fig.tight_layout();fig.savefig('/root/w/pub/road_test.png',dpi=130)
