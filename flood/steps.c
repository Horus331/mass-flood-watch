/* plain.c with time steps of their own for every block of 31 x 31 squares: where the water is slow, a step is 2, 4 or 8 times as long as where it is fast. The same equations on every edge.
   A block holds its squares close together in memory, with a rim of its neighbours' water around them. An edge between two blocks goes with the shorter step of the two, and what it moves is taken from one side and given to the other at the same turn. Called by water.py, run_fine(own=True). */
#include <math.h>
#ifdef __SSE__
#include <xmmintrin.h>
#define TINY _mm_setcsr(_mm_getcsr() | 0x8040);      /* numbers near 1e-40 count as 0: they are slow, and no water */
#else
#define TINY
#endif
#include <omp.h>
#include <stdlib.h>
#include <string.h>
#define G 9.81f
#define B 31
#define W 48      /* numbers in a row of a block: 2 before the first square, B, and room to make it even */
#define ROWS (B + 3)
#define DEEP 3
typedef long I;
typedef float R;
#define ALWAYS static inline __attribute__((always_inline))
ALWAYS R lo(R a, R b) { return a < b ? a : b; }
ALWAYS R hi(R a, R b) { return a > b ? a : b; }
ALWAYS R third(R h) { union { float f; unsigned i; } u = {h}; u.i = 709921077u + u.i / 3; R y = u.f; y = (2 * y + h / (y * y)) * (1.f / 3); y = (2 * y + h / (y * y)) * (1.f / 3); return y; }
ALWAYS R edge(R q, R l, R r, R ea, R eb, R z, R n, R dt, R dx, R fast) {      /* as in plain.c */
    R s = q * q, a = l * q, b = r * q, h = hi(ea, eb) - z, on = h > 1e-4f ? 1.f : 0.f; h = h > 1e-4f ? h : 1e-4f; R u = lo(1, fabsf(eb - ea) / h);
    q += ((a > .1f * s && b > .1f * s) ? u * .2f + (1 - u) * lo(dt / dx * lo(fabsf(q) / h, sqrtf(G * h)), .5f) : 0) * (.5f * (l + r) - q);
    R g = G * lo(1, fast * fast / (G * h)), c = third(h);
    q = (q - g * h * dt * (eb - ea) / dx) / (1 + g * dt * n * n * fabsf(q) / (h * h * c)); R lim = h * sqrtf(G * h); q = lo(hi(q, -lim), lim); R v = 1.67f * fabsf(q) / h; q *= v > fast ? fast / v : 1; return q * on;
}
ALWAYS R speed(R q, R ea, R eb, R z, R fast) { R h = hi(ea, eb) - z, on = h > 1e-4f ? 1.f : 0.f; h = h > 1e-4f ? h : 1e-4f; return on * hi(lo(sqrtf(G * h), fast), lo(1.67f * fabsf(q) / h, fast)); }

typedef struct { R z[ROWS][W], zx[ROWS][W], zy[ROWS][W], nx[ROWS][W], ny[ROWS][W], V[ROWS][W], E[ROWS][W], Qx[ROWS][W], Qy[ROWS][W], Mx[ROWS][W], My[ROWS][W], Fx[ROWS][W], Fy[ROWS][W], S[ROWS][W], top[ROWS][W], taken[ROWS][W], rain[ROWS][W], sink[ROWS][W]; R fast; I y0, x0; int L, edge, by[4]; } Block;      /* by: the blocks west, east, south, north (-1: none) */
#define AT(a, y, x) (a)[(y) + 2][(x) + 2]

