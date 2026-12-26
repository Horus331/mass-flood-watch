"""How the miss of the soil piece follows the flow in the rivers before the storm. Runs in the folder of ground_squares.py. Rule and result: rules/ground.md, "The rivers know how wet the ground is"."""
import sys; sys.argv=['x','no']
from ground_squares import *; import ground_squares as S
P=pickle.load(open('squares.pkl','rb')); S.P=P
import run_fit
run=S.soil('group',1,.03,.1)+G.paved_runoff(rain)*P['pav']; mod=like(run,P['keep']); riv=P['river']
sys.path.insert(0,'.'); import fit as X; T,Sg,M,Q,B=X.load(); Q=Q[:,[Sg.index(s) for s in g]].astype(float); q=Q/km2; med=np.nanmedian(q,1)
E['q0']=[np.nanmedian(q[max(a-23,0):a+1,j]) for a,j in zip(first,J)]; E['r0']=med[first]; E['m']=mod; E['riv']=riv
E['h2o']=[wet[max(a-240,0):a+1,j].sum() for a,j in zip(first,J)]
E.to_pickle('wetness.pkl')
r=np.log((E.riv+1)/(E.m+1)); F=E[FIT]
for n in('q0','r0','h2o','month'):
    x=F[n]; c=x if n=='month' else pd.qcut(x,6)
    print(n, 'corr',round(np.corrcoef(np.log(x+1e-4),r[FIT])[0,1],2)); print(pd.DataFrame(dict(r=r[FIT],m=F.m,riv=F.riv)).groupby(c,observed=True).agg(n=('r','size'),mid=('r',lambda v:round(np.exp(v.median()),2)),err=('r',lambda v:round(v.abs().mean(),3)),riv=('riv','sum'),m=('m','sum')).round(1).to_string())
