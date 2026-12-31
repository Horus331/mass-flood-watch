#!/usr/bin/env python3
"""Third search for storm-drain maps (26 Dec 2026): read public documents in bulk. A fetch tool sees only a page's words, so a drawing without words is missed;
here every page of every document is looked at for line work or a scanned sheet about drains.
Sources: 1. the addresses in proto/pipes_bulk_urls.json (found by search); 2. the permit reports on EPA's two by-town pages; 3. the towns' own web sites, followed
from their front page under each site's robots.txt, one request at a time. A refusal is written down and left. No sign-in, no forms.
First pass: an index only (address, page numbers, counts of drain words and of line work), committed in the open. No page text and no pictures are kept,
because pages can hold names and contacts. Second pass ('pick'): from the pages chosen in proto/pipes_bulk_pick.json, the line work and the drain, size and
street labels. Usage: pipes_bulk.py <out> <shard> <of> [listed|crawl|pick]"""
import collections, gzip, hashlib, html, json, os, re, sys, threading, time, urllib.error, urllib.parse, urllib.request, urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
import pymupdf
pymupdf.TOOLS.mupdf_display_errors(False)
OUT, S, N, MODE = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; os.makedirs(OUT, exist_ok=True)
T0 = time.time(); LIMIT = (62 if MODE.startswith('crawl') else 50) * 60; UA = 'research-download'
J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pipes_bulk_urls.json')))
towns = sorted(J['towns']); mine = [t for i, t in enumerate(towns) if i % N == S]
DR = re.compile(r'catch\s*basins?|\bC\.?B\.?\b|\bD\.?M\.?H\.?\b|storm\s*(?:drain|sewer|water)|\bdrain(?:age|s)?\b|\bRCP\b|\bHDPE\b|\bCMP\b|outfall', re.I)
SIZE = re.compile(r'\b\d{1,2}\s*(?:"|\'\'|”|in\.?|inch)\s*(?:RCP|HDPE|CMP|PVC|DRAIN|ADS|CPP|D\b|VCP|CI|DI)', re.I)
GOOD = re.compile(r'storm|drain|engineer|dpw|public.?works|highway|sewer|\bgis\b|map|planning|conservation|hazard|mvp|capital|subdivision|\bplans?\b|as.?built|culvert|outfall|idde|ms4|npdes|swmp|infrastructure|utilit|road|street|project|water|construct|design|document', re.I)
SKIP = re.compile(r'agenda|minutes|calendar|event|login|signin|account|facebook|twitter|instagram|youtube|mailto:|tel:|javascript|\.(?:jpg|jpeg|png|gif|css|js|ico|svg|mp4|mp3|docx?|xlsx?|pptx?|zip)(?:\?|$)|form|jobs?|employ|library|recreation|school-committee|election|tax|assessor|payment', re.I)
KEYS = {'legend': r'\blegend\b', 'cb': r'catch\s*basin|\bCB', 'pipe': r'drain(?:age)?\s*(?:pipe|line|main)|storm\s*(?:drain|sewer|water)\s*(?:pipe|line|main)|gravity\s*main', 'outfall': r'outfall', 'manhole': r'manhole|\bDMH', 'catchment': r'catchment',
        'inv': r'\bINV\b|I\s*=\s*\d', 'rim': r'\bRIM\b|R\s*=\s*\d', 'existing': r'\bexist', 'proposed': r'\bprop', 'station': r'\bSTA\b', 'asbuilt': r'as.?built|record (?:plan|drawing)', 'sewer': r'\bsewer', 'street': r'\b(?:ST|STREET|ROAD|RD|AVE|AVENUE|LANE|DRIVE)\b'}
index, seen, size = [], set(), 0
def get(u, cap=250e6, t=90):
    r = urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(u, safe=":/?&=%#+,;@()!$'*~[]"), headers={'User-Agent': UA}), timeout=t)
    b = r.read(int(cap) + 1); return (b if len(b) <= cap else None), r.headers.get('Content-Type', ''), r.geturl()
LOCK = threading.Lock()              # the PDF reader is not safe in threads
def scan(b, u, town, src):
    with LOCK: scan1(b, u, town, src)
