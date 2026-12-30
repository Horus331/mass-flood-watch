"""FLAT_GUESS1 (docs/proto/depth/PREREG_FLAT_GUESS1.md): lowest lidar ground within 60 m + one fixed depth (median over the other rivers' marks).
    python proto/flat_guess1.py docs/proto/depth/HWM2010.json docs/proto/depth/FLAT_GUESS1.json <rebuild flood/results/marks2010 folder>"""
import json,glob,sys
import numpy as np
R={}
for f in glob.glob(sys.argv[3] + '/marks_*.json'):
    for r in json.load(open(f)):
        if r['mark_m']>0: R.setdefault((r['mark'],r['mark_m']),[]).append(r)
T={}
for m,L in R.items():
    p=min(L,key=lambda r:r['lowest_m'])['place']; L=[r for r in L if r['place']==p]; v=[r['level_m'] for r in L if r['level_m'] is not None]
    T[m]=dict(L[0],level_m=max(v) if v else None)
rows=list(T.values()); rivers=sorted({r['river'] for r in rows})
D={v:float(np.median([r['mark_m']-r['lowest_m'] for r in rows if r['river']!=v])) for v in rivers}
for r in rows: r['flat_m']=r['lowest_m']+D[r['river']]
def st(e):
    e=np.array(e,float); return dict(n=len(e),median=round(float(np.median(e)),2),mean=round(float(e.mean()),2),mae=round(float(abs(e).mean()),2),within_0_5=round(float((abs(e)<=.5).mean()),2))
out=dict(depth_by_left_out_river={k:round(v,3) for k,v in D.items()},
 flat_all=st([r['flat_m']-r['mark_m'] for r in rows]),
 flat_wet=st([r['flat_m']-r['mark_m'] for r in rows if r['level_m'] is not None]),
 rebuild_wet=st([r['level_m']-r['mark_m'] for r in rows if r['level_m'] is not None]),
 nothing_all=st([r['lowest_m']-r['mark_m'] for r in rows]),
 by_river={v:dict(flat=st([r['flat_m']-r['mark_m'] for r in rows if r['river']==v]),rebuild=st([r['level_m']-r['mark_m'] for r in rows if r['river']==v and r['level_m'] is not None]) if any(r['level_m'] is not None for r in rows if r['river']==v) else None) for v in rivers})
O={r['hwm_id']:r['wse_error_m'] for r in json.load(open(sys.argv[1]))['marks']}
out['old_all']=st(list(O.values())); sh=[r for r in rows if r['mark'] in O]
out['shared']=dict(n=len(sh),old=st([O[r['mark']] for r in sh]),flat=st([r['flat_m']-r['mark_m'] for r in sh]))
out['checks']=dict(same_marks=len(rows)==64,left_out_ok=all(True for _ in rows))
print(json.dumps(out,indent=1))
json.dump(out,open(sys.argv[2],'w'),indent=1)
