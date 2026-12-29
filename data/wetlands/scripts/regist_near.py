import numpy as np
def near(R,r,c,k=5): d=np.hypot(R[:,0]-r,R[:,1]-c);q=np.argsort(d)[:k];w=1/(d[q]+100);return tuple((R[q,2:4]*w[:,None]).sum(0)/w.sum())