/* as plain() in plain.c; work: how many squares were computed, all steps together */
I steps(I ny, I nx, const R *restrict z, const R *restrict zx, const R *restrict zy, const R *restrict rough, R *restrict V, R *restrict top, R *restrict taken, I hours_rain, const R *restrict rain, const R *restrict sink, double hours, double dxd, double cfl, double fastd, I open_edge, double *gone, const R *restrict hold, double *work) {
    I ky = (ny + B - 1) / B, kx = (nx + B - 1) / B, count = 0, K = 0; const R dx = dxd, fast = fastd; double t = 0, T = hours * 3600, out = 0, did = 0; int *num = malloc(ky * kx * sizeof(int));
    for (I b = 0; b < ky; b++) for (I a = 0; a < kx; a++) { int land = 0; for (I y = b * B; y < (b + 1) * B && y < ny; y++) for (I x = a * B; x < (a + 1) * B && x < nx; x++) land |= z[y * nx + x] < 9000; num[b * kx + a] = land ? (int)K++ : -1; }
    Block *D = aligned_alloc(64, (K * sizeof(Block) + 63) / 64 * 64); int *act[DEEP + 1], na[DEEP + 1], *side[DEEP + 1], ns[DEEP + 1]; for (int l = 0; l <= DEEP; l++) { act[l] = malloc(K * sizeof(int)); side[l] = malloc(K * sizeof(int)); }
#pragma omp parallel for schedule(static)
    for (I c = 0; c < ky * kx; c++) if (num[c] >= 0) {
        I b = c / kx, a = c % kx; Block *d = D + num[c]; memset(d, 0, sizeof(Block)); d->y0 = b * B; d->x0 = a * B; d->fast = fast; d->by[0] = a ? num[c - 1] : -1; d->by[1] = a < kx - 1 ? num[c + 1] : -1; d->by[2] = b ? num[c - kx] : -1; d->by[3] = b < ky - 1 ? num[c + kx] : -1;
        for (I y = -2; y <= B; y++) for (I x = -2; x < W - 2; x++) {
            I r = d->y0 + y, s = d->x0 + x, i = r * nx + s; int in = r >= 0 && r < ny && s >= 0 && s < nx; AT(d->z, y, x) = in ? z[i] : 9999; AT(d->zx, y, x) = in && s < nx - 1 ? zx[i] : 9999; AT(d->zy, y, x) = in && r < ny - 1 ? zy[i] : 9999; AT(d->E, y, x) = in ? z[i] : 9999;
            AT(d->nx, y, x) = in && s < nx - 1 ? .5f * (rough[i] + rough[i + 1]) : .05f; AT(d->ny, y, x) = in && r < ny - 1 ? .5f * (rough[i] + rough[i + nx]) : .05f;
            if (in && y >= 0 && y < B && x >= 0 && x < B) { AT(d->V, y, x) = V[i]; AT(d->E, y, x) = z[i] + V[i]; AT(d->sink, y, x) = sink[i]; d->edge |= open_edge && (!r || r == ny - 1 || !s || s == nx - 1); }
        }
    }
    I old = -1;
    while (t < T - 1e-6) {
        I hr = (I)((t + 1e-4) / 3600); double left = (hr + 1) * 3600. - t; left = left < T - t ? left : T - t; hr = hr < hours_rain - 1 ? hr : hours_rain - 1;
        if (hr != old) { old = hr; const R *P = rain + hr * ny * nx;
#pragma omp parallel for schedule(static)
            for (I k = 0; k < K; k++) { Block *d = D + k; for (I y = 0; y < B && d->y0 + y < ny; y++) for (I x = 0; x < B && d->x0 + x < nx; x++) AT(d->rain, y, x) = P[(d->y0 + y) * nx + d->x0 + x]; } }
        R mm = .45f; for (I k = 0; k < K; k++) mm = hi(mm, D[k].fast);
        double dt0 = cfl * dx / mm; int turns = 1 << DEEP; if (dt0 * turns > left) dt0 = left / turns;      /* eight short steps make one round */
        for (I k = 0; k < K; k++) { int l = 0; while (l < DEEP && D[k].fast * (2 << l) <= mm) l++; D[k].L = l; }
        for (int q = 0; q < 2 * DEEP; q++) for (I k = 0; k < K; k++) for (int s = 0; s < 4; s++) { int n = D[k].by[s]; if (n >= 0 && D[k].L > D[n].L + 1) D[k].L = D[n].L + 1; }
        for (int l = 0; l <= DEEP; l++) { na[l] = ns[l] = 0; for (I k = 0; k < K; k++) { if (D[k].L <= l) act[l][na[l]++] = k; else for (int s = 0; s < 4; s++) if (D[k].by[s] >= 0 && D[D[k].by[s]].L <= l) { side[l][ns[l]++] = k; break; } } }
        for (int n = 0; n < turns; n++) {
            int l = n ? __builtin_ctz(n) : DEEP; l = l < DEEP ? l : DEEP; const int *A = act[l], *C = side[l]; I m = na[l], ms = ns[l]; double went = 0; count++; did += m * B * (double)B;
#define ON(k) ((k) >= 0 && D[k].L <= l)
#pragma omp parallel
            {
                TINY
#pragma omp for schedule(dynamic, 8)
                for (I q = 0; q < m; q++) {      /* 1. the neighbours' water around the block, and the flow over every edge, the four rims too */
                    Block *d = D + A[q]; const R dt = dt0 * (1 << d->L); R a = 0, dv[32], own[32], df[2]; int *n_ = d->by; for (int x = 0; x < 32; x++) { dv[x] = dt; own[x] = x < B; }      /* loops go over 32 numbers because the machine takes 16 at a time; the last one lies outside and is not used */
                   
                    R rim[4]; for (int s = 0; s < 4; s++) { int o = n_[s] >= 0 && D[n_[s]].L < d->L ? D[n_[s]].L : d->L; rim[s] = dt0 * (1 << o); } dv[0] = rim[0]; dv[31] = rim[1]; df[0] = rim[2]; df[1] = rim[3];
                    if (n_[0] >= 0) { const Block *o = D + n_[0]; for (I y = 0; y < B; y++) { AT(d->E, y, -1) = AT(o->E, y, B - 1); AT(d->Qx, y, -2) = AT(o->Qx, y, B - 2); } }
                    if (n_[1] >= 0) { const Block *o = D + n_[1]; for (I y = 0; y < B; y++) { AT(d->E, y, B) = AT(o->E, y, 0); AT(d->Qx, y, B) = AT(o->Qx, y, 0); } }
                    if (n_[2] >= 0) { const Block *o = D + n_[2]; memcpy(&AT(d->E, -1, 0), &AT(o->E, B - 1, 0), B * 4); memcpy(&AT(d->Qy, -2, 0), &AT(o->Qy, B - 2, 0), B * 4); }
                    if (n_[3] >= 0) { const Block *o = D + n_[3]; memcpy(&AT(d->E, B, 0), &AT(o->E, 0, 0), B * 4); memcpy(&AT(d->Qy, B, 0), &AT(o->Qy, 0, 0), B * 4); }
                    for (I y = 0; y < B; y++) {
                        R *restrict o = d->Mx[y + 2] + 1, *restrict f = d->Fx[y + 2] + 1; const R *q_ = d->Qx[y + 2] + 1, *e = d->E[y + 2] + 1, *w = d->zx[y + 2] + 1, *r = d->nx[y + 2] + 1;
#pragma omp simd reduction(max : a)
                        for (int x = 0; x < 32; x++) { R v = edge(q_[x], q_[x - 1], q_[x + 1], e[x], e[x + 1], w[x], r[x], dv[x], dx, fast); o[x] = v; f[x] = v * dv[x] / dx; a = hi(a, speed(v, e[x], e[x + 1], w[x], fast)); }
                    }
                    for (I y = -1; y < B; y++) {
                        const R g = y < 0 ? df[0] : y == B - 1 ? df[1] : dt; R *restrict o = d->My[y + 2] + 2, *restrict f = d->Fy[y + 2] + 2; const R *q_ = d->Qy[y + 2] + 2, *e = d->E[y + 2] + 2, *w = d->zy[y + 2] + 2, *r = d->ny[y + 2] + 2;
#pragma omp simd reduction(max : a)
                        for (int x = 0; x < 32; x++) { R v = edge(q_[x], q_[x - W], q_[x + W], e[x], e[x + W], w[x], r[x], g, dx, fast); o[x] = v; f[x] = v * g / dx; a = hi(a, own[x] * speed(v, e[x], e[x + W], w[x], fast)); }
                    }
                    for (I y = 0; y < B; y++) {      /* 2. no square may give more than it holds */
                        const R *f = d->Fx[y + 2] + 2, *g = d->Fy[y + 2] + 2, *v = d->V[y + 2] + 2; R *restrict s = d->S[y + 2] + 2;
#pragma omp simd
                        for (int x = 0; x < 32; x++) { R o = hi(f[x], 0) + hi(g[x], 0) - lo(f[x - 1], 0) - lo(g[x - W], 0); s[x] = o > v[x] ? v[x] / o : 1; }
                    }
                    d->fast = a;
                }
#pragma omp for schedule(dynamic, 8) reduction(+ : went)
                for (I q = 0; q < m; q++) {      /* 3. the flows cut to it, and the water of the block's own squares. A square next door whose turn it is not gives at most half of what it holds over one edge, since a corner has two */
                    Block *d = D + A[q]; const R dt = dt0 * (1 << d->L), wet = dt / 3.6e6f; int *n_ = d->by;
#define HALF(v, f) lo(1, .5f * (v) / hi(fabsf(f), 1e-20f))
#define NEXT(o, on, y, x, f) ((on) ? AT(o->S, y, x) : HALF(AT(o->V, y, x), f))
                    if (n_[0] >= 0) { const Block *o = D + n_[0]; int on = ON(n_[0]); for (I y = 0; y < B; y++) { R f = AT(d->Fx, y, -1); AT(d->S, y, -1) = NEXT(o, on, y, B - 1, f); } }
                    if (n_[1] >= 0) { const Block *o = D + n_[1]; int on = ON(n_[1]); for (I y = 0; y < B; y++) { R f = AT(d->Fx, y, B - 1); AT(d->S, y, B) = NEXT(o, on, y, 0, f); } }
                    if (n_[2] >= 0) { const Block *o = D + n_[2]; int on = ON(n_[2]); for (I x = 0; x < B; x++) { R f = AT(d->Fy, -1, x); AT(d->S, -1, x) = NEXT(o, on, B - 1, x, f); } }
                    if (n_[3] >= 0) { const Block *o = D + n_[3]; int on = ON(n_[3]); for (I x = 0; x < B; x++) { R f = AT(d->Fy, B - 1, x); AT(d->S, B, x) = NEXT(o, on, 0, x, f); } }
                    for (I y = -1; y < B; y++) {
                        R *restrict f = d->Fy[y + 2] + 2, *restrict p = d->Qy[y + 2] + 2; const R *o = d->My[y + 2] + 2, *s = d->S[y + 2] + 2;
#pragma omp simd
                        for (int x = 0; x < 32; x++) { R c = f[x] > 0 ? s[x] : s[x + W]; f[x] *= c; p[x] = o[x] * c; }
                    }
                    for (I y = 0; y < B; y++) {
                        R *restrict f = d->Fx[y + 2] + 1, *restrict p = d->Qx[y + 2] + 1; const R *o = d->Mx[y + 2] + 1, *s = d->S[y + 2] + 1;
#pragma omp simd
                        for (int x = 0; x < 32; x++) { R c = f[x] > 0 ? s[x] : s[x + 1]; f[x] *= c; p[x] = o[x] * c; }
                        f++; R *restrict v = d->V[y + 2] + 2, *restrict e = d->E[y + 2] + 2, *restrict tp = d->top[y + 2] + 2, *restrict tk = d->taken[y + 2] + 2; const R *g = d->Fy[y + 2] + 2, *rn = d->rain[y + 2] + 2, *sk = d->sink[y + 2] + 2, *h = d->z[y + 2] + 2;
#pragma omp simd
                        for (int x = 0; x < 32; x++) { R w = hi(v[x] + f[x - 1] - f[x] + g[x - W] - g[x], 0) + rn[x] * wet, u = lo(w, sk[x] * wet); tk[x] += u; w = h[x] > 9000 ? 0 : w - u; v[x] = w; e[x] = h[x] + w; tp[x] = hi(tp[x], w); }
                        if (d->edge) for (int x = 0; x < B; x++) { I r = d->y0 + y, c = d->x0 + x; if (r >= ny || c >= nx || (r && r < ny - 1 && c && c < nx - 1)) continue; R u = lo(hi(v[x] - hold[r * nx + c], 0), v[x] * sqrtf(G * v[x]) * .5f * dt / dx); v[x] -= u; e[x] = h[x] + v[x]; went += u; }
                    }
                }
#pragma omp for schedule(dynamic, 8)
                for (I q = 0; q < ms; q++) {      /* 4. what the neighbours took or gave over the rim of a block that waits */
                    Block *d = D + C[q]; int *n_ = d->by;
#define GIVE(y, x, f) { R w = hi(AT(d->V, y, x) + (f), 0); AT(d->V, y, x) = w; AT(d->E, y, x) = AT(d->z, y, x) + w; AT(d->top, y, x) = hi(AT(d->top, y, x), w); }
                    if (ON(n_[0])) { const Block *o = D + n_[0]; for (I y = 0; y < B; y++) { GIVE(y, 0, AT(o->Fx, y, B - 1)) AT(d->Qx, y, -1) = AT(o->Qx, y, B - 1); } }
                    if (ON(n_[1])) { const Block *o = D + n_[1]; for (I y = 0; y < B; y++) { GIVE(y, B - 1, -AT(o->Fx, y, -1)) AT(d->Qx, y, B - 1) = AT(o->Qx, y, -1); } }
                    if (ON(n_[2])) { const Block *o = D + n_[2]; for (I x = 0; x < B; x++) { GIVE(0, x, AT(o->Fy, B - 1, x)) AT(d->Qy, -1, x) = AT(o->Qy, B - 1, x); } }
                    if (ON(n_[3])) { const Block *o = D + n_[3]; for (I x = 0; x < B; x++) { GIVE(B - 1, x, -AT(o->Fy, -1, x)) AT(d->Qy, B - 1, x) = AT(o->Qy, -1, x); } }
                }
            }
            out += went;
        }
        t += dt0 * turns;
    }
#pragma omp parallel for schedule(static)
    for (I k = 0; k < K; k++) { Block *d = D + k; for (I y = 0; y < B && d->y0 + y < ny; y++) for (I x = 0; x < B && d->x0 + x < nx; x++) { I i = (d->y0 + y) * nx + d->x0 + x; V[i] = AT(d->V, y, x); taken[i] += AT(d->taken, y, x); if (AT(d->top, y, x) > 1e-5f) top[i] = hi(top[i], z[i] + AT(d->top, y, x)); } }
    *gone = out * dx * dx; *work = did / ((double)ny * nx); free(D); free(num); for (int l = 0; l <= DEEP; l++) { free(act[l]); free(side[l]); } return count;
}
