"""Raw model arrays kept on Hugging Face instead of the GitHub Pages site (site-size fix, 8 Dec 2026; Mo's decision on the board).

The Pages site is the docs/ folder and GitHub Pages stops at 1 GB.  The raw arrays (.npz .npy .bin .tif) that the experiment, Turing and runoff
folders hold are read by analysis scripts only, never by a page, so they move to the Hugging Face dataset repo (the same one the site already
loads tiles and runs from), under site_arrays/<path in this repository>.  Each moved file leaves a small pointer next to its old place,
<file>.hf.json = {"hf_repo", "path", "sha256", "bytes"}, so the move is reversible and every byte is checked on the way back.

    python proto/hf_store.py move docs/proto/exp docs/proto/turing docs/proto/runoff      # HF_TOKEN in the environment (GitHub workflow)
    python proto/hf_store.py restore docs/proto/runoff/grid                                # puts the files back in place (public download)
    python proto/hf_store.py verify docs/proto/exp                                         # download every pointed file, check sha256
    python proto/hf_store.py selftest

In code: `from hf_store import local; np.load(local(path))` returns path itself when the file is there, otherwise downloads it via its
pointer (cached by huggingface_hub) and returns the cached copy.
"""
import os, sys, json, hashlib, argparse

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
HF_REPO = 'mohabeldokla/mass-flood-watch-tiles'
PREFIX = 'site_arrays'
EXTS = ('.npz', '.npy', '.bin', '.tif')
PTR = '.hf.json'


def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()


def targets(dirs):
    out = []
    for d in dirs:
        for r, _, fs in os.walk(d):
            out += [os.path.join(r, f) for f in fs if f.lower().endswith(EXTS) and os.path.isfile(os.path.join(r, f))]
    return sorted(out)


def rel(p): return os.path.relpath(os.path.abspath(p), ROOT).replace(os.sep, '/')


def move(dirs, api=None, chunk=150, dry=False):
    """Upload every array under dirs, then write its pointer and delete the local file (only after the upload commit succeeded)."""
    files = targets(dirs); tot = sum(os.path.getsize(f) for f in files)
    print(f'{len(files)} arrays, {tot / 1e6:.1f} MB')
    if dry or not files: return files
    from huggingface_hub import HfApi, CommitOperationAdd
    api = api or HfApi(token=os.environ['HF_TOKEN'])
    for i in range(0, len(files), chunk):
        part = files[i:i + chunk]; meta = {f: dict(bytes=os.path.getsize(f), sha256=sha256(f)) for f in part}
        ops = [CommitOperationAdd(path_in_repo=f'{PREFIX}/{rel(f)}', path_or_fileobj=f) for f in part]
        api.create_commit(HF_REPO, repo_type='dataset', operations=ops, commit_message=f'site arrays moved off GitHub Pages ({i + 1}-{i + len(part)})')
        for f in part:
            json.dump(dict(hf_repo=HF_REPO, path=f'{PREFIX}/{rel(f)}', **meta[f]), open(f + PTR, 'w'), indent=1); os.remove(f)
        print('moved', i + len(part), '/', len(files))
    return files


def fetch(ptr_path):
    P = json.load(open(ptr_path))
    from huggingface_hub import hf_hub_download
    p = hf_hub_download(P['hf_repo'], P['path'], repo_type='dataset')
    if os.path.getsize(p) != P['bytes'] or sha256(p) != P['sha256']: raise RuntimeError(f'{ptr_path}: downloaded file does not match its pointer')
    return p


def local(path):
    """path if the file is present, else the checked download its pointer names."""
    if os.path.exists(path) or not os.path.exists(path + PTR): return path
    return fetch(path + PTR)


def restore(dirs):
    import shutil
    n = 0
    for d in dirs:
        for r, _, fs in os.walk(d):
            for f in fs:
                if f.endswith(PTR):
                    dst = os.path.join(r, f[:-len(PTR)])
                    if not os.path.exists(dst): shutil.copyfile(fetch(os.path.join(r, f)), dst); n += 1
    print('restored', n)


def verify(dirs):
    """Download every pointed file and check bytes + sha256 (the move is trusted only after this passes)."""
    ok = bad = 0
    for d in dirs:
        for r, _, fs in os.walk(d):
            for f in fs:
                if not f.endswith(PTR): continue
                try: fetch(os.path.join(r, f)); ok += 1
                except Exception as e: bad += 1; print('BAD', os.path.join(r, f), repr(e)[:200])
    print(f'verify: {ok} ok, {bad} bad'); return bad


def selftest():
    import tempfile, numpy as np
    d = tempfile.mkdtemp(dir=ROOT); np.save(os.path.join(d, 'a.npy'), np.arange(5)); open(os.path.join(d, 'b.json'), 'w').write('{}')
    try:
        assert [os.path.basename(f) for f in targets([d])] == ['a.npy']
        class FakeApi:
            store = {}
            def create_commit(self, repo, repo_type, operations, commit_message):
                for o in operations: FakeApi.store[o.path_in_repo] = open(o.path_or_fileobj, 'rb').read()
        move([d], api=FakeApi())
        ptr = json.load(open(os.path.join(d, 'a.npy' + PTR)))
        assert not os.path.exists(os.path.join(d, 'a.npy')) and ptr['path'] == f'{PREFIX}/{rel(d)}/a.npy' and ptr['path'] in FakeApi.store
        assert local(os.path.join(d, 'b.json')) == os.path.join(d, 'b.json')
    finally:
        import shutil; shutil.rmtree(d)
    print('hf_store selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('move'); p.add_argument('dirs', nargs='+'); p.add_argument('--dry', action='store_true')
    p = sp.add_parser('restore'); p.add_argument('dirs', nargs='+')
    p = sp.add_parser('verify'); p.add_argument('dirs', nargs='+')
    sp.add_parser('selftest'); a = ap.parse_args()
    if a.cmd == 'move': move(a.dirs, dry=a.dry)
    elif a.cmd == 'restore': restore(a.dirs)
    elif a.cmd == 'verify': sys.exit(1 if verify(a.dirs) else 0)
    else: selftest()
