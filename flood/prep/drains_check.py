import pickle,numpy as np,sys
sys.path.insert(0,'work/drains'); R=pickle.load(open('work/drains/cap.pkl','rb')); use=[n for n in R if R[n]['sized'].mean()>=.25 and np.isfinite(R[n]['cap']).mean()>.3]; print(use)
G=lambda p: np.digitize(p,[.1,.3])
def wmed(v,w): o=np.argsort(v); c=np.cumsum(w[o]); return v[o][np.searchsorted(c,c[-1]/2)]
for name,key in(('with the 100 mm/h inlet cap','way'),('pipes alone, no inlet cap','raw')):
    print('\n',name); rat=[];tab={}
    for h in use:
        est=np.zeros(len(R[h]['len'])); g=G(R[h]['pave'])
        for k in range(3):
            v=[wmed(np.minimum(R[n][key],2000)[G(R[n]['pave'])==k],R[n]['len'][G(R[n]['pave'])==k]) for n in use if n!=h and (G(R[n]['pave'])==k).sum()>50]; est[g==k]=np.median(v); tab.setdefault(k,[]).append(np.median(v))
        t=np.minimum(R[h][key],2000); w=R[h]['len']; a=wmed(est,w);b=wmed(t,w); rat.append(a/b); q=est/t; print(f'{h:12s} estimate {a:4.0f} pipes {b:4.0f} ratio {a/b:.2f} streets within 2x {(w*((q>.5)&(q<2))).sum()/w.sum():.2f}  share of pipe length under 50 mm/h {(w*(t<50)).sum()/w.sum():.2f}, under 25 {(w*(t<25)).sum()/w.sum():.2f}')
    rat=np.array(rat); print('towns inside 0.5-2:',((rat>.5)&(rat<2)).mean().round(2),{k:round(float(np.median(v))) for k,v in tab.items()})
