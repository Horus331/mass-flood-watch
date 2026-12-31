import pandas as pd,numpy as np,glob
P='priv/'
def series():
    R=pd.concat([pd.read_csv(f) for f in glob.glob(P+'d/rain_points*/rain_*.csv.gz')]).drop_duplicates(['day','lat','lon']); R=R[R.h1.astype(str)!='ERR']
    H=R[[f'h{h}' for h in range(1,25)]].apply(pd.to_numeric,errors='coerce').values*25.4
    d={}
    for (a,b,c),v in zip(R[['day','lat','lon']].values,H): d[(a,round(b,2),round(c,2))]=v
    return d
def feat(utc,lat,lon,D):
    out=[]
    for u,la,lo in zip(utc,lat,lon):
        q=(round(round(la/.05)*.05,2),round(round(lo/.05)*.05,2)); a=D.get((str((u-pd.Timedelta(days=1)).date()),)+q); b=D.get((str(u.date()),)+q)
        if a is None or b is None or np.isnan(np.r_[a,b]).mean()>.2: out.append((np.nan,)*3); continue
        s=np.nan_to_num(np.r_[a,b]); k=24+u.hour              # s[k] = hour ending at u.hour+1, the hour of the call
        out.append((s[max(0,k-5):k+1].max(),s[max(0,k-5):k+1].sum(),s[max(0,k-23):k+1].sum()))
    return np.array(out)
def grade(m1,s6,s24):          # fixed before the hourly rain was seen (working notes, Dec 31)
    heavy=(m1>=10)|(s6>=20)|(s24>=40); some=s24>=15
    return np.where(np.isnan(m1),'?',np.where(heavy,'heavy',np.where(some,'some','little')))
