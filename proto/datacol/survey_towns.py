"""Which District 3 towns publish alert feeds and police dispatch logs, and what their robots.txt and site terms say. Reads a dozen pages a town; stores no log content."""
import sys, os, re, json, concurrent.futures as cf, urllib.parse as up, requests
sys.path.insert(0, os.path.dirname(__file__)); import web
OUT = 'docs/proto/datacol/survey'; os.makedirs(OUT, exist_ok=True)
towns = [l.strip() for l in open('proto/datacol/towns.txt') if l.strip()]
q = '''SELECT ?l ?w WHERE { ?t wdt:P131*/wdt:P361? wd:Q771 ; wdt:P774 ?f ; wdt:P856 ?w ; rdfs:label ?l . FILTER(lang(?l)="en") FILTER(STRSTARTS(?f,"25-")) }'''
sites = {}
try:
    r = requests.get('https://query.wikidata.org/sparql', params=dict(query=q, format='json'), headers={'User-Agent': web.UA}, timeout=55)
    for b in r.json()['results']['bindings']: sites.setdefault(b['l']['value'].upper(), b['w']['value'])
except Exception as e: print('wikidata', repr(e)[:200])
print('wikidata sites', len(sites))


def one(t):
    d = dict(town=t, site=sites.get(t) or sites.get(t + ' TOWN')); slug = t.lower().replace(' ', '')
    cand = ([d['site']] if d['site'] else []) + [f'https://www.{slug}ma.gov/', f'https://www.{slug}-ma.gov/', f'https://www.townof{slug}.com/']
    home = None
    for u in cand:
        u = re.sub(r'^http:', 'https:', u); r = web.get(u)
        d.setdefault('tries', []).append([u, r if isinstance(r, str) else r.status_code])
        if not isinstance(r, str) and r.ok and len(r.text) > 2000: home = r; break
    if home is None: return d
    d['home'] = home.url; h = up.urlsplit(home.url).netloc; p, st, txt = web.robots(h); d['robots_status'] = st; d['robots'] = txt[:3000]
    b = home.text; d['platform'] = ('civicengage' if 'CivicAlerts.aspx' in b or 'civicplus' in b.lower() and '.aspx' in b else 'civicplus_central' if '/sites/g/files/' in b else 'wordpress' if 'wp-content' in b else 'revize' if 'revize' in b.lower() else 'other')
    L = web.links(b, home.url); seen = set(); pol = []; logs = []; terms = []
    def scan(L, src):
        for u, x in L:
            if u in seen or not u.startswith('http'): continue
            s = (x + ' ' + up.urlsplit(u).path).lower()
            if re.search(r'terms|site polic|web.?site polic|disclaimer|copyright|privacy', s): terms.append([u, x]); seen.add(u)
            elif re.search(r'(police|dispatch|call|public|press|daily|weekly|arrest|incident).{0,12}\blogs?\b|\blogs?\b.{0,12}police|dispatch.?log|press.?log|/logs?[\d_-]', s) and not re.search(r'log ?in|blog|catalog', s): logs.append([u, x, src]); seen.add(u)
            elif re.search(r'police|public-safety|public safety', s) and not re.search(r'pdf|facebook|twitter|instagram|calendar|event', s): pol.append(u); seen.add(u)
    scan(L, 'home')
    for u in sorted(pol, key=len)[:7]:
        r = web.get(u)
        if not isinstance(r, str) and r.ok and 'html' in r.headers.get('content-type', ''): scan(web.links(r.text, r.url), u)
    d['police_pages'] = sorted(pol, key=len)[:7]; d['log_links'] = logs[:60]; d['n_log_links'] = len(logs)
    d['terms'] = []
    for u, x in terms[:3]:
        r = web.get(u)
        d['terms'].append(dict(url=u, label=x, text=(r if isinstance(r, str) else web.text(r.text)[:9000] if 'html' in r.headers.get('content-type', '') else r.headers.get('content-type'))))
    d['rss'] = {}
    base = f'https://{h}'
    for u in ([f'{base}/rss.aspx', f'{base}/RSSFeed.aspx?ModID=63&CID=All-0', f'{base}/RSSFeed.aspx?ModID=1&CID=All-newsflash.xml'] if d['platform'] == 'civicengage' else [f'{base}/rss.xml', f'{base}/feed/']):
        r = web.get(u); d['rss'][u] = r if isinstance(r, str) else [r.status_code, r.headers.get('content-type', ''), len(r.content), r.text[:300]]
    d['rss_links'] = [x for x in L if re.search(r'rss|/feed', x[0], re.I)][:8]
    return d


with cf.ThreadPoolExecutor(24) as ex: R = list(ex.map(lambda t: (lambda: one(t))(), towns))
json.dump(R, open(f'{OUT}/towns_survey.json', 'w'), indent=1)
for d in R: print(d['town'], d.get('home'), d.get('platform'), d.get('robots_status'), 'logs', d.get('n_log_links'), 'terms', [x['url'] for x in d.get('terms', [])][:2], 'rss', {k[-24:]: (v if isinstance(v, str) else v[:3]) for k, v in d.get('rss', {}).items()})
