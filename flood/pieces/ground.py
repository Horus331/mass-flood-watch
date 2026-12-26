"""Ground: how much rain stays on top. One function per method, all with the same doorway: hourly rain and temperature in, runoff out.

Each cell (or basin) is split into a paved part that sheds straight to the street or stream, and a soil part. Only one loss is ever taken from the rain.
Shapes: rain and temp are [hour, place]; everything else is [place]. All in mm and hours.
"""
import numpy as np, numba as nb


@nb.njit(parallel=True, cache=True)
def _paved(rain, first, dry, out):
    H, N = rain.shape
    for i in nb.prange(N):
        film = 0.
        for h in range(H):
            p = rain[h, i]; film = (max(film - dry, 0.) if p == 0 else film) + p; out[h, i] = max(film - first, 0.); film = min(film, first)


def paved_runoff(rain, first_mm=1.5, dry_mm_h=.05):
    """Pavement holds a thin film (first_mm) that dries slowly; everything else runs off."""
    out = np.empty_like(rain); _paved(rain, first_mm, dry_mm_h, out); return out


@nb.njit(parallel=True, cache=True)
def _snow(rain, temp, phase, melt, w, s):
    H, N = rain.shape
    for i in nb.prange(N):
        pack = 0.
        for h in range(H):
            p, t = rain[h, i], temp[h, i]
            f = phase[h, i]; cold = f == 2 or (f == 0 and t < .5)
            if cold: pack += p; p = 0.
            m = min(pack, melt * max(t - .5, 0.)); pack -= m; w[h, i] = p + m
            s[h, i] = pack


def snow(rain, temp, melt=.12, phase=None):
    """Falls as snow below 0.5 C and melts melt mm per hour and degree above it. phase: 1 rain, 2 snow where a weather model says so (prep/rain_or_snow.py), 0 not known. -> water reaching the ground, snow store"""
    phase = np.zeros(rain.shape, 'u1') if phase is None else phase
    w = np.empty_like(rain); s = np.empty_like(rain); _snow(rain, np.asarray(temp, rain.dtype), phase, melt, w, s); return w, s


def dry_out(temp, sun):
    """Water plants and air can take, mm per hour (Oudin et al. 2005 form with sunlight at the ground, so / 70 and not / 100: gives 660 mm a year here)."""
    return np.maximum(temp + 5, 0) / 70 * sun * 3600 / 2.45e6


@nb.njit(parallel=True, cache=True)
def _store(rain, et, room, b, drain, start, out, wet):
    H, N = rain.shape
    for i in nb.prange(N):
        R = room[i]; w = start * R; top = R * (1 + b)
        for h in range(H):
            p = rain[h, i]; r = 0.
            if p > 0:
                i0 = top * (1 - max(1 - w / R, 0.) ** (1 / (1 + b))); r = p - (R - w)
                if i0 + p < top: r += R * (1 - (i0 + p) / top) ** (1 + b)
                r = min(max(r, 0.), p)
            w += p - r; f = w / R; w = min(max(w - et[h, i] * min(1., f / .6) - drain * R / 24 * f ** 4, 0.), R); out[h, i] = r; wet[h, i] = w / R


def store(rain, temp, sun, room, *, shape=.3, drain=.2, start=.5):
    """Soil as a store that remembers. room: how much it can hold (mm, from the soil map). It fills with rain, loses water to plants by season, and drains.
    Low wet corners fill first (Xinanjiang / VIC curve, `shape`), so a wet winter soil sheds a third of the rain and a dry August soil almost none."""
    room = np.broadcast_to(np.asarray(room, float), rain.shape[1:]).copy(); out = np.empty_like(rain); wet = np.empty_like(rain)
    _store(rain, np.asarray(dry_out(temp, sun), rain.dtype), room, shape, drain, start, out, wet); return out, wet


def curve_number(rain, s_mm, *, first=.2, memory_h=120, dry_gain=1.0):
    """SCS curve number on the soil only, hour by hour inside a storm (a storm ends after 6 dry hours). s_mm: storage at average wetness.
    Storage shrinks after a wet spell: rain of the last days against its usual amount."""
    n = rain.shape[1]; P = np.zeros(n); Q = np.zeros(n); dry = np.full(n, 99); api = np.zeros(n); k = .5 ** (1 / memory_h); S = np.array(np.broadcast_to(s_mm, n), float); out = np.empty_like(rain)
    for h, p in enumerate(rain):
        new = (dry >= 6) & (p > 0); P[new] = 0; Q[new] = 0; S = np.where(new, s_mm * np.exp(dry_gain * (15 - api) / 30), S); P += p
        e = np.maximum(P - first * S, 0); q = e ** 2 / (e + S); out[h] = np.maximum(q - Q, 0); Q = q; dry = np.where(p > .2, 0, dry + 1); api = api * k + p
    return out


def green_ampt(rain, ks, *, suction=110., deficit=.25, recover_h=48):
    """Soaks in at a rate that falls as the storm goes on. Fast soils take almost everything; saturation from below is not in it."""
    n = rain.shape[1]; F = np.zeros(n); out = np.empty_like(rain)
    for h, p in enumerate(rain):
        cap = ks * (1 + suction * deficit / np.maximum(F, .5)); inf = np.minimum(p, cap); F = np.where(p > .1, F + inf, F * np.exp(-1 / recover_h)); out[h] = p - inf
    return out


def old_model(rain, cn_soil, paved):
    """What the old project did, for comparison: one mixed curve number x 0.88, then 2 mm/h more from whatever is left."""
    cn = np.clip((paved * 98 + (1 - paved) * cn_soil) * .88, 30, 98); s = 25400 / cn - 254; n = rain.shape[1]; P = np.zeros(n); Q = np.zeros(n); dry = np.full(n, 99); out = np.empty_like(rain)
    for h, p in enumerate(rain):
        new = (dry >= 6) & (p > 0); P[new] = 0; Q[new] = 0; P += p; e = np.maximum(P - .2 * s, 0); q = e ** 2 / (e + s); out[h] = np.maximum(np.maximum(q - Q, 0) - 2, 0); Q = q; dry = np.where(p > .2, 0, dry + 1)
    return out


CURVE = np.array([70, 30, 55, 70, 77, 55, 66, 74.])   # woods and grass in fair to good shape: unknown or urban (taken as C), then soil groups A, B, C, D, A/D, B/D, C/D


def room(group):
    """How much water (mm) a soil group can hold: 25400 / CN - 254. Sand (A) most, clay (D) least."""
    return 25400 / CURVE[group] - 254
