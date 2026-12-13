"""LF_LOSS=ga (opt-in): rate-based Green-Ampt soak-in on the unpaved part of each cell, from USDA SSURGO soils.

Why: the deployed loss is the NRCS curve number (cumulative, blind to how hard it rains) plus a flat 2 mm/h. Green-Ampt soak-in falls
as the ground fills, so a 60 mm/h burst on silt loam makes runoff that the curve number spreads over the whole storm, and a sandy hillside
keeps taking water that the curve number would shed. Pre-registration: docs/proto/runoff/PREREG_GA1.md (written before any run).

Per cell (hourly rain R, mm):
    paved share IMP      sheds rain once a 2 mm surface store (puddles, cracks) is full  (LF_GA_IA mm)
    unpaved share 1-IMP  Green-Ampt, f = K (1 + psi * dtheta / F), F = cumulative soak-in, 6 sub-steps per hour, rain steady inside the hour,
                         each sub-step solved exactly with the Green-Ampt implicit equation once the surface ponds
    open water           all rain
Inputs (fixed in the pre-registration, nothing fitted on labels):
    K      = SSURGO ksat_r of the shallowest mineral horizon x 0.5 (effective = half of saturated: entrapped air, Bouwer 1966;
             Rawls, Ahuja, Brakensiek & Shirmohammadi 1993, Handbook of Hydrology ch. 5); map units with no Ksat take the HSG rate below
    psi    = Rawls, Brakensiek & Miller (1983) wetting-front suction of the USDA texture class; no texture -> loam (88.9 mm)
    dtheta = effective porosity x (1 - Se0), Se0 = 0.5 (half full at the start; LF_GA_SE0), 0.9 where the water table is under 25 cm
    no recovery between bursts (storms here are 24-48 h; a limit written in the pre-registration)
The constant LF_INFIL_MMH must be 0 with this loss (it is the thing Green-Ampt replaces); w9 refuses otherwise.
"""
import json
import numpy as np

HSG_K = np.array([2.5, 10.0, 5.7, 2.5, 0.6], np.float32)     # mm/h by hydgrp 0 (unknown -> C), A, B, C, D: NEH-630 ch. 7 minimum-rate midpoints
LOAM = (0.463, 0.434, 88.9)                                    # Rawls 1983 loam: porosity, effective porosity, suction (mm)
SUB = 6


def params_grid(mukey, P, hydgrp, wtd, k_factor=0.5, se0=0.5):
    """Per-cell K (mm/h), psi (mm), dtheta (-) from a SSURGO map-unit grid and ga_params.json's 'params' (as written by sim/soils_ga.py).
    hydgrp / wtd: soils30 grids on the same cells (fallback K, shallow water table)."""
    keys = np.unique(mukey)
    K = np.full(mukey.shape, np.nan, np.float32); PSI = np.full(mukey.shape, LOAM[2], np.float32); EP = np.full(mukey.shape, LOAM[1], np.float32)
    for k in keys:
        d = P.get(str(int(k)))
        if not d: continue
        m = mukey == k
        if d.get('ksat_mmh') is not None and d['ksat_mmh'] > 0: K[m] = float(d['ksat_mmh']) * k_factor
        if d.get('rawls_suction_mm') is not None: PSI[m] = float(d['rawls_suction_mm']); EP[m] = float(d['rawls_eff_porosity'])
    grp = np.where(hydgrp >= 5, 4, hydgrp).astype(np.int64); grp = np.clip(grp, 0, 4)
    fb = np.isnan(K); K = np.where(fb, HSG_K[grp], K).astype(np.float32)
    se = np.where(wtd < 25, 0.9, se0).astype(np.float32)
    DT = (EP * (1.0 - se)).astype(np.float32)
    return K, PSI, DT, dict(k_mean=float(K.mean()), k_median=float(np.median(K)), k_fallback_share=round(float(fb.mean()), 3),
                            psi_mean=float(PSI.mean()), dtheta_mean=float(DT.mean()), shallow_wt_share=round(float((wtd < 25).mean()), 3))


def _ga_step(F, rate, dt, K, S):
    """One sub-step of Green-Ampt soak-in from cumulative F (mm) under steady supply `rate` (mm/h) for dt hours. S = psi*dtheta (mm).
    If the capacity at the end of the step would still exceed the supply, everything soaks in; otherwise the surface ponds inside the step:
    the time to ponding tp is from F_p = S / (rate/K - 1), then F at the step end solves F - F_p - S ln((F+S)/(F_p+S)) = K (dt - tp) (Newton)."""
    Fa = F + rate * dt                                                       # all of the supply soaks in
    cap_end = K * (1.0 + S / np.maximum(Fa, 1e-6))
    Fn = Fa.copy()
    m = (cap_end < rate) & (rate > 0)                                        # ponds inside the step: Newton on these cells only
    if not m.any(): return Fn
    Fm, rm, Km, Sm = F[m], rate[m], K[m], S[m]
    Fp = Sm / np.maximum(rm / np.maximum(Km, 1e-9) - 1.0, 1e-9)              # rate > K here, since cap_end >= K
    Fp = np.maximum(Fp, Fm)                                                  # already ponded at the start: Fp = F, tp = 0
    tp = np.clip((Fp - Fm) / rm, 0.0, dt)
    T = Km * (dt - tp)
    X = Fp + T                                                               # start Newton above the root
    for _ in range(25):
        g = X - Fp - Sm * np.log((X + Sm) / (Fp + Sm)) - T
        X = np.maximum(X - g / np.maximum(1.0 - Sm / (X + Sm), 1e-9), Fp)
        if np.abs(g).max() < 1e-6: break
    Fn[m] = np.minimum(X, Fa[m])
    return Fn


