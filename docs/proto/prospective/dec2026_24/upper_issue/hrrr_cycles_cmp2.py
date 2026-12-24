import sys,json,numpy as np,pandas as pd
sys.path.insert(0,'/tmp/mfw/proto'); import forecast as F, hrrr_rain
W={'common_17z_07z':(pd.Timestamp('2026-12-24T17:00'),pd.Timestamp('2026-12-25T07:00')),'to_25dec12z':(pd.Timestamp('2026-12-24T17:00'),pd.Timestamp('2026-12-25T12:00'))}
out={}
for c in sys.argv[2:]:
    init=hrrr_rain.parse_init(c);init=pd.Timestamp(init);init=init.tz_localize(None) if init.tzinfo else init
    H=hrrr_rain.horizon(init)
    try: R,g,miss=F.fetch_gate(init,H)
    except SystemExit as e: out[c]=str(e);print(c,e,flush=True);continue
    ends=[init+pd.Timedelta(hours=h+1) for h in range(H)];o={}
    for wk,(V0,V1) in W.items():
        sel=[i for i,e in enumerate(ends) if V0<=e<=V1]
        Rs=R[sel][:,g.inside];tot=Rs.sum(0);m6,a6=F.running_max(Rs,6);k=int(np.argmax(m6));pt=np.nonzero(g.inside)[0][k]
        town=[n.title() for (n,_,_),idx in zip(g.towns,g.town_pts) if pt in idx][:1]
        hm=Rs.mean(1);pk=int(np.argmax(hm))
        o[wk]=dict(hours=len(sel),last_end=str(ends[sel[-1]]),missing=[i+1 for i in sel if (i+1) in miss],mean_mm=round(float(tot.mean()),1),max_mm=round(float(tot.max()),1),
                   max6h_mm=round(float(m6.max()),1),max6h_town=town,peak_hour_end=str(ends[sel[pk]]),peak_hour_mean_mm=round(float(hm[pk]),1))
    out[c]=o;print(c,o,flush=True)
json.dump(out,open(sys.argv[1],'w'),indent=1)
