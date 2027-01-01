import sys; sys.path[:0]=['proto/datacol']
import t_rain3 as R, numpy as np, collections, datetime as dt, json
m,w,T,t0=R.aorc(); rec,_=R.records(); by=collections.defaultdict(lambda: collections.defaultdict(list)); out={}
for t,d,f,x in rec: by[t][d].append((f,x))
def go(same):
    L=[]
    for j,t in enumerate(T):
        if t=='WORCESTER' or t not in by: continue
        S=[s for s in R.storms(m[:,j],t0) if s[1]<=dt.date(2025,12,31) and not any(R.W.shut(d) for d in R.days(*s[:2]))]
        n,_=R.give(S,{d:1 for d,v in by[t].items() if any(f=='flood' for f,_ in v)}); a,_=R.give(S,{d:1 for d in by[t]}); q=[i for i in range(len(S)) if not a[i]]
        for i in n:
            su=5<=S[i][0].month<=10; qq=[c for c in q if not same or (5<=S[c][0].month<=10)==su]
            r=[100*np.mean([(S[c][2][k]<S[i][2][k])+.5*(S[c][2][k]==S[i][2][k]) for c in qq]) for k in R.LISTS[:3]]; L.append((su,S[i][0],*r))
    return L
for same in (False,True):
    L=go(same)
    for su in (True,False):
        q=[x for x in L if x[0]==su]; g=np.array([x[3]-x[2] for x in q]); mo=np.array([x[1].year*12+x[1].month for x in q]); G=R.boot(lambda t:g[t].mean(),mo); v=[round(np.mean([x[k] for x in q]),1) for k in (2,3,4)]
        r=dict(quiet_same_season=same,season='May to October' if su else 'November to April',flood=len(q),dates=len({x[1] for x in q}),h24=v[0],h3=v[1],h1=v[2],gain=round(g.mean(),1),low=round(np.percentile(G,2.5),1),high=round(np.percentile(G,97.5),1)); print(r); out[f'outside {r["season"]} {"same" if same else "all"}']=r
    print(collections.Counter(x[1] for x in L).most_common(6))
# Worcester calls by season
H=R.W.load()[0]; calls=collections.Counter()
for r in R.W.rd('worcester/calls.csv.gz'):
    if r['type'] in ('Flooding Condition on Street','Catch Basin Not Taking Water','Manhole Full of Water/Water Coming out of Manhole') and r['date']: calls[R.W.d8(r['date'])]+=1
S=[s for s in R.storms(H,R.W.T0) if dt.date(2015,1,1)<=s[0] and s[1]<dt.date(2026,12,24) and not any(R.W.shut(d) for d in R.days(*s[:2]))]; n,_=R.give(S,{d:c for d,c in calls.items() if not R.W.shut(d)})
for su in (True,False):
    k=[i for i in range(len(S)) if n[i]!=1 and (5<=S[i][0].month<=10)==su]; y=np.array([n[i]>=2 for i in k]); X=[np.array([S[i][2][l] for i in k]) for l in R.LISTS[:3]]; mo=np.array([S[i][0].year*12+S[i][0].month for i in k]); A=lambda l,t: R.auc(X[l][t][y[t]],X[l][t][~y[t]]); al=np.arange(len(k)); G=R.boot(lambda t:A(1,t)-A(0,t),mo)
    r=dict(season='May to October' if su else 'November to April',flood=int(y.sum()),quiet=int((~y).sum()),h24=round(A(0,al),1),h3=round(A(1,al),1),h1=round(A(2,al),1),low=round(np.percentile(G,2.5),1),high=round(np.percentile(G,97.5),1)); print('Worcester',r); out['worcester '+r['season']]=r
json.dump(out,open('docs/proto/datacol/rain3/season_after.json','w'),indent=1,default=float)
