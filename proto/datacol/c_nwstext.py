"""NWS Boston flood statements and warnings (public domain, IEM text archive): sentences that say flooding WAS reported or a road IS closed."""
import requests, re, os, csv, gzip, time, json, concurrent.futures as cf
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/nwstext'; os.makedirs(OUT, exist_ok=True)
def g(a):
    pil, y, h = a
    s, e = (f'{y}-01-01', f'{y}-07-01') if h == 0 else (f'{y}-07-01', f'{y+1}-01-01')
    for k in range(4):
        try:
            r = requests.get('https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py', params=dict(pil=pil, fmt='text', limit=3000, sdate=s, edate=e), headers=UA, timeout=150)
            if r.ok: return a, r.text
        except Exception as x: pass
        time.sleep(6 * (k + 1))
    return a, ''
import sys
jobs = [(p, y, h) for p in [sys.argv[1]] for y in range(int(sys.argv[2]), int(sys.argv[3])) for h in (0, 1)]
rows = []; n = {}
P = re.compile(r'(?i)(flood|water|impass|wash|submerg|inundat|strand)')
Q = re.compile(r'(?i)\b(report(ed|s|ing)?|closed|impassable|stranded|has been|have been|was |were |observed|washed out|rescue)\b')
with cf.ThreadPoolExecutor(4) as ex:
    for (p, y, h), t in ex.map(g, jobs):
        print(p, y, h, len(t), flush=True)
        prods = [x for x in re.split(r'\x01|\n(?=\d{3}\s*\n[A-Z]{4}\d\d K)', t) if len(x) > 200]; n[f'{p}{y}'] = n.get(f'{p}{y}', 0) + len(prods)
        for b in prods:
            m = re.search(r'\b[A-Z]{4}\d\d K[A-Z]{3} (\d{6})', b); d = re.search(r'\n(\d{3,4} [AP]M E[SD]T \w{3} (\w{3} \d+ \d{4}))', b); v = re.search(r'\.(\d{6}T\d{4}Z)-', b); body = re.sub(r'\s+', ' ', b)
            for s in re.split(r'(?<=[a-z\)]\.)\s+|\.\.\.\s*(?=[A-Z])|\* ', body):
                if P.search(s) and Q.search(s) and len(s) < 900 and not re.search(r'(?i)turn around|do not drive|most flood deaths|if you|never drive|caution', s): rows.append([p, d.group(1) if d else '', m.group(1) if m else '', v.group(1) if v else '', s.strip()])
S = set(); K = [r for r in rows if not (tuple(r) in S or S.add(tuple(r)))]
with gzip.open(f'{OUT}/sent_{sys.argv[1]}_{sys.argv[2]}.csv.gz', 'wt', newline='') as f: w = csv.writer(f); w.writerow(['product', 'issued_local', 'wmo_ddhhmm', 'vtec', 'sentence']); w.writerows(K)
json.dump(n, open(f'{OUT}/counts_{sys.argv[1]}_{sys.argv[2]}.json', 'w')); print(len(K)); [print(r) for r in K[::max(1, len(K) // 40)]]
