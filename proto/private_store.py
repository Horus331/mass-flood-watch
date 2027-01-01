"""SeeClickFix reports kept in a private place instead of this public repository (Mo, 1 Jan 2027).

The reports people send to their city through SeeClickFix (rows, addresses, texts, ids, links) live in the private Hugging Face dataset
PRIV below.  This repository keeps only the rows that come from other sources (NWS, NOAA, MassDOT, towns, news).  Nothing was deleted:
the private place holds every affected file whole, under the same path, with its checksum (files/<path>, manifest.json).

    python proto/private_store.py on          # before scoring or rebuilding tables: puts the whole files back in this working copy.
                                              # git is told not to see them, so they can't be committed by mistake
    python proto/private_store.py seal [paths] [--all]   # before `git add`: stores what a job changed or made in the private place and
                                              # leaves the public rows here. paths: also turn these folders public; --all: everything
    python proto/private_store.py off         # back to the public files
    python proto/private_store.py seed --commit <sha>   # on a machine without the token (Turing): fills ~/mfw_private from git history
    python proto/private_store.py scan        # fails if a tracked file holds a SeeClickFix report (the guard on main)
    python proto/private_store.py selftest

`on` looks in this order: the private dataset (HF_TOKEN), $MFW_PRIVATE, ~/mfw_private, the project folder.  Messages give counts and
paths only, never report text.  Rules and the list of files: docs/proto/PRIVATE_DATA.md, docs/proto/private_data.json.
"""
import os, sys, re, io, csv, json, gzip, glob, time, fnmatch, hashlib, argparse, subprocess

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PRIV = os.environ.get('MFW_PRIVATE_REPO', 'mohabeldokla/mass-flood-watch-private')
PUBLIC_LIST = 'docs/proto/private_data.json'
CACHE = os.path.join(ROOT, 'data', 'private', 'store')        # data/private/ is in .gitignore
WHOLE = re.compile(r'^(docs/proto/obs/round3/scf_[^/]*\.(json|csv)|docs/proto/transfer/raw/scf_[^/]*\.json|proto/data/scf_[^/]*\.csv|'
                   r'docs/proto/live/scf/.*)$')                # files that hold nothing else
MASK = re.compile(r'^docs/proto/(arcgis/|obs/round3/score_round3\.json)')     # road tables and old scores: only the report numbers are hidden
EXT = ('.csv', '.json', '.jsonl', '.geojson', '.csv.gz')
LINK = re.compile(r'seeclickfix\.com/(?:api/v2/)?issues/\d|\bscf:\d{4,}|\bSCF-\w+?-\d{5,}', re.I)
NUM = re.compile(r'(\bSCF-\w+?-)(\d{5,})', re.I)
SRC_KEYS = ('source', 'src', 'sources', 'source_family', 'how', 'reason', 'what')


