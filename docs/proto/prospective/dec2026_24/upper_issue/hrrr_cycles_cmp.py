import sys,json,numpy as np,pandas as pd
sys.path.insert(0,'/tmp/mfw/proto'); import forecast as F, hrrr_rain
V0,V1=pd.Timestamp('2026-12-24T15:00'),pd.Timestamp('2026-12-25T06:00')  # hours ending 15Z..06Z
out={}
for c in ['2026-12-24T12Z','2026-12-24T13Z','2026-12-24T14Z','2026-12-24T15Z']:
    init=hrrr_rain.parse_init(c);init=pd.Timestamp(init).tz_localize(None) if pd.Timestamp(init).tzinfo else pd.Timestamp(init);H=hrrr_rain.horizon(init)
    R,g,miss=F.fetch_gate(init,H)
    ends=[init+pd.Timedelta(hours=h+1) for h in range(H)]
    sel=[i for i,e in enumerate(ends) if V0<=e<=V1]
    mi=[i+1 for i in sel if (i+1) in miss]
    Rs=R[sel][:,g.inside]; tot=Rs.sum(0); m6,a6=F.running_max(Rs,6)
    k=int(np.argmax(m6)); lo=g.lon.ravel()[g.inside][k]; la=g.lat.ravel()[g.inside][k]
    town=[n.title() for (n,_,_),idx in zip(g.towns,g.town_pts) if np.any(np.nonzero(g.inside)[0][k]==idx)]
    out[c]=dict(hours=len(sel),last_end=str(ends[sel[-1]]),missing=mi,mean_mm=round(float(tot.mean()),1),max_mm=round(float(tot.max()),1),
               max6h_mm=round(float(m6.max()),1),max6h_end=str(ends[sel[a6[k]+5]] if a6[k]+5<len(sel) else ''),max6h_at=[round(float(lo),3),round(float(la),3)],town=town[:1],n_points=int(g.inside.sum()))
    print(c,out[c],flush=True)
json.dump(out,open(sys.argv[1],'w'),indent=1)
