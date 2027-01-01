import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, json
A=json.load(open('/home/user/mass-flood-watch/docs/proto/datacol/rain3/partA.json'))['airport'][0]; B=json.load(open('/home/user/mass-flood-watch/docs/proto/datacol/rain3/partB.json'))['test']
g=lambda d:[d['lists'][k]['score'] for k in ('rain in 24 hours','most rain in 3 hours')]
rows=[('Worcester, days cut at midnight','what I told you this morning: 120 flood days',70.1,78.1,'#8a8984'),('Worcester, whole storms',f"corrected: {A['flood']} flood storms",*g(A),None),('The other towns, whole storms',f"new test: {B['flood']} floods in {B['towns']} towns",*g(B),None)]
BL,OR,INK,MU,SF='#257de0','#f47230','#0b0b0b','#52514e','#fcfcfb'
plt.rcParams['font.family']='DejaVu Sans'; f,ax=plt.subplots(figsize=(9.6,5.0),dpi=170); f.patch.set_facecolor(SF); ax.set_facecolor(SF)
for i,(n,s,a,b,_) in enumerate(rows):
    y=2-i; ax.plot([a,b],[y,y],color='#c9c8c2',lw=3,zorder=1,solid_capstyle='round')
    for v,c in((a,BL),(b,OR)): ax.scatter([v],[y],s=170,color=c,zorder=3,edgecolor=SF,lw=2); 
    l,r=sorted([(a,BL),(b,OR)]); ax.text(l[0]-.75,y,f'{l[0]:.0f}',ha='right',va='center',fontsize=13,color=INK,fontweight='bold'); ax.text(r[0]+.75,y,f'{r[0]:.0f}',ha='left',va='center',fontsize=13,color=INK,fontweight='bold')
    ax.text(49,y+.10,n,ha='right',va='center',fontsize=12,color=INK,fontweight='bold'); ax.text(49,y-.15,s,ha='right',va='center',fontsize=10,color=MU)
ax.axvline(50,color='#8a8984',lw=1,ls=(0,(4,3)),zorder=0); ax.text(50.5,2.62,'50 = a coin toss',fontsize=10,color=MU,va='center')
ax.set_xlim(50,90); ax.set_ylim(-.5,2.8); ax.set_yticks([]); ax.set_xticks([50,60,70,80,90]); ax.tick_params(axis='x',colors=MU,length=0,labelsize=10.5); ax.grid(axis='x',color='#e6e5df',lw=.8); ax.set_axisbelow(True)
for s in ax.spines.values(): s.set_visible(False)
f.text(.97,.085,'Out of 100 pairs, one storm that flooded and one that did not: how many the rain puts in the right order',ha='right',fontsize=10.5,color=MU)
f.text(.02,.95,'Three-hour rain is not a better warning than 24-hour rain',fontsize=16,fontweight='bold',color=INK,va='center')
f.text(.02,.885,'The gap I showed this morning came from cutting storms at midnight',fontsize=12,color=MU,va='center')
for x,c,t in((.60,BL,'Rain in 24 hours'),(.79,OR,'Most rain in 3 hours')):
    f.text(x,.825,'●',color=c,fontsize=14,va='center'); f.text(x+.022,.825,t,fontsize=11,color=INK,va='center')
f.text(.02,.03,'Rain: Worcester airport; NOAA AORC for the other towns, 2015 to 2025. Floods: city calls; weather service and news records. Test storms left out.',fontsize=8.6,color=MU)
f.subplots_adjust(left=.40,right=.97,top=.80,bottom=.20); f.savefig('/mnt/project-files/mass-flood-watch/data-collection/rain_3h_vs_24h_by_storm.png',facecolor=SF)
