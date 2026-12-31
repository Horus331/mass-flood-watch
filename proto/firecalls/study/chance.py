import pandas as pd,numpy as np
Z=np.load('priv/prism.npz'); P=np.nan_to_num(Z['p']); W=pd.read_pickle('priv/w4.pkl')
def ex(s):
    n=np.zeros(2)
    for c,k in s.groupby('cell').size().items():
        q=P[:,c//100,c%100]; r=np.maximum(q,np.append(q[1:],0)); n+=k*np.array([(r<1).sum(),(r>=40).sum()])
    return n/len(s)
for n,s in (('street',W[W.street_call&W.t3.isin(['520','521','812','363'])]),('building',W[(W.grade=='building')&W.t3.isin(['520','521','812','363'])])):
    d,h=ex(s); a=(s.r<1).sum(); b=(s.r>=40).sum(); e=a/d*h; print(n,'dry days',round(d),'heavy days',round(h),'dry calls',a,'heavy calls',b,'expected by chance on heavy days %.1f = %.0f%%'%(e,100*e/b))
