import sys; sys.path[:0]=['proto/datacol']
import t_rain3 as R, when_feeds as W, numpy as np, collections, datetime as dt, json
H=W.load()[0]; temp=W.load()[2]; gw=W.normal(W.series('usgs_422341071464901_72019') if False else W.series('usgs_422341071464901_72019'),-1); q=W.normal(W.series('usgs_01110000_00060'),log=True); pool=collections.defaultdict(list)
for r in W.rd('when/HVDM3.csv.gz'):
    if r['pool_ft'] and -5<float(r['pool_ft'])<60: pool[W.d8(r['utc'])].append(float(r['pool_ft']))
pond=W.normal({k:float(np.median(v)) for k,v in pool.items()}); calls=collections.Counter()
for r in W.rd('worcester/calls.csv.gz'):
    if r['type'] in ('Flooding Condition on Street','Catch Basin Not Taking Water','Manhole Full of Water/Water Coming out of Manhole') and r['date']: calls[W.d8(r['date'])]+=1
S=[s for s in R.storms(H,W.T0) if dt.date(2015,1,1)<=s[0] and s[1]<dt.date(2026,12,24) and not any(W.shut(d) for d in R.days(*s[:2]))]; n,_=R.give(S,{d:c for d,c in calls.items() if not W.shut(d)}); k=[i for i in range(len(S)) if n[i]!=1]; y=np.array([n[i]>=2 for i in k]).astype(float)
X=np.array([[np.log(S[i][2][l]+.5) for l in R.LISTS[:3]]+[gw(S[i][0]),q(S[i][0]),pond(S[i][0]),float(np.mean(temp.get(S[i][0],[10]))<0)] for i in k]); X=np.where(np.isnan(X),0,X); yr=np.array([S[i][0].year for i in k]); mo=yr*12+np.array([S[i][0].month for i in k])
def fit(A,b,lam=1.):
    m,s=A.mean(0),A.std(0)+1e-9; B=np.c_[np.ones(len(A)),(A-m)/s]; w=np.zeros(B.shape[1]); Q=lam*np.eye(len(w)); Q[0,0]=0
    for _ in range(50): p=1/(1+np.exp(-B@w)); w+=np.linalg.solve(B.T@(B*(p*(1-p))[:,None])+Q,B.T@(b-p)-Q@w)
    return lambda C: np.c_[np.ones(len(C)),(C-m)/s]@w
def cv(c):
    o=np.zeros(len(y))
    for z in set(yr): t=yr==z; o[t]=fit(X[~t][:,c],y[~t])(X[t][:,c])
    return o
b=y>0; out={}
for nm,s in (('formula, all feeds',cv(list(range(7)))),('formula, rain only',cv([0,1,2,6])),('ground water before',X[:,3]),('river flow before',X[:,4]),('pond level before',X[:,5])):
    A=lambda v,t: R.auc(v[t][b[t]],v[t][~b[t]]); G=R.boot(lambda t:A(s,t)-A(X[:,0],t),mo); al=np.arange(len(y)); out[nm]=dict(score=round(A(s,al),1),gain=round(A(s,al)-A(X[:,0],al),1),low=round(float(np.percentile(G,2.5)),1),high=round(float(np.percentile(G,97.5)),1)); print(nm,out[nm])
json.dump(out,open('docs/proto/datacol/rain3/formula_by_storm.json','w'),indent=1)
