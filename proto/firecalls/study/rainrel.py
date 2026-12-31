import pandas as pd,numpy as np
Z=np.load('priv/prism.npz'); P=Z['p']; di={d:i for i,d in enumerate(pd.to_datetime(Z['days']))}; la=Z['lat'][:,0]; lo=Z['lon'][0]
W=pd.read_pickle('priv/w.pkl')
i=np.abs(W.lat.values[:,None]-la).argmin(1); j=np.abs(W.lon.values[:,None]-lo).argmin(1); k=W.d.map(di).fillna(-1).astype(int).values
W['r0']=np.where(k>=0,P[k,i,j],np.nan); W['r1']=np.where((k>=0)&(k+1<len(P)),P[np.minimum(k+1,len(P)-1),i,j],np.nan); W['r']=W[['r0','r1']].max(axis=1); W['cell']=i*100+j; W['k']=k
W['use']=np.where(W.prop_use.fillna('').str[:2].eq('96'),'street',np.where(W.prop_use.fillna('').str[:2].isin(['93','94','95','98','92']),'outdoor',np.where(W.prop_use.fillna('').str.match('^[1-8]'),'building','none')))
W.to_pickle('priv/w2.pkl')
yrs=sorted(W.d.dt.year.unique()); dy=pd.to_datetime(Z['days']).year
bins=[-1,1,5,15,30,50,80,999]; lab=['<1','1-5','5-15','15-30','30-50','50-80','80+']
# exposure: days per bin over cells weighted by where calls come from
wt=W.groupby('cell').size(); ex=np.zeros(7); sel=np.isin(dy,yrs)
for c,n in wt.items():
    q=P[:,c//100,c%100]; r=np.fmax(q,np.append(q[1:],0))[sel]; ex+=n*np.histogram(r,bins)[0]
ex/=wt.sum(); print('years',yrs,'mean days/yr per bin',dict(zip(lab,(ex/len(yrs)).round(1))))
W['bin']=pd.cut(W.r,bins,labels=lab)
rows={}
for t in (['520'],['521'],['522'],['363'],['812'],['800','815'],['813'],['814'],['444'],['360','361','365']):
    for u in ('street','building','outdoor','none'):
        s=W[W.t3.isin(t)&(W.use==u)]
        if len(s)>=8: rows['/'.join(t)+' '+u]=[len(s)]+list((s.bin.value_counts().reindex(lab).values/ex*365).round(1))+[s.bin.value_counts().reindex(lab).values.tolist()]
print(pd.DataFrame(rows,index=['n']+lab+['counts']).T.to_string())
s=W[(W.use=='building')&W.t3.isin(['520','521','522'])]
print(pd.crosstab(s.act1.isin(['66'])|s.act2.isin(['66'])|s.act3.isin(['66']),s.bin))
