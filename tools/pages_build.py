"""Build the GitHub Pages upload (_site/) from docs/: the site pages and the files they load, without the raw run folders.

    python tools/pages_build.py [--out _site] [--check]

Why (work board card site-size, Mo yes to option B, 10 Dec 2026): docs/ is 2.6 GB, the Pages limit is 1 GB, and deploys time out.
Everything outside docs/proto/ is copied as it is (the map, How it works, Research, About, model tree, the site data, the old pages).
From docs/proto/ only the notes (.md, .html) and the files that a copied page names by path are kept; the run folders' frames, arrays
and tables stay in the repository (and on Hugging Face), not on the site.  The script stops if the result is over the limit.
"""
import os, re, sys, shutil, argparse

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DOCS = os.path.join(ROOT, 'docs')
LIMIT = 950_000_000          # bytes; GitHub Pages limit is 1 GB
RAW = 'https://raw.githubusercontent.com/Horus331/mass-flood-watch/main/docs/'
FRAME_JS = '`frames/f${pad(i)}.png`'   # how the run map pages (proto/**/map.html) build their frame names
TEXT = ('.html', '.js', '.css', '.json', '.md', '.webmanifest')
REF = re.compile(r'(?<![A-Za-z0-9_])proto/[A-Za-z0-9_./-]+')
REL = re.compile(r'''["'`(]((?!https?:|//|#|mailto:|data:|/)[A-Za-z0-9_./-]+\.(?:png|jpe?g|webp|svg|gif|json|geojson|js|css|csv|txt|md|html|gz|npz|bin|pmtiles|pbf|mp4|webm))["'`)?#]''')


def referenced(paths):
    """docs/proto/... files named in the given text files (relative to docs/)."""
    out = set()
    for p in paths:
        if not p.endswith(TEXT) or os.path.getsize(p) > 20_000_000: continue
        try: t = open(p, encoding='utf-8', errors='ignore').read()
        except OSError: continue
        for m in REL.findall(t):          # relative names (src="frames/f01.png", fetch('pack.json')) from the file's own folder
            f = os.path.normpath(os.path.join(os.path.dirname(p), m.split('?')[0].split('#')[0]))
            if f.startswith(DOCS + os.sep) and os.path.isfile(f): out.add(os.path.relpath(f, DOCS))
        for m in REF.findall(t):
            m = m.rstrip('.,)')
            f = os.path.join(DOCS, m)
            if os.path.isfile(f): out.add(os.path.relpath(f, DOCS))
            elif os.path.isfile(f + '.gz'): out.add(os.path.relpath(f + '.gz', DOCS))
    return out


def plan():
    keep = set(); proto_notes = set()
    for root, ds, fs in os.walk(DOCS):
        ds[:] = [d for d in ds if d != '.git']
        for f in fs:
            rel = os.path.relpath(os.path.join(root, f), DOCS)
            if rel.startswith('proto' + os.sep):
                if f.endswith(('.md', '.html')): proto_notes.add(rel)
            else: keep.add(rel)
    keep |= proto_notes
    seen = set(); todo = set(keep)
    while todo:                                  # files named by kept pages, and by the proto files they pull in (text only)
        new = referenced([os.path.join(DOCS, r) for r in todo]) - keep
        seen |= todo; keep |= new; todo = new - seen
    return sorted(keep)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default=os.path.join(ROOT, '_site')); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    files = plan(); size = sum(os.path.getsize(os.path.join(DOCS, r)) for r in files)
    proto = [r for r in files if r.startswith('proto' + os.sep)]
    print(f'{len(files)} files, {size / 1e6:.0f} MB ({len(proto)} from docs/proto, {sum(os.path.getsize(os.path.join(DOCS, r)) for r in proto) / 1e6:.0f} MB)')
    if size > LIMIT: sys.exit(f'too big for Pages: {size / 1e6:.0f} MB > {LIMIT / 1e6:.0f} MB')
    if a.check: return
    shutil.rmtree(a.out, ignore_errors=True)
    nraw = 0
    for r in files:
        d = os.path.join(a.out, r); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(os.path.join(DOCS, r), d)
        if r.endswith('.html') and r.startswith('proto' + os.sep):
            t = open(d, encoding='utf-8').read()
            if FRAME_JS in t:   # frames stay in the repository (319 MB would pass the limit); the page loads them from raw.githubusercontent.com
                t = t.replace(FRAME_JS, '`' + RAW + os.path.dirname(r).replace(os.sep, '/') + '/frames/f${pad(i)}.png`')
                open(d, 'w', encoding='utf-8').write(t); nraw += 1
    print('pages pointed at repository frames:', nraw)
    print('built', a.out)


if __name__ == '__main__':
    main()
