"""The core. It knows nothing about water: it runs named pieces in order, checks what they hand over, and remembers results.

    @piece('pipes.to_brook', needs=['paved_mm', 'pipe_mmh'], gives=['water_in_mm'])
    def to_brook(tray, *, uneven=True): return {'water_in_mm': ...}
"""
import hashlib, importlib, inspect, json, pickle, pkgutil
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).parent; PIECES = {}
CONTRACT = yaml.safe_load((HERE / 'contract.yaml').read_text())


def piece(name, needs=(), gives=()):
    unknown = [n for n in (*needs, *gives) if n not in CONTRACT and n not in ('storm', 'place')]
    if unknown: raise KeyError(f'{name}: {unknown} not in contract.yaml')
    def add(f):
        if name in PIECES and PIECES[name]['f'].__code__.co_filename != f.__code__.co_filename: raise KeyError(f'{name} is defined twice')
        PIECES[name] = dict(f=f, needs=list(needs), gives=list(gives)); return f
    return add


def load_pieces():
    from . import pieces
    for m in pkgutil.iter_modules(pieces.__path__): importlib.import_module(f'{pieces.__name__}.{m.name}')


def check(name, value):
    """Stop a value that is not a number or is out of its range, at the piece that made it."""
    r = CONTRACT[name].get('range')
    if not r: return
    a = np.asarray(value, float)
    if not np.isfinite(a).all(): raise ValueError(f'{name} holds values that are not numbers')
    if a.size and (a.min() < r[0] - 1e-6 or a.max() > r[1] + 1e-6): raise ValueError(f'{name} runs from {a.min():.3g} to {a.max():.3g}, allowed {r}')


def _hash(*things): return hashlib.sha256(json.dumps(things, sort_keys=True, default=str).encode()).hexdigest()[:16]


def settings(path):
    """An experiment is base.yaml with one change. Anything it does not name stays as in the base."""
    path = Path(path); e = yaml.safe_load(path.read_text())
    if 'base' not in e: return e
    b = settings(path.parent / f'{e["base"]}.yaml'); ch = e.get('change', {})
    if len(ch) != 1: raise ValueError(f'{path.name} changes {len(ch)} things; one at a time')
    slot = next(iter(ch))
    if slot not in b['pieces']: raise KeyError(f'no slot called {slot}')
    return {**b, 'pieces': {**b['pieces'], **ch}, 'question': e.get('question')}


def run(conf, storm, cache=None, place=None):
    """Run every piece of one experiment for one storm (at one place). -> the tray: {name: value}
    A piece sees only what it asked for. One that does not ask for 'storm' is worked out once and kept for all storms. cache: a folder, or a dict to keep things in memory."""
    load_pieces(); tray = dict(storm=storm, place=place); keys = dict(storm=_hash('storm', storm), place=_hash('place', place)); changes = {'storm'}      # names that differ from storm to storm
    for slot, spec in conf['pieces'].items():
        name, opt = (spec, {}) if isinstance(spec, str) else (spec['use'], {k: v for k, v in spec.items() if k != 'use'})
        p = PIECES[f'{slot}.{name}']; lack = [n for n in p['needs'] if n not in tray]
        if lack: raise KeyError(f'{slot}.{name} needs {lack}, and no earlier piece gave it')
        key = _hash(slot, name, opt, inspect.getsource(p['f']), [keys[n] for n in p['needs']]); f = Path(cache) / f'{key}.pkl' if cache is not None and not isinstance(cache, dict) else None
        if isinstance(cache, dict) and key in cache: out = cache[key]
        elif f and f.exists(): out = pickle.loads(f.read_bytes())
        else:
            out = p['f']({n: tray[n] for n in p['needs']}, **opt)
            if set(out) != set(p['gives']): raise KeyError(f'{slot}.{name} promised {p["gives"]} and gave {list(out)}')
            for n, v in out.items(): check(n, v)
            if f: f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(pickle.dumps(out))
            if isinstance(cache, dict) and not changes & set(p['needs']): cache[key] = out
        tray.update(out); keys.update({n: key for n in out}); changes |= set(out) if changes & set(p['needs']) else set()
    return tray
