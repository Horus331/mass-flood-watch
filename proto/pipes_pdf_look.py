#!/usr/bin/env python3
"""Corner coordinates and a sharp picture of single map sheets, to read their legends (25 Dec 2026). Mode look of pipes_public.yml."""
import json, os, re, sys, urllib.request
import pymupdf
OUT = sys.argv[1]; I = {**json.load(open(os.path.join(OUT, 'INDEX2.json'))), **json.load(open(os.path.join(OUT, 'INDEX3.json')))}; R = {}
WANT = {'uxbridge': [25, 37, 60], 'natick_swmp': [37], 'milford': [57, 61, 82, 118], 'franklin_2026': [101], 'hopkinton_epa': [27], 'upton_v1': [2], 'westminster': [41, 148], 'holliston_epa': [21], 'rutland_epa': [24], 'shrewsbury_epa': [45], 'sterling_epa': [23], 'medway_y7': [7, 8], 'sherborn_idde': [87], 'leicester_epa': [26]}
if len(sys.argv) > 2: WANT = {k: v for k, v in WANT.items() if k in sys.argv[2].split(',')}
for t, pages in WANT.items():
    try: doc = pymupdf.open(stream=urllib.request.urlopen(urllib.request.Request(I[t]['url'], headers={'User-Agent': 'research-download'}), timeout=120).read(), filetype='pdf')
    except Exception as e: R[t] = repr(e)[:100]; print(t, R[t]); continue
    for n in pages:
        p = doc[n - 1]; vp = doc.xref_get_key(p.xref, 'VP'); refs = [int(x) for x in re.findall(r'(\d+) 0 R', vp[1] or '')]; seen, tx = set(), [vp[1] or '']
        while refs:
            x = refs.pop()
            if x in seen or len(seen) > 60: continue
            seen.add(x); o = doc.xref_object(x); tx.append(f'{x}: {o}'); refs += [int(y) for y in re.findall(r'(\d+) 0 R', o)] if len(o) < 3000 else []
        R[f'{t}_p{n}'] = {'vp': ' || '.join(tx)[:12000], 'mediabox': list(p.mediabox), 'rect': list(p.rect), 'rotation': p.rotation, 'url': I[t]['url']}
        z = (3672 if t == 'uxbridge' else 7776 if len(sys.argv) > 2 else 3600) / max(p.rect.width, p.rect.height); p.get_pixmap(matrix=pymupdf.Matrix(z, z)).pil_save(os.path.join(OUT, f'{"fine" if len(sys.argv) > 2 else "look"}_{t}_p{n}.jpg'), quality=88); print(t, n, flush=True)
F = os.path.join(OUT, 'LOOK.json')
if len(sys.argv) > 2: R = {**json.load(open(F)), **R}
json.dump(R, open(os.path.join(OUT, 'LOOK.json'), 'w'), indent=0)
