# marsh sign or not: a small classifier on patches labelled by eye (lab/labels.json); writes obj/<sheet>.npz with a chance for every candidate
import warnings;warnings.filterwarnings('ignore');import cv2;import numpy as np,json,glob,os,sys
from sklearn.svm import SVC;from sklearn.decomposition import PCA;from sklearn.preprocessing import StandardScaler;from sklearn.pipeline import make_pipeline;from sklearn.model_selection import cross_val_predict,StratifiedKFold
L=json.load(open('/root/w/lab/labels.json'));k=sys.argv[1];Q={}
def get(n):
    if n not in Q: z=np.load('/root/w/prop/'+n);P=np.load('/root/w/pred/'+n)['P'].astype('f4')/250;P=[cv2.GaussianBlur(p,(0,0),s) for p in P for s in(2,6)];a,b=z['i']//2,z['j']//2;Q[n]=(z['X'].astype('f4'),np.c_[z['r'],*[p[np.minimum(a,p.shape[0]-1),np.minimum(b,p.shape[1]-1)] for p in P]].astype('f4'))
    return Q[n]
fe=lambda X,r:np.c_[X.reshape(len(X),-1),X.mean((2,3))*20,X[:,0].mean(2)*3,X[:,0].mean(1)*3,np.abs(np.diff(X[:,0],axis=1)).mean((1,2))[:,None]*20,np.abs(np.diff(X[:,0],axis=2)).mean((1,2))[:,None]*20,r*np.array([5,3,3,3,3])]
A=[];y=[];first=[]
for s,d in L.items():
    if s[0]!=k: continue
    for t,(n,q) in enumerate(json.load(open(f'/root/w/lab/{s}.json'))):
        if t in d['skip']: continue
        X,r=get(n);A.append((X[q],r[q]));y.append(t in d['yes']);first.append(s[1:]=='1')
X=np.stack([a for a,_ in A]);r=np.stack([b for _,b in A]);y=np.array(y);print(k,'labelled',len(y),'signs',y.sum())
m=lambda:make_pipeline(StandardScaler(),PCA(60 if len(y)>150 else 40,random_state=0),SVC(C=3,gamma='scale',class_weight='balanced'))
flip=lambda X:X[...,::-1]
P=np.zeros(len(y))
for tr,te in StratifiedKFold(5,shuffle=True,random_state=0).split(X,y): c=m().fit(np.r_[fe(X[tr],r[tr]),fe(flip(X[tr]),r[tr])],np.r_[y[tr],y[tr]]);P[te]=c.decision_function(fe(X[te],r[te]))

from sklearn.neural_network import MLPClassifier;from sklearn.ensemble import ExtraTreesClassifier,HistGradientBoostingClassifier
fst=np.array(first)
def shifts(X): return [X,flip(X),np.roll(X,1,-1),np.roll(X,-1,-1),np.roll(flip(X),1,-2),np.roll(X,-1,-2)]
def fitall(X,r,y):
    XX=np.concatenate([fe(a,r) for a in shifts(X)]);yy=np.tile(y,6);return [make_pipeline(StandardScaler(),PCA(80,random_state=0),SVC(C=3,class_weight='balanced')).fit(XX,yy),ExtraTreesClassifier(400,min_samples_leaf=2,class_weight='balanced',n_jobs=2,random_state=0).fit(XX,yy),make_pipeline(StandardScaler(),PCA(80,random_state=0),MLPClassifier((64,),alpha=3,max_iter=300,random_state=0)).fit(XX,yy)]
def say(ms,X,r): F=fe(X,r);return [1/(1+np.exp(-3*ms[0].decision_function(F))),ms[1].predict_proba(F)[:,1],ms[2].predict_proba(F)[:,1]]
P3=np.zeros((3,len(y)))
for tr,te in StratifiedKFold(5,shuffle=True,random_state=0).split(X,y): P3[:,te]=say(fitall(X[tr],r[tr],y[tr]),X[te],r[te])
for nm,q in zip(('svm','trees','net','mean'),[*P3,P3.mean(0)]):
    for w,u in(('all',fst|True),('random first sheet',fst)): print(' ',nm,w,'found %.2f right %.2f'%((q[y&u]>.5).mean(),y[u&(q>.5)].mean()))
P=P3.mean(0)-.5
print('hidden fifths: signs found %.2f, of those said to be signs right %.2f'%((P[y]>0).mean(),y[P>0].mean()))
c=fitall(X,r,y);os.makedirs('/root/w/obj',exist_ok=True);T=0
for f in sorted(glob.glob(f'/root/w/prop/{k}_*')):
    n=os.path.basename(f);A,r=get(n);s=np.mean(say(c,A,r),0) if len(r) else np.zeros(0);z=np.load(f);np.savez('/root/w/obj/'+n,p=s,i=z['i'],j=z['j']);T+=(s>.5).sum()
print('signs in all sheets',T)
