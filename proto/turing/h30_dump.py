"""results/<NAME>/segments.geojson -> results/<NAME>/h30.json {segment: hours over 30 cm} (docs/proto/duration/PREREG.md, stage 2).
Segments not in the geojson (peak depth < 5 cm and no flag) have 0 h."""
import json, os, sys
d = sys.argv[1]; G = json.load(open(os.path.join(d, 'segments.geojson')))
H = {str(f['properties']['segment']): f['properties'].get('hours_over_30cm') or 0 for f in G['features']}
json.dump(H, open(os.path.join(d, 'h30.json'), 'w')); print('h30.json', len(H), 'segments,', sum(v >= 1 for v in H.values()), 'with >= 1 h')
