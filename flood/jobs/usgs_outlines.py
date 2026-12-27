"""Outline of the land above every river gauge at full detail, cut at the gauge itself (USGS NLDI, splitCatchment, not simplified). The outlines in usgs_basins.json have a point every 450 m, and two of them hold the wrong land. -> flood/data/gauge_outlines.json. Runs on GitHub."""
import json, time, urllib.request

B = json.load(open('flood/data/usgs_basins.json')); out = {}
cut = lambda c: [cut(x) for x in c] if isinstance(c[0], list) else [round(c[0], 5), round(c[1], 5)]
for g in B:
    if len(g) != 8: continue
    for host, split in ((h, s) for s in ('true', 'false') for h in ('https://api.water.usgs.gov/nldi/linked-data', 'https://labs.waterdata.usgs.gov/api/nldi/linked-data')):
        try:
            J = json.loads(urllib.request.urlopen(f'{host}/nwissite/USGS-{g}/basin?simplified=false&splitCatchment={split}', timeout=90).read()); q = J['features'][0]['geometry']; out[g] = dict(type=q['type'], cut_at_gauge=split == 'true', coordinates=cut(q['coordinates'])); print(g, B[g]['name'], q['type'], len(json.dumps(out[g])), flush=True); break
        except Exception as e: print(g, host, repr(e)[:150], flush=True); time.sleep(3)
json.dump(out, open('flood/data/gauge_outlines.json', 'w'), separators=(',', ':')); print(len(out), 'of', len(B))