def scan1(b, u, town, src):
    global size
    h = hashlib.sha256(b).hexdigest()[:12]
    if h in seen: return
    seen.add(h); rec = {'id': h, 'town': town, 'url': u, 'src': src, 'mb': round(len(b) / 1e6, 1), 'pages': 0, 'cand': []}; index.append(rec)
    try: doc = pymupdf.open(stream=b, filetype='pdf')
    except Exception as e: rec['error'] = repr(e)[:80]; return
    rec['pages'] = len(doc); t1 = time.time()
    if doc.needs_pass: rec['error'] = 'locked'; return
    for i in range(len(doc)):
        if time.time() - t1 > 240: rec['cut_at'] = i; break
        try:
            p = doc[i]; txt = p.get_text(); w = len(DR.findall(txt)); z = len(SIZE.findall(txt)); L = max(p.rect.width, p.rect.height); im = p.get_images()
            vec = sum(len(doc.xref_stream(x) or b'') for x in p.get_contents()[:20]); xo = p.get_xobjects() if vec < 60000 else []
            vec += sum(len(doc.xref_stream(x[0]) or b'') for x in xo[:10] if doc.xref_get_key(x[0], 'Subtype')[1] == '/Form')
        except Exception: continue
        drawn = vec > 150000 and w >= 2 and len(txt) < 40000
        plan = L > 1000 and w >= 3
        scan_ = bool(im) and len(txt) < 200 and L > 1000                       # a large sheet that is only a picture
        smallscan = bool(im) and len(txt) < 60 and L <= 1000 and src.startswith('epa')
        if not (drawn or plan or scan_ or smallscan): continue
        c = {'p': i + 1, 'L': round(L), 'w': w, 'z': z, 'vec': vec, 'im': len(im), 'chars': len(txt), 'k': 'drawn' if drawn else 'plan' if plan else 'scan' if scan_ else 'small'}
        rec['cand'].append(c)
        c['words'] = {k: n for k, n in ((k, len(re.findall(r, txt, re.I))) for k, r in KEYS.items()) if n}; c['geo'] = 'Measure' in doc.xref_object(p.xref) or '/VP' in doc.xref_object(p.xref)
    print(town, src, rec['pages'], 'pages', len(rec['cand']), 'candidates', u[:120], flush=True)
def pdf(u, town, src):
    if time.time() - T0 > LIMIT: index.append({'town': town, 'url': u, 'src': src, 'error': 'time'}); return None
    try: b, ct, f = get(u)
    except urllib.error.HTTPError as e: index.append({'town': town, 'url': u, 'src': src, 'error': e.code}); return None
    except Exception as e: index.append({'town': town, 'url': u, 'src': src, 'error': repr(e)[:80]}); return None
    if b is None: index.append({'town': town, 'url': u, 'src': src, 'error': 'larger than 250 MB'}); return None
    if b[:1024].lstrip()[:5] == b'%PDF-' or b'%PDF-' in b[:1024]: scan(b, u, town, src); return None
    return b, ct, f
LINK = re.compile(r'<a\b[^>]*?href\s*=\s*["\']([^"\']+)["\'][^>]*>(.*?)</a>', re.I | re.S)
def links(b, base):
    s = b.decode('utf-8', 'replace'); return [(urllib.parse.urljoin(base, html.unescape(a.strip())).split('#')[0], re.sub(r'<[^>]+>|\s+', ' ', html.unescape(t)).strip()[:140]) for a, t in LINK.findall(s)]
sites = {}
KEEP = re.compile(r'^OF-|drain|storm|catch|\bCB|DMH|MH\b|RCP|HDPE|CMP|PVC|VCP|\bCI\b|\bDI\b|\bINV|RIM|I=|R=|outfall|manhole|legend|scale|pipe|culvert|\d+\s*(?:"|\'\'|”|in\b)|sewer|water|gas|^[\d.,+\-\s=]+$|\b(?:ST|STREET|ROAD|RD|AVE|AVENUE|LANE|LN|DRIVE|DR|CIR|CIRCLE|WAY|CT|COURT|ROUTE|HWY)\b\.?$', re.I)
def lines(p):
    G = collections.defaultdict(list)
    for d in p.get_drawings():
        key = json.dumps([d['type'], [round(c, 3) for c in d.get('color') or []], [round(c, 3) for c in d.get('fill') or []], round(d.get('width') or 0, 2), d.get('layer') or '', d.get('dashes') or '']); cur = []
        for it in d['items']:
            if it[0] == 'l': a, z = it[1], it[2]
            elif it[0] == 'c': a, z = it[1], it[4]
            else: r = it[1] if it[0] == 're' else it[1].rect; G[key].append([round(r.x0, 1), round(r.y0, 1), round(r.x1, 1), round(r.y1, 1)]); continue
            if not cur or abs(cur[-2] - a.x) > .05 or abs(cur[-1] - a.y) > .05:
                if cur: G[key].append(cur)
                cur = [round(a.x, 2), round(a.y, 2)]
            cur += [round(z.x, 2), round(z.y, 2)]
        if cur: G[key].append(cur)
    out = []
    for k, v in sorted(G.items(), key=lambda kv: -len(kv[1])):
        t, c, f, w, lay, dash = json.loads(k); out.append({'type': t, 'color': c, 'fill': f, 'width': w, 'layer': lay, 'dashes': dash, 'n': len(v), 'lines': v[:2000] if t == 'f' and len(v) > 30000 else v})
    return out
