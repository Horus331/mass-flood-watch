"""One year of the national fire incident files (NFIRS public release, FEMA/USFA GeoPackage) -> water calls in Massachusetts.
Runs on GitHub Actions. House and apartment numbers, incident numbers and the matched address are never read into the output.
Usage: nfirs_extract.py YEAR.gpkg YEAR OUTDIR     prints counts only
"""
import csv, gzip, hashlib, os, sqlite3, struct, sys
from collections import Counter
f, year, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
c = sqlite3.connect(f'file:{f}?mode=ro', uri=True); c.text_factory = lambda b: b.decode('utf-8', 'replace')
BB = (-72.5, 41.9, -71.0, 42.85)


def water(t, acts):
    s = str(t or '')[:3]
    return s in ('360', '361', '363', '365', '520', '521', '522') or (len(s) == 3 and s[0] == '8') or '66' in acts or '79' in acts


def pt(b):
    if not b: return None, None
    e = [0, 32, 48, 48, 64][(b[3] >> 1) & 7]; o = 8 + e
    if b[3] & 16: return None, None
    return struct.unpack_from('<dd' if b[o] else '>dd', b, o + 5)


A = {}
for k, g, st, sc, at, lt, pre, nm, ty, su, city, z, xs in c.execute('select INCIDENT_KEY,Shape,Status,Score,Addr_type,LOC_TYPE,STREET_PRE,STREETNAME,STREETTYPE,STREETSUF,CITY,ZIP5,X_STREET from incidentaddress where STATE="MA"'):
    x, y = pt(g); A[k] = (x, y, st, sc, at, lt, ' '.join(s for s in (pre, nm, ty, su) if s), city, z, xs)
print(year, 'MA addresses', len(A))
W = []; month = Counter(); cell = Counter(); types = Counter(); n = 0; bad = 0
for r in c.execute('select INCIDENT_KEY,FDID,INC_DATE,INC_TYPE,AID,ALARM,LU_CLEAR,ACT_TAK1,ACT_TAK2,ACT_TAK3,PROP_USE,EXP_NO from basicincident where STATE="MA"'):
    k, fd, d, t, aid, al, cl, a1, a2, a3, pu, ex = r; n += 1; acts = {str(a) for a in (a1, a2, a3) if a}
    a = A.get(k); bad += a is None; a = a or (None,) * 10; d = str(d).zfill(8)          # MMDDYYYY
    month[(fd, (a[7] or '').upper(), d[4:] + '-' + d[:2], water(t, ()) and str(t)[:3] or 'other')] += 1
    if a[0] and BB[0] < a[0] < BB[2] and BB[1] < a[1] < BB[3]: cell[(round(a[0], 3), round(a[1], 3))] += 1
    if water(t, acts):
        types[str(t)] += 1
        W.append((hashlib.sha256(('mfw' + k).encode()).hexdigest()[:12], fd, d, t, aid, al, cl, a1, a2, a3, pu, ex) + a)
print('incidents', n, 'without address row', bad, 'water-type rows', len(W), types.most_common(30))
print('address match types', Counter((w[14], w[16]) for w in W).most_common(12))


def wr(n, head, rows):
    with gzip.open(os.path.join(out, f'{n}_{year}.csv.gz'), 'wt', newline='') as fo: w = csv.writer(fo); w.writerow(head.split()); w.writerows(rows)


wr('water', 'id fdid date type aid alarm clear act1 act2 act3 prop_use exp lon lat status score addr_type loc_type street city zip cross', W)
wr('month', 'fdid city month type n', [k + (v,) for k, v in month.items()])
wr('cells', 'lon lat n', [k + (v,) for k, v in cell.items()])
wr('dept', 'fdid name city', c.execute('select FDID,FD_NAME,FD_CITY from fdheader where STATE="MA"'))
if year == '2021': wr('codes', 'field code text', c.execute('select fieldid,code_value,code_descr from codelookup'))
