import pandas as pd,numpy as np,sys,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; sys.path.insert(0,'proto/firecalls/study'); import place
plt.rcParams['font.family']='DejaVu Sans'; P='priv/'; W=pd.read_pickle(P+sys.argv[1]); N=place.net(); A=N['aadt']; L=N['len']; pv=N['road']!=''
R=pd.read_csv('/mnt/project-files/mass-flood-watch/events/sites.csv'); R=R[R.coord_quality.isin(['exact','approx'])]; x,y=place.T.transform(R.lon.values,R.lat.values); S=place.snap(x,y,R.road.fillna('').values); R['a']=A[S.seg.values]; R=R[S.snap_m.values<100]
def ci(k,n): 
    p=k/n; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(c-h),100*(c+h)
b=pd.read_pickle(P+'events.pkl'); fb=W[(W.grade=='building')&(W.rain=='heavy')&W.t3.isin(['520','521','812','363'])&(W.snap_m<150)]
G=[('Crashes on water-covered roads',R.a[R.kind=='water_crash']),('News reports',R.a[R.kind=='news_flood']),('Weather Service reports',R.a[R.kind=='nws_flood']),('Fire: street floods',pd.Series(A[b.seg.values])),('City-app (311) reports',R.a[R.kind=='311_flood']),('Fire: flooded buildings',fb.aadt)]
v=[(n,100*(a>=5000).mean(),*ci((a>=5000).sum(),len(a)),len(a)) for n,a in G]; al=100*L[pv&(A>=5000)].sum()/L[pv].sum(); print(v,al)
fig,ax=plt.subplots(figsize=(9.6,4.7),dpi=140); plt.rcParams['font.family']='DejaVu Sans'
for i,(n,p,lo,hi,k) in enumerate(v[::-1]):
    c='#f47230' if n.startswith('Fire') else '#84b9f3'; ax.barh(i,p,.58,color=c); ax.plot([lo,hi],[i,i],color='#444444',lw=1.2); ax.text((al if lo<al<hi+3 or hi<al<hi+6 else hi)+1.2 if p<al else hi+1.2,i,f'{p:.0f} %',va='center',fontsize=10.5); 
ax.set_yticks(range(len(v)),[f'{n}  ({k:,})' for n,_,_,_,k in v[::-1]],fontsize=10.5); ax.axvline(al,color='#191919',lw=1.2,ls=(0,(4,3))); ax.text(al+.6,len(v)-.42,f'{al:.0f} % of all named road length',fontsize=9.5,color='#191919')
ax.set_xlim(0,85); ax.set_ylim(-.6,len(v)-.1); ax.set_xticks([0,20,40,60,80]); ax.xaxis.grid(True,color='#e6e6e6',lw=.8); ax.set_axisbelow(True); [ax.spines[s].set_visible(False) for s in('top','right','left')]; ax.tick_params(length=0)
ax.set_xlabel('Share of reports on roads with 5,000 or more vehicles a day (%)',fontsize=10,color='#666666')
fig.text(.02,.95,'Fire records lean on busy roads less than news and Weather Service reports',fontsize=13,weight='bold'); fig.text(.02,.9,'District 3 flood reports by road traffic. Thin line: 95 % range. Number of reports in brackets.',fontsize=9.8,color='#666666')
fig.text(.02,.015,'Fire: NFIRS public files (FEMA/USFA) 2014 to 2025, heavy rain only; not endorsed by FEMA. Others: our flood-event database.',fontsize=8,color='#666666')
fig.subplots_adjust(left=.36,right=.98,top=.84,bottom=.17); fig.savefig(sys.argv[2])
