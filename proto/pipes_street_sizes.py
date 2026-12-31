#!/usr/bin/env python3
"""Third round (26 Dec 2026): pipe sizes read off the street construction plans that towns published.
Reads the chosen sheets in docs/proto/drains/pdf_maps, keeps only drain runs (length, size, material, slope) and the
street names on the sheet. What a plan shows is a DESIGN: built or not is not known, so nothing here goes into the
pipe layers; it is a list of real sizes on named streets, to check or fill a size by hand. Writes PIPE_STREET_SIZES.json."""
import collections, glob, gzip, json, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = os.path.join(R, 'docs/proto/drains')
pick = json.load(open(os.path.join(R, 'proto/pipes_bulk_pick.json'))); hist = os.path.join(R, 'proto/pipes_street_plans.json')
plans = {p['name']: p for p in (json.load(open(hist)) if os.path.exists(hist) else [])}; plans.update({p['name']: p for p in pick})
M = r'(RCP|HDPE|PVC|CMP|CPP|ACCMP|VCP|CLAY|DI|CI|DRAIN)'; BAD = re.compile(r'WATER|SEWER|GAS|GATE|VALVE|HYD|TEE|FIRE|SERVICE|DICL|DIP\b|\bCAP\b|REMOVE|ABANDON|R&D', re.I)
A = re.compile(r'(\d+) ?(?:LF|FT|\')[ .-]*(\d+(?:\.\d)?) ?["”] ?' + M + r'(?: *@ *([\d.]+) ?%)?', re.I); B = re.compile(r'\b(\d+) ?["”] ?(RCP|HDPE|CMP|CPP|ACCMP|VCP)(?!\w)', re.I)
ST = re.compile(r"^[A-Z][A-Z .']{2,28} (?:STREET|ROAD|AVENUE|LANE|DRIVE|SQUARE)$")
out = []
for n, p in sorted(plans.items()):
    runs, sizes, streets, sheets = [], collections.Counter(), collections.Counter(), 0
    for f in sorted(glob.glob(os.path.join(D, 'pdf_maps', n + '_p*.json.gz'))):
        d = json.load(gzip.open(f)); hit = 0
        for t in {tuple(x[3:5]) + (x[1],) for x in d['text']}:
            s = re.sub(r'\s+', ' ', t[-1]).strip()
            if BAD.search(s): continue
            m = A.search(s)
            if m and 6 <= float(m[2]) <= 96: runs.append([int(m[1]), float(m[2]), m[3].upper(), float(m[4]) if m[4] else None]); sizes[float(m[2])] += int(m[1]); hit = 1; continue
            m = B.search(s)
            if m and 6 <= float(m[1]) <= 96: sizes.setdefault(float(m[1]), 0); hit = 1
        for x in d['text']:
            s = re.sub(r'\s+', ' ', x[1]).strip().upper()
            if hit and ST.match(s): streets[s.title()] += 1
        sheets += hit
    if sheets: out.append({'plan': n, 'town': p['town'].title(), 'url': p['url'], 'sheets_with_sizes': sheets, 'streets': [s for s, _ in streets.most_common(12)], 'runs_ft_in_material_slopepct': runs, 'feet_by_size_in': {str(k): v for k, v in sorted(sizes.items())}})
json.dump({'note': 'Sizes on published street plans (designs, not surveys). Not in the pipe layers.', 'plans': out}, open(os.path.join(D, 'PIPE_STREET_SIZES.json'), 'w'), indent=0)
for o in out: print(o['town'], o['plan'], len(o['runs_ft_in_material_slopepct']), 'runs', o['feet_by_size_in'], o['streets'])