SIZE = re.compile(r'(?:\d+ ?(?:LF|FT|\')[ .-]*)?\b\d+(?:\.\d)? ?["”] ?(?:RCP|HDPE|PVC|CMP|CPP|ACCMP|VCP|CLAY|DI|CI|DRAIN)\b', re.I); NOTDRAIN = re.compile(r'WATER|SEWER|GAS|GATE|VALVE|HYD|TEE|FIRE|SERVICE|DICL|DIP\b|\bCAP\b|REMOVE|ABANDON|R&D', re.I)
STREET = re.compile(r"^[A-Z][A-Z .']{2,28} (?:STREET|ROAD|AVENUE|LANE|DRIVE|SQUARE)$", re.I)
def OK(s): return bool((SIZE.search(s) and not NOTDRAIN.search(s)) or STREET.match(s) or re.match(r'^OF-\d', s))
def pages():
    for i, x in enumerate(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pipes_bulk_pick.json')))):
        if i % N != S: continue
        try: doc = pymupdf.open(stream=get(x['url'])[0], filetype='pdf')
        except Exception as e: print(x['name'], repr(e)[:100], flush=True); continue
        for q in x['pages']:
            if q > len(doc): continue
            p = doc[q - 1]; vp = doc.xref_get_key(p.xref, 'VP'); refs, got, tx = [int(v) for v in re.findall(r'(\d+) 0 R', vp[1])], set(), [vp[1]]
            while refs and len(got) < 60:
                v = refs.pop()
                if v in got: continue
                got.add(v); o = doc.xref_object(v); tx.append(f'{v}: {o}'); refs += [int(y) for y in re.findall(r'(\d+) 0 R', o)] if len(o) < 3000 else []
            T = [[z['font'], z['text'], z['color'], round(z['origin'][0], 1), round(z['origin'][1], 1), round(z['size'], 1)] for bl in p.get_text('dict')['blocks'] for l in bl.get('lines', []) for z in l['spans'] if z['text'].strip() and (len(z['text'].strip()) <= 2 or KEEP.search(z['text'].strip()))]
            if not x.get('map'): T = [t for t in T if OK(re.sub(r'\s+', ' ', t[1]).strip())]      # a street plan can carry owners' names, so only drain sizes and street names are kept, never its line work
            m = {'page': q, 'size_pt': [round(p.rect.width), round(p.rect.height)], 'rotation': p.rotation, 'images': len(p.get_images()), 'mediabox': [round(v, 1) for v in p.mediabox], 'vp': ' || '.join(tx)[:12000] if vp[1] != 'null' else ''}
            if x.get('jpg'): p.get_pixmap(dpi=min(200, int(2600 / (max(p.rect.width, p.rect.height) / 72)))).save(f"{OUT}/{x['name']}_p{q}.jpg", jpg_quality=72)
            fn = f"{OUT}/{x['name']}_p{q}.json.gz"
            with gzip.open(fn, 'wt') as f: json.dump({'town': x['town'], 'url': x['url'], 'page': m, 'groups': lines(p) if x.get('map') else [], 'text': T}, f)
            print(fn, os.path.getsize(fn), flush=True)
            if os.path.getsize(fn) > 25e6: os.remove(fn)
if MODE == 'pick': pages(); sys.exit()
if MODE == 'listed':
    for x in [x for x in J['urls'] if (x['town'] if x['town'] in J['towns'] else 'ACTON') in mine]:
        r = pdf(x['url'], x['town'], 'listed')
        if r and 'html' in r[1]: index.append({'town': x['town'], 'url': x['url'], 'src': 'listed', 'error': 'web page'})
        time.sleep(.3)
    for page in ('https://www.epa.gov/npdes-permits/regulated-ms4-massachusetts-communities', 'https://www.epa.gov/npdes-permits/2003-small-ms4-general-permit-archives-massachusetts-new-hampshire'):
        try: b, ct, f = get(page)
        except Exception as e: index.append({'url': page, 'src': 'epa', 'error': repr(e)[:80]}); continue
        L = [(u, t) for u, t in links(b, f) if '.pdf' in u.lower() or '/documents/' in u.lower()]; print(page, len(L), flush=True)
        for t in mine:
            k = t.lower(); keys = {k.replace(' ', ''), k.replace(' ', '-'), k.replace(' ', '_')}
            for u, x in L:
                n = urllib.parse.unquote(u.lower().split('/')[-1])
                if any(re.match(q + r'(?![a-z]{3,})', n) or n.startswith(q) for q in keys): pdf(u, t, 'epa ' + x[:30]); time.sleep(.2)
else:
    K_ = lambda u: re.sub(r'(documentcenter/view/\d+).*', r'\1', re.sub(r'^https?://(www\.)?', '', u.lower())).rstrip('/')
    SEEN = set()
    if MODE == 'crawl2':      # a second, deeper pass: only the towns still without a pipe map, and no document read twice
        import glob
        for f in glob.glob('docs/proto/drains/bulk/index_*.json'): SEEN |= {K_(r['url']) for r in json.load(open(f))['index']}
        mine = [t for i, t in enumerate(json.load(open('proto/pipes_bulk_left.json'))) if i % N == S and t in J['towns']]; print(len(SEEN), 'documents already read;', mine, flush=True)
    def crawl(town):
        for host in J['towns'][town]:
            rp = urllib.robotparser.RobotFileParser()
            try: rp.parse(get(f'https://{host}/robots.txt', 1e6, 30)[0].decode('utf-8', 'replace').splitlines())
            except urllib.error.HTTPError as e:
                if e.code in (401, 403): sites[host] = 'refused'; continue
                rp.parse([])
            except Exception as e: sites[host] = repr(e)[:80]; continue
            delay = min(10, float(rp.crawl_delay(UA) or 0) or .6); q = [(0, f'https://{host}/', '')]; q += [(1, x['url'], 'x') for x in J['urls'] if urllib.parse.urlparse(x['url']).netloc.replace('www.', '') == host.replace('www.', '')]
            vis, docs, n, t0, bad = set(), 0, 0, time.time(), 0; base = host.replace('www.', '')
            while q and time.time() - t0 < 60 * 60 and time.time() - T0 < LIMIT and bad < 12:
                q.sort(key=lambda e: e[0]); d, u, t = q.pop(0); key = re.sub(r'^https?://(www\.)?', '', u).rstrip('/')
                m = re.search(r'documentcenter/view/(\d+)', key, re.I); key = f'{base}/dc/{m[1]}' if m else key
                if key in vis: continue
                vis.add(key)
                if K_(u) in SEEN: continue
                if not rp.can_fetch(UA, u): continue
                try: b, ct, f = get(u, 250e6, 60); bad = 0
                except urllib.error.HTTPError as e:
                    bad += e.code in (403, 429, 503); time.sleep(3 if e.code == 429 else delay); continue
                except Exception: time.sleep(delay); continue
                n += 1; time.sleep(delay)
                if b is None: index.append({'town': town, 'url': u, 'src': 'site', 'error': 'larger than 250 MB'}); continue
                if b'%PDF-' in b[:1024]: docs += 1; scan(b, u, town, 'site'); continue
                if 'html' not in ct or d > 5: continue
                for v, x in links(b, f):
                    h = urllib.parse.urlparse(v).netloc.lower().replace('www.', '')
                    ok = h == base or h.endswith('.' + base) or re.search(r'cms\d\.revize\.com|storage\.googleapis\.com|civicplus\.com|/files/vyhlif', v)
                    if not ok or not v.startswith('http') or SKIP.search(v) and not re.search(r'documentcenter|\.pdf', v, re.I): continue
                    doc = bool(re.search(r'documentcenter/view|\.pdf|/showdocument|/download|archive\.aspx\?adid', v, re.I)); s_ = f'{v} {x}'
                    if doc and re.search(r'agenda|minutes|warrant|budget|ballot|job|permit.?fee', s_, re.I): continue
                    pr = d + 1 - 1.5 * bool(re.search(r'storm|drain|idde|ms4|outfall|as.?built|culvert|swmp|sewer', s_, re.I)) - .5 * bool(GOOD.search(s_)) + (0 if doc or GOOD.search(s_) else 2)
                    q.append((pr, v, x))
            sites[host] = {'pages_and_files': n, 'pdf': docs, 'left_in_queue': len(q), 'stopped_by_refusals': bad >= 12}; print('SITE', town, host, sites[host], flush=True)
    with ThreadPoolExecutor(max(1, len(mine))) as ex: list(ex.map(crawl, mine))
json.dump({'index': index, 'sites': sites}, open(f'{OUT}/index_{MODE}_{S}.json', 'w'))
print('files read', len(index), 'candidate pages', sum(len(r.get('cand', [])) for r in index), round(size / 1e6), 'MB', round(time.time() - T0), 's')
