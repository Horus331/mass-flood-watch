/* The same equations as water.c for squares with one height each (k = 1): the fine windows of 1 m or half a metre. About ten times quicker, because nothing has to be looked up inside a square
   and the computer can do sixteen squares at a time. q is flow per metre of edge, m2/s. Called by water.py when k is 1 and there are no pipes. */
#include <math.h>
#include <omp.h>
#include <stdlib.h>
#include <string.h>
#define G 9.81f
typedef long I;
typedef float R;
static inline R lo(R a, R b) { return a < b ? a : b; }
static inline R hi(R a, R b) { return a > b ? a : b; }
static inline R third(R h) { union { float f; unsigned i; } u = {h}; u.i = 709921077u + u.i / 3; R y = u.f; y = (2 * y + h / (y * y)) * (1.f / 3); y = (2 * y + h / (y * y)) * (1.f / 3); return y; }
#pragma omp declare simd uniform(dt, dx, fast) notinbranch
static inline R edge(R q, R l, R r, R ea, R eb, R z, R n, R dt, R dx, R fast) {
    R s = q * q, a = l * q, b = r * q, h = hi(ea, eb) - z, on = h > 1e-4f ? 1.f : 0.f; h = h > 1e-4f ? h : 1e-4f; R u = lo(1, fabsf(eb - ea) / h);
    q += ((a > .1f * s && b > .1f * s) ? u * .2f + (1 - u) * lo(dt / dx * lo(fabsf(q) / h, sqrtf(G * h)), .5f) : 0) * (.5f * (l + r) - q);      /* as in water.c */
    R g = G * lo(1, fast * fast / (G * h)), c = third(h);
    q = (q - g * h * dt * (eb - ea) / dx) / (1 + g * dt * n * n * fabsf(q) / (h * h * c)); R lim = h * sqrtf(G * h); q = lo(hi(q, -lim), lim); R v = 1.67f * fabsf(q) / h; q *= v > fast ? fast / v : 1; return q * on;
}
#pragma omp declare simd uniform(fast) notinbranch
static inline R speed(R q, R ea, R eb, R z, R fast) { R h = hi(ea, eb) - z, on = h > 1e-4f ? 1.f : 0.f; h = h > 1e-4f ? h : 1e-4f; return on * hi(lo(sqrtf(G * h), fast), lo(1.67f * fabsf(q) / h, fast)); }

