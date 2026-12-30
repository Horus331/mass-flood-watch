"""How the website's files are written. One file holds a few named parts: 4 bytes with the length of the list, the list (JSON: name -> [start, length, type, shape]), then the parts, each squeezed with zstd (a list entry that ends in "z") or, in older files, zlib.
app.js opens them with `unpack`. Water depth is one byte: 3 cm steps up to 1.2 m, then 6 cm steps (CM); less than 8 cm in a square of 20 m counts as dry."""
import json, struct, zlib
from pathlib import Path
import numpy as np

CM = np.array([3 * c if c <= 40 else 120 + 6 * (c - 40) for c in range(256)])      # byte -> cm; the same line stands in app.js
SIDE = 9000


def code(cm, least=8): cm = np.asarray(cm, float); return np.where(cm < least, 0, np.searchsorted((CM[1:] + CM[:-1]) / 2, cm)).astype('u1')


def steps(A, axis):
    """Differences along one axis, wrapping around, so that slow changes squeeze well."""
    B = A.copy(); a = [slice(None)] * A.ndim; b = list(a); a[axis] = slice(1, None); b[axis] = slice(None, -1); B[tuple(a)] = A[tuple(a)] - A[tuple(b)]; return B


def _guess(A):
    """What each number would be by its neighbours to the left, above and between: a slope goes on, an edge stays an edge (the rule of JPEG-LS)."""
    p = np.pad(A.astype('i4'), ((1, 0), (1, 0))); a, b, c = p[1:, :-1], p[:-1, 1:], p[:-1, :-1]; return np.where(c >= np.maximum(a, b), np.minimum(a, b), np.where(c <= np.minimum(a, b), np.maximum(a, b), a + b - c))


def slopes(A):
    """[y, x] minus that guess, wrapping around. For ground it squeezes a sixth smaller than steps; `unslope` in app.js turns it back."""
    return (A.astype('i4') - _guess(A)).astype(A.dtype)


def calm(A):
    """[..., time] water bytes with as few moves as can be: every byte at most one step off (3 cm; 6 above 1.2 m), dry stays dry and wet stays wet. A quarter smaller."""
    n = A.shape[-1]; F = A.reshape(-1, n).astype('i2'); k = np.arange(len(F)); lo, hi, since = F[:, 0].copy(), F[:, 0].copy(), np.zeros(len(F), 'i4'); starts = np.zeros(F.shape, bool); starts[:, 0] = True; V = np.zeros_like(F)
    for t in range(1, n): v = F[:, t]; l, h = np.minimum(lo, v), np.maximum(hi, v); new = (h - l > 2) | ((v == 0) != (lo == 0)); q = k[new]; V[q, since[q]] = (lo[q] + hi[q]) // 2; starts[q, t] = True; since[q] = t; lo, hi = np.where(new, v, l), np.where(new, v, h)
    V[k, since] = (lo + hi) // 2; at = np.maximum.accumulate(np.where(starts, np.arange(n), 0), 1); return np.take_along_axis(V, at, 1).astype('u1').reshape(A.shape)


def squeeze(b): import zstandard; return zstandard.ZstdCompressor(compression_params=zstandard.ZstdCompressionParameters.from_level(19, window_log=23)).compress(b)
def open_up(b, how):
    if not how: return zlib.decompress(b)
    import zstandard; return zstandard.ZstdDecompressor().decompress(b)


def write(path, **parts):
    """parts: numpy array, or bytes that are already squeezed (a picture), or anything JSON can hold."""
    L, body, at = {}, [], 0
    for n, v in parts.items():
        if isinstance(v, bytes): t, s, b = 'raw', [], v
        elif isinstance(v, np.ndarray): v = np.ascontiguousarray(v); t, s, b = v.dtype.str[1:], list(v.shape), squeeze(v.tobytes())
        else: t, s, b = 'json', [], squeeze(json.dumps(v, separators=(',', ':'), ensure_ascii=False).encode())
        L[n] = [at, len(b), t, s] + ['z'] * (t != 'raw'); body.append(b); at += len(b)
    h = json.dumps(L, separators=(',', ':')).encode(); Path(path).parent.mkdir(parents=True, exist_ok=True); Path(path).write_bytes(struct.pack('<I', len(h)) + h + b''.join(body)); return Path(path).stat().st_size


def read(path):
    """path, or the bytes of a file"""
    b = path if isinstance(path, bytes) else Path(path).read_bytes(); n = struct.unpack('<I', b[:4])[0]; L = json.loads(b[4:4 + n]); o = {}
    for k, (at, m, t, s, *how) in L.items(): q = b[4 + n + at:4 + n + at + m]; o[k] = q if t == 'raw' else json.loads(open_up(q, how)) if t == 'json' else np.frombuffer(open_up(q, how), t).reshape(s)
    return o


def picture(A, quality=60):
    """[y, x, 3] north up -> WebP"""
    from io import BytesIO; from PIL import Image
    f = BytesIO(); Image.fromarray(A.astype('u1')).save(f, 'WEBP', quality=quality, method=6); return f.getvalue()