def log(*a): print(*a, flush=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\s+', ' ', str(s or '')).strip().lower()
def read(p):
    with open(p, 'rb') as f: return f.read()


def git(*a, inp=None, check=True):
    r = subprocess.run(['git', '-C', ROOT, *a], capture_output=True, input=inp)
    if check and r.returncode: raise RuntimeError('git ' + ' '.join(a[:3]) + ': ' + r.stderr.decode()[:300])
    return r.stdout


# ------------------------------------------------------------------------------------------------ what counts as a SeeClickFix record
def is_source(r):
    """A record with a place whose source field says SeeClickFix."""
    return (any('seeclickfix' in str(r.get(k) or '').lower() or str(r.get(k) or '').lower() == 'scf' for k in SRC_KEYS)
            and any(k in r for k in ('lon', 'lat', 'lng', 'url', 'quote', 'address')))


def strong(r):
    return is_source(r) or any(isinstance(v, str) and LINK.search(v) for v in r.values())


def coord(r):
    lo, la = r.get('lon', r.get('lng')), r.get('lat')
    try: return (round(float(lo), 5), round(float(la), 5))
    except (TypeError, ValueError): return None


class Prints:
    """Names and places of SeeClickFix records, to recognise copies of them that no longer name their source (e.g. points.json)."""
    def __init__(self): self.place, self.name, self.other = set(), set(), set()

    def add(self, r):
        c = coord(r); n = [norm(r.get(k)) for k in ('name', 'road', 'address', 'quote', 'text') if r.get(k)]
        n += [norm(p) for s in list(n) for p in s.split(' | ')]
        n = {x for x in n if len(x) >= 12}
        if strong(r): self.name |= n; self.place |= {(c, x[:24]) for x in n if c} | ({(c, '')} if c else set())
        else: self.other |= n | ({c} if c else set())

    def hit(self, r):
        if strong(r): return True
        t = [norm(v) for v in r.values() if isinstance(v, str) and len(v) >= 12]; c = coord(r)
        if c and (c, '') in self.place and c not in self.other and t: return True
        for s in t:
            for x in {s, s.rsplit(': ', 1)[0], *s.split(' | ')}:
                if len(x) >= 20 and x in self.name and x not in self.other: return True
        return False


def rows_of(path, b):
    if path.endswith('.gz'): b = gzip.decompress(b)
    return csv.DictReader(io.StringIO(b.decode('utf-8', 'replace')))


PRINT_FILES = ('proto/data/labels_*.csv', 'proto/data/audit*.csv', 'proto/data/scf_*.csv', 'docs/proto/events/reports.csv.gz', 'docs/proto/obs/round3/scf_flood_d3.csv')


def prints(root=ROOT, S=None):
    """From this working copy and, when a store is given, from the whole files in the private place."""
    P = Prints(); G = [(p, read(p)) for g in PRINT_FILES for p in sorted(glob.glob(os.path.join(root, g)))]
    G = [(os.path.relpath(p, root).replace(os.sep, '/'), b) for p, b in G]
    if S:
        W = [p for p in S.m['files'] if any(fnmatch.fnmatch(p, g) for g in PRINT_FILES)]
        if W: get = S.files(list(PRINT_FILES)); G += [(p, get(p)) for p in W]
    for p, b in G:
        for r in rows_of(p, b): P.add(dict(r, source='SeeClickFix') if WHOLE.match(p) else r)
    return P


# ------------------------------------------------------------------------------------------------ public version of a file
def strip_csv(b, P, mask):
    t = b.decode('utf-8', 'surrogateescape'); L = list(csv.reader(io.StringIO(t, newline=''))); nl = '\r\n' if '\r\n' in t[:5000] else '\n'
    if not L: return b, 0
    H = L[0]; keep, n = [H], 0
    for x in L[1:]:
        if x and P.hit(dict(zip(H, x))): n += 1
        else: keep.append(x)
    if not n: return b, 0
    o = io.StringIO(newline=''); csv.writer(o, lineterminator=nl).writerows(keep); return o.getvalue().encode('utf-8', 'surrogateescape'), n


def strip_obj(x, P):
    n = 0
    if isinstance(x, list):
        out = []
        for v in x:
            if isinstance(v, dict) and P.hit(v): n += 1; continue
            if isinstance(v, list) and v and not isinstance(v[0], (dict, list)) and any(isinstance(s, str) and ('seeclickfix' in s.lower() or LINK.search(s)) for s in v): n += 1; continue
            w, k = strip_obj(v, P); out.append(w); n += k
        return out, n
    if isinstance(x, dict):
        out = {}
        for k0, v in x.items(): out[k0], k = strip_obj(v, P); n += k
        return out, n
    return x, 0


def dump_like(t, old, new):
    """Write `new` the way the original text `t` was written (indent, separators)."""
    for kw in (dict(indent=1), dict(indent=2), dict(), dict(separators=(',', ':')), dict(indent=1, ensure_ascii=False), dict(indent=2, ensure_ascii=False),
               dict(ensure_ascii=False), dict(separators=(',', ':'), ensure_ascii=False)):
        for end in ('', '\n'):
            if json.dumps(old, **kw) + end == t: return json.dumps(new, **kw) + end
    return json.dumps(new, indent=1)


def strip(path, b, P):
    """-> (public bytes, or None when nothing may stay; number of records taken out)."""
    if WHOLE.match(path): return None, 1
    if MASK.match(path):
        t = b.decode('utf-8'); seen = {}
        def f(m): return m.group(1) + 'r%03d' % seen.setdefault(m.group(2), len(seen) + 1)
        t2 = NUM.sub(f, t); return t2.encode('utf-8'), len(seen)
    if path.endswith('.csv.gz'):
        r, n = strip_csv(gzip.decompress(b), P, None); return (gzip.compress(r, mtime=0), n) if n else (b, 0)
    if path.endswith('.csv'): return strip_csv(b, P, None)
    if path.endswith('.jsonl'):
        L = b.decode('utf-8').splitlines(True); K = []
        for x in L:
            try: d = json.loads(x)
            except ValueError: d = {}
            if not (isinstance(d, dict) and P.hit(d)): K.append(x)
        return (''.join(K).encode('utf-8'), len(L) - len(K)) if len(K) < len(L) else (b, 0)
    t = b.decode('utf-8')
    try: old = json.loads(t)
    except ValueError: return b, 0
    if isinstance(old, dict) and old.get('recent_48h') is not None and path.endswith('live/validation.json'): pass
    new, n = strip_obj(old, P)
    return (dump_like(t, old, new).encode('utf-8'), n) if n else (b, 0)


# ------------------------------------------------------------------------------------------------ the private place
def token():
    t = os.environ.get('HF_TOKEN')
    if not t:
        p = os.environ.get('HF_TOKEN_PATH') or os.path.expanduser('~/.cache/huggingface/token')
        if os.path.exists(p): t = open(p).read().strip()
    return t or None


def api():
    from huggingface_hub import HfApi
    return HfApi(token=token())


class Remote:
    def __init__(self, root=None):
        self.a = api(); info = self.a.repo_info(PRIV, repo_type='dataset')
        if not info.private: raise RuntimeError(PRIV + ' is not private: refusing to use it')
        self.rev = info.sha; self.m = json.loads(self.get('manifest.json') or b'{"files": {}}')

    def get(self, p):
        from huggingface_hub import hf_hub_download
        from huggingface_hub.utils import EntryNotFoundError
        try: return read(hf_hub_download(PRIV, p, repo_type='dataset', revision=self.rev, token=token()))
        except EntryNotFoundError: return None

    def snapshot(self, patterns):
        from huggingface_hub import snapshot_download
        return snapshot_download(PRIV, repo_type='dataset', revision=self.rev, allow_patterns=patterns, token=token())

    def files(self, only=('**',)):
        d = self.snapshot(['files/' + g for g in only]); return lambda p: read(os.path.join(d, 'files', p))

    def commit(self, blobs, entries, msg):
        """blobs {path in the dataset: bytes}; entries {repo path: manifest row}. Retries when another job wrote first."""
        from huggingface_hub import CommitOperationAdd
        from huggingface_hub.utils import HfHubHTTPError
        for k in range(6):
            M = dict(self.m, files={**self.m.get('files', {}), **entries})
            ops = [CommitOperationAdd(path_in_repo=p, path_or_fileobj=b) for p, b in blobs.items()]
            if entries: ops.append(CommitOperationAdd(path_in_repo='manifest.json', path_or_fileobj=json.dumps(M, indent=0, sort_keys=True).encode()))
            try: r = self.a.create_commit(PRIV, repo_type='dataset', operations=ops, commit_message=msg, parent_commit=self.rev); self.rev = r.oid; self.m = M; return r.oid
            except HfHubHTTPError as e:
                if getattr(e.response, 'status_code', 0) not in (409, 412, 429, 500, 502, 503): raise
                time.sleep(4 + 6 * k); self.__init__()
        raise RuntimeError('private place: commit refused 6 times')


class Local:
    def __init__(self, d): self.d, m = d, os.path.join(d, 'manifest.json'); self.m = json.loads(read(m)) if os.path.exists(m) else dict(files={})

    def get(self, p): q = os.path.join(self.d, p); return read(q) if os.path.exists(q) else None
    def files(self, only=None): return lambda p: read(os.path.join(self.d, 'files', p))

    def commit(self, blobs, entries, msg):
        for p, b in blobs.items():
            q = os.path.join(self.d, p); os.makedirs(os.path.dirname(q), exist_ok=True)
            with open(q, 'wb') as f: f.write(b)
        self.m['files'].update(entries)
        with open(os.path.join(self.d, 'manifest.json'), 'w') as f: json.dump(self.m, f)


def local_dirs():
    return [d for d in (os.environ.get('MFW_PRIVATE'), os.path.expanduser('~/mfw_private'), '/mnt/project-files/mass-flood-watch/private-store')
            if d and os.path.exists(os.path.join(d, 'manifest.json'))]


def store():
    if token():
        try: return Remote()
        except Exception as e: log('private dataset not reachable:', type(e).__name__, str(e)[:160])
    for d in local_dirs(): log('using the copy in', d); return Local(d)
    raise SystemExit('No private copy can be reached here (no token, no local copy): see docs/proto/PRIVATE_DATA.md')


# ------------------------------------------------------------------------------------------------ on / off / seal
def tracked(paths):
    return set(git('ls-files', '-z', '--', *paths).decode().split('\0')) if paths else set()


def hide(paths, on=True):
    if not paths: return
    T = tracked(paths) if len(paths) < 3000 else set(git('ls-files', '-z').decode().split('\0')) & set(paths)
    if T: git('update-index', '--skip-worktree' if on else '--no-skip-worktree', '-z', '--stdin', inp='\0'.join(sorted(T)).encode() + b'\0')
    ex = os.path.join(ROOT, git('rev-parse', '--git-path', 'info/exclude').decode().strip()); os.makedirs(os.path.dirname(ex), exist_ok=True)
    have = open(ex).read().splitlines() if os.path.exists(ex) else []; rest = ['/' + p for p in sorted(set(paths) - T)]
    new = [x for x in have if x not in set(rest)] + (rest if on else [])
    if new != have: open(ex, 'w').write('\n'.join(new) + '\n')


def cmd_on(a=None):
    S = store(); F = S.m['files']; get = None; n = same = odd = 0; done = []
    for p, e in sorted(F.items()):
        q = os.path.join(ROOT, p); cur = sha(read(q)) if os.path.exists(q) else None
        if cur != e['full']:
            if cur not in (None, e.get('public')): odd += 1; log('::warning::differs from both versions, left as it is:', p); continue
            get = get or S.files(); b = get(p)
            if sha(b) != e['full']: raise RuntimeError('checksum differs in the private place: ' + p)
            os.makedirs(os.path.dirname(q), exist_ok=True); tmp = q + '.tmp_private'
            with open(tmp, 'wb') as f: f.write(b)
            os.replace(tmp, q); n += 1
        else: same += 1
        done.append(p)
    hide(done); log(f'whole files in place: {n} written, {same} already there, {odd} left alone'); return 0


def cmd_off(a=None):
    hidden = [x[2:] for x in git('ls-files', '-v').decode().splitlines() if x.startswith('S ')]
    L = json.load(open(os.path.join(ROOT, PUBLIC_LIST)))['files'] if os.path.exists(os.path.join(ROOT, PUBLIC_LIST)) else {}
    H = [p for p in hidden if p in L]; hide(H, False)
    for i in range(0, len(H), 400): git('checkout', '-q', '--', *H[i:i + 400])
    gone = [p for p in L if p not in H and os.path.exists(os.path.join(ROOT, p)) and not tracked([p]) - {''}]
    for p in gone: os.remove(os.path.join(ROOT, p))
    hide(gone, False); log(f'public files back: {len(H)}, whole files taken out of this copy: {len(gone)}'); return 0


def changed():
    """Changed or new files git can see, plus files hidden by `on`."""
    Z = git('status', '--porcelain', '-z', '--untracked-files=all').decode('utf-8', 'surrogateescape').split('\0')
    return [z[3:] for z in Z if len(z) > 3 and 'D' not in z[:2]]


def public_list(entries, **kw):
    L = os.path.join(ROOT, PUBLIC_LIST); J = json.load(open(L)) if os.path.exists(L) else dict(files={})
    J.update(kw); J['files'] = dict(sorted({**J['files'], **entries}.items()))
    with open(L, 'w') as f: json.dump(J, f, indent=0); f.write('\n')


def write_public(pub):
    for p, t in pub.items():
        q = os.path.join(ROOT, p)
        if t is None: os.remove(q)
        elif t != read(q):
            with open(q, 'wb') as f: f.write(t)


def cmd_seal(a=None):
    """Store what changed, leave the public version in the tree and show it to git again. Files only put here by `on` stay hidden."""
    scope = [os.path.relpath(os.path.abspath(p), ROOT).replace(os.sep, '/') for p in getattr(a, 'paths', None) or []]; al = getattr(a, 'all', False)
    inside = lambda p: al or any(p == s or p.startswith(s + '/') for s in scope)
    try: S = store()
    except SystemExit: S = None
    F = S.m['files'] if S else {}; P = prints(S=S); blobs, ent, pub = {}, {}, {}
    extra = [os.path.relpath(os.path.join(r, f), ROOT).replace(os.sep, '/') for s in scope for r, _, fs in os.walk(os.path.join(ROOT, s)) for f in fs]
    for p in dict.fromkeys([*changed(), *F, *extra]):
        if not p.endswith(EXT) or not os.path.isfile(os.path.join(ROOT, p)) or p.startswith('data/private/') or p == PUBLIC_LIST: continue
        b = read(os.path.join(ROOT, p)); h = sha(b); e = F.get(p)
        if e and (h == e.get('public') or (h == e['full'] and not inside(p))): continue
        t, n = strip(p, b, P)
        if not n and not e: continue
        pub[p] = t; ph = sha(t) if t is not None else None
        if not e or h != e['full'] or ph != e.get('public'):
            ent[p] = dict(full=h, public=ph, bytes=len(b), records=n)
            if not e or h != e['full']: blobs['files/' + p] = b
    if ent and S: S.commit(blobs, ent, f'{len(blobs)} files, {os.environ.get("GITHUB_WORKFLOW", "by hand")[:60]}')
    write_public(pub); hide(list(pub), False)
    if ent and not S: raise SystemExit(f'{len(ent)} files held new SeeClickFix records and no private place is in reach: taken out of the tree, NOT stored')
    if ent: public_list(ent); git('add', '--', PUBLIC_LIST)
    log(f'sealed: {len(pub)} files public, {len(blobs)} stored, {len(ent)} list rows changed'); return 0


def cmd_import(a):
    """First move (1 Jan 2027): every tracked file with SeeClickFix records -> the private dataset, then read back and compared."""
    if a.local: os.makedirs(a.local, exist_ok=True); S = Local(a.local)
    else: S = Remote()
    P = prints(); blobs, ent, live = {}, {}, {}
    for p in git('ls-files').decode().splitlines():
        if not p.endswith(EXT): continue
        b = read(os.path.join(ROOT, p)); t, n = strip(p, b, P)
        if not n: continue
        ent[p] = dict(full=sha(b), public=sha(t) if t is not None else None, bytes=len(b), records=n)
        if S.m['files'].get(p, {}).get('full') != sha(b): blobs['files/' + p] = b
        m = re.match(r'docs/proto/live/archive/(\d{4}-\d\d)\.jsonl$', p)
        if m: live[f'scf_live/{m.group(1)}.jsonl'] = b''.join(x for x in b.splitlines(True) if b'"src":"seeclickfix"' in x)
    for p, b in live.items():
        old = S.get(p) or b''; new = old + b''.join(x for x in b.splitlines(True) if x not in old)
        if new != old: blobs[p] = new
    log('files with records:', len(ent), ' to upload:', len(blobs)); K = list(blobs)
    for i in range(0, len(K), 200):
        last = i + 200 >= len(K); S.commit({k: blobs[k] for k in K[i:i + 200]}, ent if last else {}, f'first move, {i + 1} to {min(i + 200, len(K))} of {len(K)}')
    if not K: S.commit({}, ent, 'list only')
    S = Local(a.local) if a.local else Remote(); get = S.files(); bad = [p for p, e in ent.items() if sha(get(p)) != e['full'] or S.m['files'].get(p) != e]
    rows = lambda p, b: len(list(rows_of(p, b))) if p.endswith(('.csv', '.csv.gz')) else b.count(b'\n')
    cnt = [p for p in ent if rows(p, get(p)) != rows(p, read(os.path.join(ROOT, p)))]
    log(f'read back: {len(ent)} files, {len(bad)} checksums differ, {len(cnt)} row counts differ, {sum(e["records"] for e in ent.values() if e["public"])} records in mixed files, {sum(1 for e in ent.values() if not e["public"])} whole files')
    if not a.local:
        import requests
        for u in (f'https://huggingface.co/api/datasets/{PRIV}', f'https://huggingface.co/datasets/{PRIV}/resolve/main/manifest.json'): log('without a token:', requests.get(u, timeout=60).status_code)
        log('private flag:', S.a.repo_info(PRIV, repo_type='dataset').private)
    if bad or cnt: return 1
    with open(a.out, 'w') as f: json.dump(dict(last_public_commit=git('rev-parse', 'HEAD').decode().strip(), files=dict(sorted(ent.items()))), f, indent=0)
    return 0


def cmd_apply(a):
    """Take the records out of the tracked files, only where the private place holds the very same bytes (list from `import`)."""
    J = json.load(open(a.list)); P = prints(); pub, ent = {}, {}
    for p in git('ls-files').decode().splitlines():
        if not p.endswith(EXT): continue
        b = read(os.path.join(ROOT, p)); t, n = strip(p, b, P)
        if not n: continue
        e = J['files'].get(p)
        if not e or e['full'] != sha(b) or e['public'] != (sha(t) if t is not None else None): raise SystemExit('not in the private place as it is now: ' + p)
        pub[p] = t; ent[p] = e
    write_public(pub); public_list(ent, last_public_commit=J['last_public_commit'], private_place=PRIV)
    log(f'{len(pub)} files: {sum(t is None for t in pub.values())} moved whole, {sum(t is not None for t in pub.values())} keep their other rows'); return 0


# ------------------------------------------------------------------------------------------------ live rows (proto/live_feeds.py, hourly)
def live_path(month): return os.path.join(CACHE, 'scf_live', month + '.jsonl')


def live_pull(months):
    """The private live rows of these months -> local files (rewritten). Raises when the private place can't be reached."""
    if not token(): raise RuntimeError('no token for the private place')
    S = Remote()
    for m in months:
        b = S.get(f'scf_live/{m}.jsonl') or b''; os.makedirs(os.path.dirname(live_path(m)), exist_ok=True)
        with open(live_path(m), 'wb') as f: f.write(b)
    return S


def live_push(S, month, n):
    S.commit({f'scf_live/{month}.jsonl': read(live_path(month))}, {}, f'live rows {month}: {n} new')
    if (S.get(f'scf_live/{month}.jsonl') or b'') != read(live_path(month)): raise RuntimeError('private live rows: read-back differs')


# ------------------------------------------------------------------------------------------------ Turing, guard, test
def cmd_seed(a):
    """~/mfw_private from git history, checked against docs/proto/private_data.json (for a clone with no token)."""
    d = a.dir or os.path.expanduser('~/mfw_private'); J = json.load(open(os.path.join(ROOT, PUBLIC_LIST))); ok = miss = 0; M = {}
    c = a.commit or J['last_public_commit']
    for p, e in J['files'].items():
        q = os.path.join(d, 'files', p)
        if not (os.path.exists(q) and sha(read(q)) == e['full']):
            b = git('show', f'{c}:{p}', check=False)
            if sha(b) != e['full']: miss += 1; continue
            os.makedirs(os.path.dirname(q), exist_ok=True)
            with open(q, 'wb') as f: f.write(b)
        M[p] = e; ok += 1
    os.chmod(d, 0o700)
    with open(os.path.join(d, 'manifest.json'), 'w') as f: json.dump(dict(files=M), f)
    log(f'private copy in {d}: {ok} files, {miss} newer than that commit (only in the private dataset)'); return 0


def cmd_scan(a):
    """Tracked text files that hold a SeeClickFix report link or number."""
    bad = []
    for p in git('grep', '-l', '-i', '-I', '-E', r'seeclickfix\.com/(api/v2/)?issues/[0-9]|"scf:[0-9]{4,}|SCF-[a-z0-9]+-[0-9]{5,}', check=False).decode().splitlines():
        if p.endswith(EXT): bad.append(p)
    bad += [p for p in git('ls-files').decode().splitlines() if WHOLE.match(p) and p not in bad]
    for p in bad[:40]: log('::error::SeeClickFix report in a public file:', p)
    log(len(bad), 'files hold SeeClickFix reports'); return 1 if bad else 0


def cmd_selftest(a=None):
    P = Prints(); scf = dict(id='EV1-002', name='12 Example Road Sampletown', lon='-71.51234', lat='42.31234', source_url='https://seeclickfix.com/issues/123456', source='SeeClickFix 311')
    nws = dict(id='EV1-001', name='Route 9 at Example Brook', lon='-71.6', lat='42.3', source_url='', source='NWS LSR'); P.add(scf); P.add(nws)
    H = list(scf); o = io.StringIO(); w = csv.DictWriter(o, H, lineterminator='\n'); w.writeheader(); w.writerow(nws); w.writerow(scf)
    t, n = strip('proto/data/labels_ev1_events.csv', o.getvalue().encode(), P); assert n == 1 and b'Example Road' not in t and b'Route 9' in t
    pts = dict(points=[dict(src='labels:flooded', lon=-71.51234, lat=42.31234, text='12 Example Road Sampletown: flooded'), dict(src='labels:flooded', lon=-71.6, lat=42.3, text='Route 9 at Example Brook: flooded')],
               by_source={'SeeClickFix 311': 1})
    t, n = strip('docs/x/points.json', json.dumps(pts, indent=1).encode(), P); d = json.loads(t); assert n == 1 and len(d['points']) == 1 and d['by_source'] == {'SeeClickFix 311': 1}
    t, n = strip('docs/proto/live/archive/2026-12.jsonl', b'{"id":"scf:12345","src":"seeclickfix"}\n{"id":"massdot:1","src":"massdot"}\n', P); assert n == 1 and t.count(b'\n') == 1
    t, n = strip('docs/proto/arcgis/x.csv', b'a,SCF-aug2023-15047120\n', P); assert n == 1 and b'15047120' not in t
    assert strip('docs/proto/obs/round3/scf_flood_d3.csv', b'x', P)[0] is None
    log('selftest ok'); return 0


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    for c in ('on', 'off', 'scan', 'selftest'): sp.add_parser(c)
    s = sp.add_parser('seal'); s.add_argument('paths', nargs='*'); s.add_argument('--all', action='store_true')
    s = sp.add_parser('import'); s.add_argument('--out', default='private_data.json'); s.add_argument('--local', help='a private folder instead of the dataset')
    s = sp.add_parser('apply'); s.add_argument('--list', required=True)
    s = sp.add_parser('seed'); s.add_argument('--commit'); s.add_argument('--dir')
    a = ap.parse_args(); sys.exit({'on': cmd_on, 'off': cmd_off, 'seal': cmd_seal, 'scan': cmd_scan, 'seed': cmd_seed, 'import': cmd_import, 'apply': cmd_apply, 'selftest': cmd_selftest}[a.cmd](a))
