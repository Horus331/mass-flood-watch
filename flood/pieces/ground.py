"""Ground: how much rain stays on top. One function per method, all with the same doorway: hourly rain and temperature in, runoff out.

Each cell (or basin) is split into a paved part that sheds straight to the street or stream, and a soil part. Only one loss is ever taken from the rain.
Shapes: rain and temp are [hour, place]; everything else is [place]. All in mm and hours.
"""
import numpy as np


def paved_runoff(rain, first_mm=1.5, dry_mm_h=.05):
    """Pavement holds a thin film (first_mm) that dries slowly; everything else runs off."""
    film = np.zeros(rain.shape[1]); out = np.empty_like(rain)
    for h, p in enumerate(rain):
        film = np.maximum(film - (p == 0) * dry_mm_h, 0) + p; out[h] = np.maximum(film - first_mm, 0); film = np.minimum(film, first_mm)
    return out


def snow(rain, temp, melt=.12):
    """Falls as snow below 0.5 C and melts melt mm per hour and degree above it. -> water reaching the ground, snow store"""
    store = np.zeros(rain.shape[1]); w = np.empty_like(rain); s = np.empty_like(rain)
    for h, (p, t) in enumerate(zip(rain, temp)):
        cold = t < .5; store = store + p * cold; m = np.minimum(store, melt * np.maximum(t - .5, 0)); store = store - m; w[h] = p * ~cold + m; s[h] = store
    return w, s


def dry_out(temp, sun):
    """Water plants and air can take, mm per hour (Oudin et al. 2005 form with sunlight at the ground, so / 70 and not / 100: gives 660 mm a year here)."""
    return np.maximum(temp + 5, 0) / 70 * sun * 3600 / 2.45e6


def store(rain, temp, sun, room, *, shape=.3, drain=.2, start=.5):
    """Soil as a store that remembers. room: how much it can hold (mm, from the soil map). It fills with rain, loses water to plants by season, and drains.
    Low wet corners fill first (Xinanjiang / VIC curve, `shape`), so a wet winter soil sheds a third of the rain and a dry August soil almost none."""
    room = np.broadcast_to(np.asarray(room, float), rain.shape[1:]); w = start * room; b = shape; top = room * (1 + b); et = dry_out(temp, sun); out = np.empty_like(rain); wet = np.empty_like(rain)
    for h, p in enumerate(rain):
        i0 = top * (1 - np.maximum(1 - w / room, 0) ** (1 / (1 + b)))
        full = i0 + p >= top; r = np.where(full, p - (room - w), p - (room - w) + room * np.maximum(1 - (i0 + p) / top, 0) ** (1 + b)); r = np.clip(r, 0, p)
        w = w + p - r; f = w / room; w = np.clip(w - et[h] * np.minimum(1, f / .6) - drain * room / 24 * f ** 4, 0, room); out[h] = r; wet[h] = w / room
    return out, wet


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
