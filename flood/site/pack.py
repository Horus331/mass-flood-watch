"""How the website's files are written. One file holds a few named parts: 4 bytes with the length of the list, the list (JSON: name -> [start, length, type, shape]), then the parts, each squeezed with zlib.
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
    """[..., time] water bytes: a byte moves only when it has moved by two, or to and from dry. At most 3 cm off (6 above 1.2 m), an eighth smaller."""
    B = A.copy()
    for t in range(1, A.shape[-1]): v, p = A[..., t], B[..., t - 1]; B[..., t] = np.where((v > 0) & (p > 0) & (np.abs(v.astype('i2') - p) < 2), p, v)
    return B


def write(path, **parts):
    """parts: numpy array, or bytes that are already squeezed (a picture), or anything JSON can hold."""
    L, body, at = {}, [], 0
    for n, v in parts.items():
        if isinstance(v, bytes): t, s, b = 'raw', [], v
        elif isinstance(v, np.ndarray): v = np.ascontiguousarray(v); t, s, b = v.dtype.str[1:], list(v.shape), zlib.compress(v.tobytes(), 9)
        else: t, s, b = 'json', [], zlib.compress(json.dumps(v, separators=(',', ':'), ensure_ascii=False).encode(), 9)
        L[n] = [at, len(b), t, s]; body.append(b); at += len(b)
    h = json.dumps(L, separators=(',', ':')).encode(); Path(path).parent.mkdir(parents=True, exist_ok=True); Path(path).write_bytes(struct.pack('<I', len(h)) + h + b''.join(body)); return Path(path).stat().st_size


def read(path):
    b = Path(path).read_bytes(); n = struct.unpack('<I', b[:4])[0]; L = json.loads(b[4:4 + n]); o = {}
    for k, (at, m, t, s) in L.items(): q = b[4 + n + at:4 + n + at + m]; o[k] = q if t == 'raw' else json.loads(zlib.decompress(q)) if t == 'json' else np.frombuffer(zlib.decompress(q), t).reshape(s)
    return o


def picture(A, quality=60):
    """[y, x, 3] north up -> WebP"""
    from io import BytesIO; from PIL import Image
    f = BytesIO(); Image.fromarray(A.astype('u1')).save(f, 'WEBP', quality=quality, method=6); return f.getvalue()