/* z: height of every square (9999: no land), zx, zy: crest to the next square east and north. V: water, m. top: highest level. -> steps */
I plain(I ny, I nx, const R *restrict z, const R *restrict zx, const R *restrict zy, const R *restrict rough, R *restrict V, R *restrict top, R *restrict taken, I hours_rain, const R *restrict rain, const R *restrict sink, double hours, double dxd, double cfl, double fastd, I open_edge, double *gone, const R *restrict hold) {
    I N = ny * nx, steps = 0; R dx = dxd, fast = fastd; double t = 0, T = hours * 3600, out = 0, m = .45; R *Qx = calloc(N, 4), *Qy = calloc(N, 4), *Ox = calloc(N, 4), *Oy = calloc(N, 4), *E = malloc(N * 4), *S = malloc(N * 4);
#pragma omp parallel for
    for (I i = 0; i < N; i++) E[i] = z[i] + V[i];
    int nt = lo(omp_get_max_threads(), 1 + N / 20000);
    while (t < T) {
        I hr = (I)(t / 3600); hr = hr < hours_rain - 1 ? hr : hours_rain - 1; const R *P = rain + hr * N; double dtd = cfl * dx / m, end = ((I)(t / 3600) + 1) * 3600. - t + 1e-6; dtd = dtd < T - t ? dtd : T - t; dtd = dtd < end ? dtd : end; R dt = dtd, f = dt / dx, mm = .45f; double went = 0; steps++;
        { R *a = Ox; Ox = Qx; Qx = a; a = Oy; Oy = Qy; Qy = a; }
#pragma omp parallel num_threads(nt)
        {
#pragma omp for schedule(static) reduction(max : mm)
            for (I y = 0; y < ny; y++) {
                const R *e = E + y * nx, *q = Ox + y * nx, *w = zx + y * nx, *n = rough + y * nx; R *o = Qx + y * nx; R a = 0;
                o[0] = edge(q[0], q[0], q[1], e[0], e[1], w[0], .5f * (n[0] + n[1]), dt, dx, fast);
#pragma omp simd reduction(max : a)
                for (I x = 1; x < nx - 2; x++) { o[x] = edge(q[x], q[x - 1], q[x + 1], e[x], e[x + 1], w[x], .5f * (n[x] + n[x + 1]), dt, dx, fast); a = hi(a, speed(o[x], e[x], e[x + 1], w[x], fast)); }
                I x = nx - 2; o[x] = edge(q[x], q[x - 1], q[x], e[x], e[x + 1], w[x], .5f * (n[x] + n[x + 1]), dt, dx, fast); mm = hi(mm, a);
                if (y == ny - 1) continue;
                I u = y ? nx : 0, d = y < ny - 2 ? nx : 0; q = Oy + y * nx; w = zy + y * nx; o = Qy + y * nx; a = 0;
#pragma omp simd reduction(max : a)
                for (I x = 0; x < nx; x++) { o[x] = edge(q[x], q[x - u], q[x + d], e[x], e[x + nx], w[x], .5f * (n[x] + n[x + nx]), dt, dx, fast); a = hi(a, speed(o[x], e[x], e[x + nx], w[x], fast)); }
                mm = hi(mm, a);
            }
#pragma omp for schedule(static)
            for (I y = 0; y < ny; y++) {      /* no square may give more than it holds */
                R *v = V + y * nx, *s = S + y * nx; const R *a = Qx + y * nx, *b = Qy + y * nx, *c = y ? b - nx : Ox;      /* Ox is not read as flow in row 0, see below */
                R first = y ? 1.f : 0.f; s[0] = 1; { R o = hi(a[0], 0) + hi(b[0], 0) - first * lo(c[0], 0); s[0] = o > 0 ? lo(1, v[0] / (o * f)) : 1; }
#pragma omp simd
                for (I x = 1; x < nx; x++) { R o = hi(a[x], 0) + hi(b[x], 0) - lo(a[x - 1], 0) - first * lo(c[x], 0); s[x] = o * f > v[x] ? v[x] / (o * f) : 1; }
            }
#pragma omp for schedule(static)
            for (I y = 0; y < ny; y++) {
                R *a = Qx + y * nx, *b = Qy + y * nx; const R *s = S + y * nx;
#pragma omp simd
                for (I x = 0; x < nx - 1; x++) a[x] *= a[x] > 0 ? s[x] : s[x + 1];
                if (y < ny - 1)
#pragma omp simd
                    for (I x = 0; x < nx; x++) b[x] *= b[x] > 0 ? s[x] : s[x + nx];
            }
#pragma omp for schedule(static) reduction(+ : went)
            for (I y = 0; y < ny; y++) {
                I j = y * nx; R *v = V + j, *e = E + j, *tp = top + j, *tk = taken + j; const R *a = Qx + j, *b = Qy + j, *c = y ? b - nx : Ox, *p = P + j, *k = sink + j, *h = z + j; R first = y ? 1.f : 0.f, wet = dt / 3.6e6f, c0 = f * (-a[0] - b[0] + first * c[0]);
                R v0 = v[0] + c0;
#pragma omp simd
                for (I x = 1; x < nx; x++) { R w = hi(v[x] + f * (a[x - 1] - a[x] + first * c[x] - b[x]), 0) + p[x] * wet, u = lo(w, k[x] * wet); u = k[x] > 0 ? u : 0; tk[x] += u; w -= u; w = h[x] > 9000 ? 0 : w; v[x] = w; }
                v0 = hi(v0, 0) + p[0] * wet; { R u = k[0] > 0 ? lo(v0, k[0] * wet) : 0; tk[0] += u; v0 -= u; } v[0] = h[0] > 9000 ? 0 : v0;
                if (open_edge) for (I x = 0; x < nx; x += (y == 0 || y == ny - 1) ? 1 : nx - 1) { R u = lo(hi(v[x] - hold[y * nx + x], 0), v[x] * sqrtf(G * v[x]) * .5f * f); v[x] -= u; went += u; }
#pragma omp simd
                for (I x = 0; x < nx; x++) { e[x] = h[x] + v[x]; tp[x] = (v[x] > 1e-5f && e[x] > tp[x]) ? e[x] : tp[x]; }
            }
        }
        m = mm; out += went; t += dtd;
    }
    *gone = out * dx * dx; free(Qx); free(Qy); free(Ox); free(Oy); free(E); free(S); return steps;
}
