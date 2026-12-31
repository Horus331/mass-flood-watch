"""The official rows of the open key, for two blind readers (truth/RULE_OPEN.md). python -m flood.truth.open_rows <folder>: packet.json (text only) and raw.json (with points)"""
import csv, json, re, sys
from pathlib import Path
from flood.truth import build as B


def rows():
    """[(storm, key, city app?, row)] of the reports behind open.json"""
    read = {r['id']: r['answer'] for r in csv.DictReader(open(B.HERE / 'readings.csv'))}; out = []
    for p in [p for d in ('base_v1', 'a2_v1') for p in sorted((B.ROOT / 'docs/proto/events_open' / d).iterdir()) if (p / 'segpd.json').exists()]:
        d = json.loads((p / 'segpd.json').read_text()); s = d['storm']; L = B.labels([q.name for q in sorted(B.DATA.glob(f'labels_{s}_*.csv'))])
        for k, v in d['matches'].items():
            if not v or k not in L: continue
            m = re.search(r'issues/(\d+)', L[k].get('source_url') or '')
            if not m or read.get(m.group(1)) == 'yes': out.append((s, k, bool(m), L[k]))
    return out


def main(folder):
    raw, packet = {}, {}
    for s, k, app, r in rows():
        L = raw.setdefault(s, []); n = len(L) + 1; L.append(dict(n=n, app=app, key=k, id=r['id'], lon=r['lon'], lat=r['lat'], coord_quality=r['coord_quality']))
        if not app: packet.setdefault(s, []).append(dict(n=n, **{q: r.get(q) or '' for q in ('town', 'road', 'name', 'type', 'quote', 'source')}, time=r.get('time_local') or ''))
    F = Path(folder); (F / 'packet.json').write_text(json.dumps(packet, indent=1)); (F / 'raw.json').write_text(json.dumps(raw)); print(sum(map(len, raw.values())), 'reports,', sum(map(len, packet.values())), 'for the readers, in', len(packet), 'storms')


if __name__ == '__main__': main(sys.argv[1])
