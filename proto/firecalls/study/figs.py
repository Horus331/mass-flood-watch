import pandas as pd,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.patches import Patch; from matplotlib.lines import Line2D
import sys; P='priv/'; src=sys.argv[1]; out=sys.argv[2]; polys=pd.read_pickle(P+'polys.pkl'); W=pd.read_pickle(P+src); C=pd.read_pickle(P+'cover.pkl')
INK,SEC,GRID='#191919','#666666','#d9d9d9'; ORG,BLU='#f47230','#257de0'; plt.rcParams.update({'font.family':'DejaVu Sans','text.color':INK})
s=pd.read_pickle(P+'events.pkl').rename(columns={'x':'sx','y':'sy'}); bl=W[~W.aid.isin(['3','4'])&W.grade.eq('building')&W.rain.eq('heavy')&W.t3.isin(['520','521','812','363'])]
nb=bl.town.value_counts(); ed=[0,10,25,50,100,1e9]; ramp=['#f4f8fd','#cce3fd','#9dc8f7','#6aabf1','#338ced']; lab=['0 to 9','10 to 24','25 to 49','50 to 99','100 or more']
fig,ax=plt.subplots(figsize=(11,11.4),dpi=130); fig.patch.set_facecolor('white')
def parts(g): return g.geoms if hasattr(g,'geoms') else [g]
for n,g in polys.items():
    k=np.digitize(nb.get(n,0),ed)-1
    for p in parts(g): x,y=p.exterior.xy; ax.fill(x,y,fc=ramp[k],ec='#b9c3cf',lw=.8,zorder=1)
new=s.db_m>150
ax.scatter(s.sx[~new],s.sy[~new],s=52,c='white',edgecolors=ORG,linewidths=1.8,zorder=4); ax.scatter(s.sx[new],s.sy[new],s=52,c=ORG,edgecolors='white',linewidths=1.1,zorder=5)
for n in 'WORCESTER LEOMINSTER FITCHBURG GARDNER FRAMINGHAM NATICK MARLBOROUGH MILFORD WEBSTER SOUTHBRIDGE UXBRIDGE WESTFORD ACTON SPENCER SHREWSBURY TOWNSEND STURBRIDGE HOLDEN AYER HUDSON PRINCETON MEDWAY'.split():
    c=polys[n].centroid; ax.annotate(n.title(),(c.x,polys[n].bounds[1]+(c.y-polys[n].bounds[1])*.35),ha='center',fontsize=8.5,color='#333333',zorder=6,path_effects=[__import__('matplotlib.patheffects',fromlist=['x']).withStroke(linewidth=2.4,foreground='white')])
ax.set_aspect('equal'); ax.axis('off')
fig.text(.05,.965,f'Fire crews logged {len(s)} likely street floods in District 3 in heavy rain, 2014 to 2025',fontsize=15.5,weight='bold')
fig.text(.05,.942,f'{int(new.sum())} are more than 150 m from any flood place we already had. Flooded buildings are far more common ({len(bl):,} calls).',fontsize=11.5,color=SEC)
h=[Line2D([],[],marker='o',ls='',ms=8,mfc=ORG,mec='white',label='Street flood, new place for us'),Line2D([],[],marker='o',ls='',ms=7.5,mfc='white',mec=ORG,mew=1.8,label='Street flood, place we already had')]
l1=ax.legend(handles=h,loc='lower left',bbox_to_anchor=(0,.0),frameon=False,fontsize=10); ax.add_artist(l1)
ax.legend(handles=[Patch(fc=r,ec=GRID,label=t) for r,t in zip(ramp,lab)],title='Flooded-building calls\nin heavy rain, per town',loc='lower right',bbox_to_anchor=(1.06,-.02),frameon=False,fontsize=10,title_fontsize=10)
fig.text(.05,.022,'Dots sit on the road next to the reported address or street, not on a measured flood edge. Source: NFIRS public files (FEMA/USFA, OpenFEMA), read Dec 31, 2026; rain:\nPRISM daily and Stage IV radar. This product uses the OpenFEMA API, but is not endorsed by FEMA. FEMA cannot vouch for the data or analyses derived from these data.',fontsize=7.8,color=SEC)
fig.subplots_adjust(left=.0,right=.97,top=.945,bottom=.06); fig.savefig(out); print(len(s),new.sum(),len(bl))
