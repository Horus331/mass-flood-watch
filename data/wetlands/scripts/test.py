# do roads on former wetland flood more? data/wetlands/RULE.md
import sys;sys.path.insert(0,'/root/w/f')
import json,numpy as np
G=json.load(open('/root/mfw/docs/graph_segments.json'))['props'];n=len(G['len']);Z=dict(np.load('/root/w/out/roads.npz').items());rk=lambda v:(lambda s:(np.searchsorted(s,v,'left')+np.searchsorted(s,v,'right'))/2/len(v))(np.sort(v));L,C=rk(np.array(G['len'],float)),rk(np.array(G['aadt'],float));town=np.array(G['town'])
E={'former wetland (decides)':Z['high']+Z['medium']>=25,'high confidence only':Z['high']>=25,'low confidence squares only':(Z['low']>=25)&(Z['high']+Z['medium']<25),"within 30 m of today's wetland (25 m of road)":Z['near']>=25,'on wet soil':Z['hydric']>=25};FK=[Z[f'fake{k}']>=25 for k in range(8)];NEAR=Z['near']>=25
def load(which):
    out=[]
    for k in which:
        t=json.load(open(f'/root/w/f/flood/truth/{k}.json'))
        for s,X in t['storms'].items():
            r=[i for i in X['roads'] if Z['ind3'][i]>0];hit={i for x in X['sites'] for i in x['roads']}|{i for x in X.get('long',[]) for i in x['roads']}
            for x in X['sites']:
                q=[i for i in x['roads'] if Z['ind3'][i]>0]
                if q and x.get('kind')!='road': out.append(dict(set=k,storm=s,roads=q,pool=(k,s),who=x['who']))
            P[(k,s)]=np.array([i for i in r if i not in hit])
    return out
P={}
def stand(S,g,same_near=False,many=200):
    for x in S:
        pool=P[x['pool']];q0=x['roads'];tw=max(set(town[q0]),key=list(town[q0]).count);inn=pool[town[pool]==tw];pool=inn if len(inn)>=60 else pool;W=[]
        for i in q0:
            for band in(.1,.2,.4):
                ok=pool[(np.abs(L[pool]-L[i])<=band)&(np.abs(C[pool]-C[i])<=band)&((NEAR[pool]==NEAR[i]) if same_near else True)]
                if len(ok)>=50: break
            W.append(ok if len(ok) else pool)
        x['near' if same_near else 'stand']=np.stack([w[g.integers(len(w),size=many)] for w in W])   # pieces x sets
def ratio(S,e,key='stand',draws=4000):
    a=np.array([e[x['roads']].any() for x in S],float);b=np.array([e[x[key]].any(0).mean() for x in S]);st=np.array([x['storm'] for x in S]);u,i=np.unique(st,return_inverse=True);A=np.bincount(i,a);B=np.bincount(i,b);g=np.random.default_rng(3).integers(len(u),size=(draws,len(u)));r=A[g].sum(1)/np.maximum(B[g].sum(1),1e-9);return a.sum(),b.sum(),a.sum()/max(b.sum(),1e-9),*np.percentile(r,[2.5,97.5])
def line(nm,S,e,key='stand'): h,b,r,lo,hi=ratio(S,e,key);print(f'  {nm:46s} {int(h):3d} of {len(S):3d} places ({100*h/len(S):4.1f} %), stand-ins {100*b/len(S):4.1f} %: ratio {r:.2f} ({lo:.2f} to {hi:.2f})',flush=True);return r,lo,hi
if __name__=='__main__':
    if len(sys.argv)>1: # dry run on made-up places: random roads instead of the flooded ones
        g=np.random.default_rng(5);D=load(('open','more','tuning'))
        for x in D: x['roads']=list(g.choice(P[x['pool']],len(x['roads'])))
        stand(D,g);[line(k,D,e) for k,e in list(E.items())[:2]];sys.exit()
    g=np.random.default_rng(1);D=load(('open','more','tuning'));Q=load(('plans_open',));R={}
    for nm,S in(('D: dated reports',D),("P: the towns' own lists",Q)):
        stand(S,g);stand(S,g,True);print(nm,len(S),'places',len({x['storm'] for x in S}),'storms or towns');R[nm[0]]=line('former wetland (decides)',S,E['former wetland (decides)'])
        for k,e in list(E.items())[1:]: line(k,S,e)
        line("former wetland, stand-ins alike in today's wetland",S,E['former wetland (decides)'],'near');f=[ratio(S,e,draws=10)[2] for e in FK];print('  made-up layer, moved 3 km 8 ways: ratios',np.round(f,2),'mean %.2f'%np.mean(f))
    print('official only');line('former wetland',[x for x in D if x['who']=='official'],E['former wetland (decides)'])
    from collections import Counter
    c=Counter(x['storm'] for x in D);big=c.most_common(1)[0][0];print('without the largest storm',big);line('former wetland',[x for x in D if x['storm']!=big],E['former wetland (decides)'])
    for s,m in c.most_common():
        if m>=8: line(s,[x for x in D if x['storm']==s],E['former wetland (decides)'])
    a,b=R['D'],R['P'];print('VERDICT','SHOWN' if a[0]>=1.5 and a[1]>1 and b[0]>1 else 'NOT SHOWN','(range holds both 1 and 2: too few places to tell)' if a[1]<=1 and a[2]>=2 else '')
