"""Is rain inside an hour as uneven as the pipes step assumes? Rule: flood/rules/rain.md. python -m flood.checks.uneven_hour"""
import csv, numpy as np
R = list(csv.reader(open('flood/data/minute_rain.csv')))[1:]; st = np.array([r[0] for r in R]); m = np.array([r[2:] for r in R], float); p = m.sum(1)
fit = np.isin(st, ['ORH', 'OWD', 'BOS']); above = lambda C: np.maximum(m - C / 12, 0).sum(1); form = lambda C, b=1: p * np.exp(-b * C / p)
print(len(p), 'hours; middle', np.median(p).round(1), 'mm, most', p.max().round(1))
for C in (25, 50, 88): print(f'above {C} mm/h: measured {above(C).sum():.0f} mm, formula {form(C).sum():.0f}, ratio {form(C).sum() / above(C).sum():.2f}; by hour size 10 to 20 / 20 to 35 / 35+: ' + ' / '.join(f'{form(C)[q].sum() / max(above(C)[q].sum(), .1):.2f} (n {q.sum()})' for q in (p < 20, (p >= 20) & (p < 35), p >= 35)))
B = np.arange(.3, 3, .02); e = [sum(abs(np.log(form(C, b)[fit].sum() / above(C)[fit].sum())) for C in (25, 50)) for b in B]; b = B[int(np.argmin(e))]; print('best b on three stations', b.round(2), 'on the other two:', [round(float(form(C, b)[~fit].sum() / above(C)[~fit].sum()), 2) for C in (25, 50, 88)])