def excess(RAIN, IMP, water, K, PSI, DT, ia_imp=2.0, sub=SUB):
    """Hourly rain excess (mm) per cell. RAIN (hours, ny, nx) mm per hour. Returns (excess float32, stats)."""
    RAIN = np.asarray(RAIN, np.float32); nh = RAIN.shape[0]
    imp = np.clip(np.asarray(IMP, np.float64), 0, 1); pv = 1.0 - imp
    K = np.asarray(K, np.float64); S = np.asarray(PSI, np.float64) * np.asarray(DT, np.float64)
    F = np.zeros(RAIN.shape[1:], np.float64); Pc = np.zeros_like(F); out = np.empty_like(RAIN); dt = 1.0 / sub
    Qi_prev = np.zeros_like(F)
    for h in range(nh):
        r = RAIN[h].astype(np.float64)
        Fs = F.copy()
        for _ in range(sub): F = _ga_step(F, r, dt, K, S)
        perv = r - (F - Fs)                                                  # unpaved excess this hour
        Pc += r; Qi = np.maximum(Pc - ia_imp, 0.0); pav = Qi - Qi_prev; Qi_prev = Qi
        e = imp * pav + pv * np.maximum(perv, 0.0)
        if water is not None: e = np.where(water, r, e)
        out[h] = e.astype(np.float32)
    tin = float(RAIN.sum()); tout = float(out.sum())
    return out, dict(kept_share=round(tout / tin, 3) if tin > 0 else None, soaked_mean_mm=round(float((pv * F).mean()), 1))


def cn_reference(P, CN):
    S_ = 25400.0 / CN - 254.0; Ia = 0.2 * S_
    return (P - Ia) ** 2 / (P - Ia + S_) if P > Ia else 0.0


def selftest():
    # 1. constant rain against the closed-form Green-Ampt with ponding (Mein & Larson 1973): silt loam (Rawls K 6.5 mm/h, psi 166.8 mm,
    #    dtheta 0.486 * 0.5), 30 mm/h for 3 h
    K0, psi, dth, i = 6.5, 166.8, 0.243, 30.0; S = psi * dth
    Fp = S / (i / K0 - 1.0); tp = Fp / i
    def F_at(t):
        X = Fp + K0 * (t - tp)
        for _ in range(60): X = X - (X - Fp - S * np.log((X + S) / (Fp + S)) - K0 * (t - tp)) / (1 - S / (X + S))
        return X
    R = np.full((3, 1, 1), i, np.float32)
    e, _ = excess(R, np.zeros((1, 1)), None, np.full((1, 1), K0), np.full((1, 1), psi), np.full((1, 1), dth), sub=6)
    F_mod = 3 * i - float(e.sum()); F_ref = F_at(3.0)
    assert abs(F_mod - F_ref) < 0.05 * F_ref, (F_mod, F_ref)
    # 2. light rain under K: all soaks in; paved cell sheds rain minus 2 mm; water passes all
    e2, _ = excess(np.full((4, 1, 1), 3.0, np.float32), np.zeros((1, 1)), None, np.full((1, 1), 10.0), np.full((1, 1), 88.9), np.full((1, 1), 0.2))
    assert float(e2.sum()) == 0.0
    e3, _ = excess(np.full((4, 1, 1), 3.0, np.float32), np.ones((1, 1)), None, np.full((1, 1), 10.0), np.full((1, 1), 88.9), np.full((1, 1), 0.2))
    assert abs(float(e3.sum()) - 10.0) < 1e-4 and float(e3[0, 0, 0]) == 1.0
    e4, _ = excess(np.full((2, 1, 1), 5.0, np.float32), np.zeros((1, 1)), np.ones((1, 1), bool), np.full((1, 1), 10.0), np.full((1, 1), 88.9), np.full((1, 1), 0.2))
    assert float(e4.sum()) == 10.0
    # 3. intensity matters (the point of the method): same 60 mm as one 60 mm hour vs 6 h of 10 mm on silt loam
    burst = np.zeros((6, 1, 1), np.float32); burst[0] = 60
    steady = np.full((6, 1, 1), 10.0, np.float32)
    a = [float(excess(x, np.zeros((1, 1)), None, np.full((1, 1), 3.25), np.full((1, 1), 166.8), np.full((1, 1), 0.243))[0].sum()) for x in (burst, steady)]
    assert a[0] > a[1] + 5, a
    # 4. params_grid: K from SSURGO x 0.5, HSG fallback, shallow water table
    P = {'1': dict(ksat_mmh=33.0, rawls_suction_mm=110.1, rawls_eff_porosity=0.412), '2': dict(ksat_mmh=None)}
    mk = np.array([[1, 2], [0, 1]]); hg = np.array([[2, 4], [3, 2]]); wt = np.array([[200, 200], [200, 10]])
    Kg, Pg, Dg, st = params_grid(mk, P, hg, wt)
    assert abs(Kg[0, 0] - 16.5) < 1e-4 and abs(Kg[0, 1] - 0.6) < 1e-6 and abs(Kg[1, 0] - 2.5) < 1e-6 and abs(Dg[1, 1] - 0.412 * 0.1) < 1e-6 and abs(Pg[0, 1] - LOAM[2]) < 1e-3, (Kg, Pg, Dg)
    msg = f'lf_greenampt: constant rain F {F_mod:.1f} vs closed form {F_ref:.1f} mm; burst {a[0]:.1f} vs steady {a[1]:.1f} mm excess; paved, water, params ok'
    print(msg)
    return [msg]


if __name__ == '__main__':
    selftest()
