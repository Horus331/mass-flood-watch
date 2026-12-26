"""The two ways to use that flow (room, area), on the fitted storms. After ground_wetness.py: python ground_wetness_run.py fit"""
import sys; which=sys.argv[1]; sys.argv=['x','no']
from ground_squares import *; import ground_squares as S, numba as nb
P=pickle.load(open('squares.pkl','rb')); S.P=P; D=pd.read_pickle('wetness.pkl'); r0=D.r0.fillna(.0085).to_numpy()/.0085
R,F=P['way']['group']; j,k=np.nonzero(F>1e-4); et=G.dry_out(temp[:,j],sun[:,j])
w0=wet[:,j]; s0,lev=G.store(w0,temp[:,j],sun[:,j],R[k],shape=.03,drain=.1); pav=G.paved_runoff(rain)*P['pav']; line=.000546*3.6; riv=P['river']
base=np.zeros((H,N))
for a,(x,y) in enumerate(zip(j,k)): base[:,x]+=s0[:,a]*F[x,y]
def one(kind,v):
    m=np.zeros(len(E))
    for i,(a,z,J_) in enumerate(zip(first,last,J)):
        c=np.nonzero(j==J_)[0]; W_=w0[a:z+1][:,c]
        if kind=='room':
            st=np.maximum(1-(1-lev[max(a-1,0),c])*r0[i]**-v,0); o=np.empty_like(W_); l=np.empty_like(W_)
            for n in range(len(c)): G._store(W_[:,n:n+1],et[a:z+1][:,c[n]:c[n]+1].astype(W_.dtype),R[k[c[n]]:k[c[n]]+1].astype(float),.03,.1,float(st[n]),o[:,n:n+1],l[:,n:n+1])
            so=o@F[J_,k[c]]
        else: q=min(v*r0[i],.5); so=(1-q)*base[a:z+1,J_]+q*W_[:,0]*F[J_].sum()
        x=so+pav[a:z+1,J_]; pre=max(a-200,0); kk=P['keep'][J_]; full=np.concatenate([base[pre:a,J_]+pav[pre:a,J_],x]); f=lfilter([1-kk],[1,-kk],full)[a-pre:]; m[i]=np.maximum(f-f[0]-line*np.arange(len(f)),0).sum()
    return m
err=lambda m,q:np.abs(np.log((m+1)/(riv+1)))[q].mean(); GR=dict(room=(0,.1,.2,.3,.5,.7,1),area=(0,.01,.02,.04,.06,.1))
if which=='fit':
    for kd,vs in GR.items():
        for v in vs: m=one(kd,v); np.save(f'wet_{kd}_{v}.npy',m); print(kd,v,'fitted error',round(err(m,FIT),4),flush=True)
