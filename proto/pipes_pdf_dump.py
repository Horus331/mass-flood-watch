#!/usr/bin/env python3
"""Read the line work of public PDF drainage maps (25 Dec 2026). A map exported from GIS keeps its pipes as vector lines, so they can be placed on the
ground from the road lines on the same sheet and checked against them (proto/pipes_pdf_register.py). Scanned maps have no lines and are only listed.
Public town documents, plain download; a refusal is written down and left. Runs in .github/workflows/pipes_public.yml. Needs pymupdf.
Writes <out>/<town>_p<page>.json.gz (line groups by drawing style, text with positions) and <out>/INDEX.json."""
import collections, gzip, json, os, re, sys, urllib.request
import pymupdf
GEO_ONLY = len(sys.argv) > 2            # second argument: only the index with the corner coordinates
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = '/DocumentCenter/View/'
PDFS = {
 'harvard': 'https://www.harvard-ma.gov' + D + '388/Stormwater-Catch-Basins-and-Culverts-Map-PDF',
 'bellingham': 'https://www.bellinghamma.org' + D + '538/Storm-Drain-Infrastructure-Map-PDF',
 'littleton': 'https://www.littletonma.org' + D + '1288/Stormwater-Drainage-Infrastructure-Map-PDF',
 'clinton': 'https://www.clintonma.gov' + D + '1730/Clinton-Illicit-Discharge-Detection-and-Elimination-Plan-IDDE',
 'douglas': 'https://douglas-ma.gov' + D + '1659/Douglas-IDDE-Plan-final',
 'acton': 'https://actonma.gov' + D + '5488/20181101-Town-of-Acton---SWMP',
 'ayer': 'https://www.ayer.ma.us/sites/g/files/vyhlif2756/f/pages/ayer_swmp_06-2021.pdf',
 'upton': 'https://www.uptonma.gov' + D + '1980/Stormwater-Management-Program-V3---Appendices',
 'southborough': 'https://www.southboroughma.gov' + D + '522/2019-06-20_om_plan-PDF',
 'hopedale': 'https://hopedale-ma.gov' + D + '5945/Hopedale-IDDE-Plan-2026-with-Appendices',
 'lunenburg': 'https://lunenburgma.gov' + D + '1036/Illicit-Discharge-Detection-and-Elimination-IDDE-Plan',
 'uxbridge': 'https://uxbridge-ma.gov' + D + '950/NPDES-MS4-Stormwater-Atlas',
 'groton': 'https://portal.grotonma.gov/storage/Earth_Removal_Stormwater_Advisory_Committee/Municipal_Storm_Drain_System_Map.pdf',
 'leicester': 'https://www.leicesterma.org' + D + '398/Leicester-Stormwater-Management-Program-plan-PDF',
 'paxton': 'https://paxtonma.gov' + D + '1025/Paxton-NPDES-Phase-II-Map',
 'charlton': 'https://www.townofcharlton.net' + D + '2415/Charlton-IDDE-Plan-PDF',
 'blackstone': 'https://www.townofblackstone.org' + D + '1966/Stormwater-Management-Plan---September-2024-6',
 'oxford': 'https://oxfordma.us' + D + '3036/Oxford-Stormwater-Management-Plan-September-10-2026',
 'oxford_2008': 'https://www.oxfordma.us' + D + '655/Stormwater-Inventory-Map-PDF',
 'sutton': 'https://suttonma.gov' + D + '342/Stormwater-Management-Plan',
 'franklin': 'https://www.franklinma.gov' + D + '1331/Stormwater-Management-Plan-Updates-2024-PDF',
 'southbridge': 'https://www.ci.southbridge.ma.us' + D + '445/Idde-Plan-2021-09-21-PDF',
 'sterling': 'https://www.sterling-ma.gov' + D + '871/View-the-SWMP-PDF',
 'boxborough': 'https://boxborough-ma.gov' + D + '1996/Boxborough-IDDE-Plan-2021-update',
}
WANT = re.compile(r'catch\s*basin|outfall|drain\s*(line|pipe|feature|manhole)|storm\s*(drain|water)\s*(line|pipe|infra|system)', re.I)
index = {}
have = {f.split('_p')[0] for f in os.listdir(OUT)}
for town, u in PDFS.items():
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-download'}), timeout=120) as r: b = r.read()
        doc = pymupdf.open(stream=b, filetype='pdf')
    except Exception as e:
        index[town] = {'url': u, 'error': repr(e)[:160]}; print(town, 'FAILED', repr(e)[:160], flush=True); continue
    rec = index[town] = {'url': u, 'bytes': len(b), 'pages': len(doc), 'maps': []}
    for i, p in enumerate(doc):
        big = max(p.rect.width, p.rect.height) > 1000; txt = p.get_text()
        if not big and not (WANT.search(txt) and len(txt) < 6000): continue
        dr = p.get_drawings()
        m = {'page': i + 1, 'size_pt': [round(p.rect.width), round(p.rect.height)], 'rotation': p.rotation, 'paths': len(dr), 'images': len(p.get_images()), 'text_chars': len(txt),
             'matches': bool(WANT.search(txt)), 'geo': 'Measure' in doc.xref_object(p.xref) or 'VP' in doc.xref_object(p.xref)}
        if m['geo'] and big:                                                                   # GeoPDF: page box and the longitude/latitude of its corners
            vp = doc.xref_get_key(p.xref, 'VP'); refs = [int(x) for x in re.findall(r'(\d+) 0 R', vp[1])]; seen, txts = set(), [vp[1]]
            while refs:
                x = refs.pop()
                if x in seen or len(seen) > 60: continue
                seen.add(x); o = doc.xref_object(x); txts.append(f'{x}: {o}'); refs += [int(y) for y in re.findall(r'(\d+) 0 R', o)] if len(o) < 3000 else []
            m['vp'] = ' || '.join(txts)[:12000]; m['mediabox'] = [round(v, 1) for v in p.mediabox]
        if not big and len(dr) < 1500 and not m['images']: continue
        rec['maps'].append(m)
        if len(dr) < 1500 or not (m['matches'] or len(txt) < 400): continue
        if GEO_ONLY and town in have: continue
        G = collections.defaultdict(list)
        for d in dr:
            key = json.dumps([d['type'], [round(c, 3) for c in d.get('color') or []], [round(c, 3) for c in d.get('fill') or []], round(d.get('width') or 0, 2), d.get('layer') or '', d.get('dashes') or ''])
            pts, cur = [], []
            for it in d['items']:
                if it[0] == 'l': a, z = it[1], it[2]
                elif it[0] == 'c': a, z = it[1], it[4]
                else:
                    q = it[1]; r = q if it[0] == 're' else q.rect; pts.append([round(r.x0, 1), round(r.y0, 1), round(r.x1, 1), round(r.y1, 1)]); continue
                if not cur or abs(cur[-2] - a.x) > .05 or abs(cur[-1] - a.y) > .05:
                    if cur: pts.append(cur)
                    cur = [round(a.x, 2), round(a.y, 2)]
                cur += [round(z.x, 2), round(z.y, 2)]
            if cur: pts.append(cur)
            G[key] += pts
        groups = []
        for k, v in sorted(G.items(), key=lambda kv: -len(kv[1])):
            t, c, f, w, lay, dash = json.loads(k)
            if t == 'f' and len(v) > 30000: v = v[:2000]                                       # filled background areas are not needed whole
            groups.append({'type': t, 'color': c, 'fill': f, 'width': w, 'layer': lay, 'dashes': dash, 'n': len(G[k]), 'lines': v})
        T = [[s['font'], s['text'], s['color'], round(s['origin'][0], 1), round(s['origin'][1], 1), round(s['size'], 1)]
             for bl in p.get_text('dict')['blocks'] for l in bl.get('lines', []) for s in l['spans'] if s['text'].strip()]
        fn = f'{town}_p{i + 1}.json.gz'
        with gzip.open(os.path.join(OUT, fn), 'wt') as f: json.dump({'town': town, 'url': u, 'page': m, 'groups': groups, 'text': T}, f)
        m['file'] = fn; m['groups'] = len(groups)
        if os.path.getsize(os.path.join(OUT, fn)) > 25e6: os.remove(os.path.join(OUT, fn)); m['file'] = 'too large'
        p.get_pixmap(matrix=pymupdf.Matrix(1400 / max(p.rect.width, p.rect.height), 1400 / max(p.rect.width, p.rect.height))).save(os.path.join(OUT, f'{town}_p{i + 1}.jpg'))
    print(town, json.dumps(rec['maps'])[:600], flush=True)
json.dump(index, open(os.path.join(OUT, 'GEO.json' if GEO_ONLY else 'INDEX.json'), 'w'), indent=1)
