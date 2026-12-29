import numpy as np,glob,sys,pickle
from sklearn.ensemble import HistGradientBoostingClassifier as H
k=sys.argv[1];F=sorted(glob.glob(f'/root/w/samp/{k}_*.npz'));X=[];y=[];s=[]
for i,f in enumerate(F):
    z=np.load(f);N=list(z['N']);a=z['X'];c=z['y'].copy();t=a[:,N.index('thr_10')];d=a[:,N.index('dash5_10')]
    c[(c==1)&(t<.015)]=3;mu=a[:,N.index('multi_10')];y0=c.copy();c[(y0==1)&(t>=.05)&(mu<.05)]=4;keep=~((y0==1)&(mu>=.05)&((t<.05)|(d<.015)|(mu<.12)))&~((y0>=3)&(t>.05)&(mu>.12))&~((c==2)&(t<.25));X.append(a[keep]);y.append(c[keep]);s.append(np.full(keep.sum(),i))
X,y,s=map(np.concatenate,(X,y,s));y[y==4]=3;print(k,X.shape,np.bincount(y))
m=lambda:H(max_iter=80,learning_rate=.1,max_leaf_nodes=24,l2_regularization=1,class_weight='balanced')
P=np.zeros(len(y),int);C=(1,2,3)
for f in range(3): q=s%3==f;P[q]=m().fit(X[~q],y[~q]).predict(X[q])
print('rows true 1 marsh 2 water 3 dry 4 stream, columns said, sheets held out');print(np.array([[((y==a)&(P==b)).sum()/(y==a).sum() for b in C] for a in C]).round(3))
pickle.dump((m().fit(X,y),N),open(f'/root/w/model_{k}.pkl','wb'))
