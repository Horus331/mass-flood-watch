"""A wet share that grows, fitted together with the soil. Rule and result: rules/ground.md, same title. In the folder of ground_squares.py: python wetshare.py fit <k of 3> | read"""
import sys; which=sys.argv[1:]; sys.argv=['x','no']
from ground_squares import *; import ground_squares as S
P=pickle.load(open('squares.pkl','rb')); S.P=P; r0=(pd.read_pickle('wetness.pkl').r0.fillna(.0085)/.0085).to_numpy(); pav=G.paved_runoff(wet)*P['pav']; soilshare=P['way']['group'][1].sum(1); riv=P['river']; line=.000546*3.6
SET=[(m,s,d) for m in(1,1.5,2,3) for s in(.01,.03,.1) for d in(.03,.1,.3)]; CS=(0,.01,.02,.04,.06)
def storms(soil,c):
    """storm water of every storm: soil part outside the wet share, all the rain on it, paving"""
    m=np.zeros(len(E))
    for i,(a,z,j) in enumerate(zip(first,last,J)):
        q=min(c*r0[i],.5); pre=max(a-200,0); x=(1-q)*soil[a:z+1,j]+q*wet[a:z+1,j]*soilshare[j]+pav[a:z+1,j]; full=np.concatenate([soil[pre:a,j]+pav[pre:a,j],x]); k=P['keep'][j]; f=lfilter([1-k],[1,-k],full)[a-pre:]; m[i]=np.maximum(f-f[0]-line*np.arange(len(f)),0).sum()
    return m
err=lambda m,k:np.abs(np.log((m+1)/(riv+1)))[k].mean()
if __name__=='__main__' and which[0]=='fit':
    R=[]
    for p in SET[int(which[1])::3]:
        s=S.soil('group',*p)
        for c in CS: R.append((p,c,storms(s,c).astype('f4')))
    pickle.dump(R,open(f'ws_{which[1]}.pkl','wb')); print('done')
if __name__=='__main__' and which[0]=='read':
    R=sum((pickle.load(open(f'ws_{k}.pkl','rb')) for k in range(3)),[]); R.sort(key=lambda x:err(x[2],FIT)); now=next(x for x in R if x[0]==(1,.03,.1) and x[1]==0); print('now',round(err(now[2],FIT),4)); [print(x[0],x[1],round(err(x[2],FIT),4)) for x in R[:12]]
    for c in CS: b=min((x for x in R if x[1]==c),key=lambda x:err(x[2],FIT)); print('best for c',c,b[0],round(err(b[2],FIT),4))
    print(read(now[2],FIT,'now',riv)); print(read(R[0][2],FIT,'best',riv))
