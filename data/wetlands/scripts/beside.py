# beside length and cars: does the length on former wetland tell anything? fitted on one set of storms, read on the other (RULE.md, 3)
import sys;sys.path.insert(0,'/root/w/f')
import numpy as np;from flood import rank as R,score as F
Z=dict(np.load('/root/w/out/roads.npz').items());v=np.log1p((Z['high']+Z['medium'])/25);w=np.log1p(Z['near']/25);b=F.truth('tuning');o=dict(name='official',sealed=False,storms={})
for k in('open','more'):
    for s,X in F.truth(k)['storms'].items():
        q=[x for x in X['sites'] if x['who']=='official' and x.get('kind')!='road']
        if q: o['storms'][k+s]=dict(X,sites=q)
T=[b,o];N=[sum(len(X['sites']) for X in t['storms'].values()) for t in T];print('places',N);K=dict(all={},traffic=dict(groups=F.traffic_groups()),length=dict(length=F.lengths()))
f=lambda t,ex:{s:np.c_[(a:=A)[s],*[e[t['storms'][s]['roads']] for e in ex]] for A in [R.features(t,[])] for s in A}
sc=lambda M,t:[100*float(np.divide(*F.total(F.score(M,t,**k)))) for k in K.values()]
for nm,ex in(('former wetland',[v]),("today's wetland within 30 m",[w])):
    for i,l in((0,'fitted on the two building storms, read on the other official places'),(1,'the other way round')):
        t,u=T[i],T[1-i];g={}
        for k,e in(('plain',[]),('with',ex)): c=R.fit(t,f(t,e));A=f(u,e);g[k]=({s:R.chances(c,A[s],X) for s,X in u['storms'].items()},sc(R.ranked(c,A,u),u),c)
        d={s:g['with'][0][s]-g['plain'][0][s] for s in g['plain'][0]};lo,hi=F.interval(d);print(nm,'|',l,'| gain per place %+.3f (%+.3f to %+.3f)'%(np.concatenate(list(d.values())).mean(),lo/100,hi/100),'weight %+.2f'%g['with'][2][-1],'| top 3 % (all / similar traffic / by length): length and cars',' / '.join('%.1f'%x for x in g['plain'][1]),'-> with it',' / '.join('%.1f'%x for x in g['with'][1]),flush=True)
