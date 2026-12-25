import run_fit as F,pickle,itertools,numpy as np
F.W_,F.E_,F.B_,F.g_=pickle.load(open('fitdata.pkl','rb')); E=F.E_; ok=~E.site.isin(['01172500','01173000','01173180','01095375']).to_numpy(); f=E.fit.to_numpy()&ok; Z={n:pickle.load(open(f'grid3{n}.pkl','rb')) for n in 'BCD'}
print('gauges',E[ok].site.nunique(),'storms',ok.sum())
for n in 'BCD':
    q=sorted([(np.abs(np.log((m[f]+1)/(E.quick[f]+1))).mean(),p,m) for k,p,m in Z[n]],key=lambda x:x[0]); err,p,m=q[0]; print(n,'best',p,'next',[(round(float(x[0]),3),x[1]) for x in q[1:5]])
    for k,t in((f,'fitted storms'),((E.year>=2022).to_numpy()&ok,'later years, all gauges'),(E.new_gauge.to_numpy()&ok,'gauges never fitted')): F.say(E[k],m[k],t)
    if n=='D':
        m=[m for _,p,m in Z['D'] if p==(1,.03,.1)][0]; print('the first choice (1,.03,.1), same storms')
        for k,t in((f,'fitted storms'),((E.year>=2022).to_numpy()&ok,'later years, all gauges'),(E.new_gauge.to_numpy()&ok,'gauges never fitted')): F.say(E[k],m[k],t)
