/* The time loop of water.py (equations and sources there). water.py compiles this file by itself the first time.
   Quick because it works only on land, remembers in which slice of the sorted heights the water stood, and does the strips of an edge together. */
#include <math.h>
#include <omp.h>
#include <stdlib.h>
#include <string.h>
#define G 9.81
typedef long I;
typedef const float *restrict F;
static inline double lo(double a, double b) { return a < b ? a : b; }
static inline double hi(double a, double b) { return a > b ? a : b; }

/* Where the water stands in one square: n sorted heights s above the lowest one, c = their running sum. The slice it stands in is kept in Slice, so that most steps never touch s and c. */
typedef struct { float need0, up, c; int i; } Slice;      /* slice i holds while need0 < need <= up; c = c[i] */
static void find(double need, F s, F c, int n, Slice *q) {
    int i = q->i;
    while (i > 0 && need + c[i - 1] <= (double)i * s[i]) i--;
    while (i < n - 1 && need + c[i] > (double)(i + 1) * s[i + 1]) i++;
    q->i = i; q->c = c[i]; q->need0 = i ? i * s[i] - c[i - 1] : -1; q->up = i < n - 1 ? (i + 1) * s[i + 1] - c[i] : 1e30f;
}
static inline double level(double v, F s, F c, int n, Slice *q, double *wet) {
    double need = v * n; if (need <= q->need0 || need > q->up) find(need, s, c, n, q);
    *wet = (q->i + 1.) / n; return (need + q->c) / (q->i + 1);
}

/* Against ripples the old flow is mixed a little with its two neighbours along its own direction (de Almeida et al. 2012), but only on open ground, where both carry a like flow. This is what it is mixed with. */
static inline double beside(double q, double a, double b) { double s = q * q, u = a * q, v = b * q; return u > .1 * s && v > .1 * s ? .5 * (a + b) : q; }

/* cube root good to 1 part in 100 000, in a form the compiler can do eight at a time */
static inline float third(float h) { union { float f; unsigned i; } u = {h}; u.i = 709921077u + u.i / 3; float y = u.f; y = (2 * y + h / (y * y)) * (1.f / 3); y = (2 * y + h / (y * y)) * (1.f / 3); return y; }

/* `fast` holds the waves and the water itself (1.67 times its speed, on the strips that are wet) under so many m/s; below 5 a river that crosses the grid is braked (tests/test_long_river.py).
   New flow over one row of edges, from the old flow Q and what it is mixed with (M), the levels ea and eb, the crest heights z above `low`, and the wet share w of the drier square. -> fastest signal, m/s */
static double edges(I n, const double *restrict Q, const double *restrict M, const double *restrict ea, const double *restrict eb, const double *restrict low, F z, F ra, F rb, const double *restrict wa, const double *restrict wb, double *restrict out, float *restrict A_, float *restrict K_, float *restrict n_, int k, double res, double dx, double dt, double fast) {
    double m = 0;
    for (I x = 0; x < n; x++) {
        float top = hi(ea[x], eb[x]) - low[x], a = 0, b = 0, c = 0; F q = z + x * k;
        if (top > 1e-4f) {
#pragma omp simd reduction(+ : a, b, c)
            for (int i = 0; i < k; i++) { float h = top - q[i]; h = h > 1e-4f ? h : 0; float y = third(h + 1e-12f); a += h; b += h * y * y; c += h > 0 ? 1.f : 0.f; }
        }
        A_[x] = a; K_[x] = b; n_[x] = c;
    }
#pragma omp simd reduction(max : m)
    for (I x = 0; x < n; x++) {
        double on = A_[x] > 0, A = A_[x] * res + 1e-30, K = K_[x] * res / (.5 * (ra[x] + rb[x])) + 1e-30, h = A / (k * res), w = hi(lo(wa[x], wb[x]), .15), wave2 = G * h / w, g = G * lo(1, fast * fast / wave2);
        /* How much of it is mixed in: the share of a square the water crosses in the step (Sridharan et al. 2021), so that many short steps brake a river no more than a few long ones; and a fifth where thin water runs down steep ground, which ripples otherwise (rules/rivers.md) */
        double r = lo(1, fabs(eb[x] - ea[x]) / h), o = Q[x] + (r * .2 + (1 - r) * lo(dt / dx * lo(fabs(Q[x]) / A, sqrt(G * h)), .5)) * (M[x] - Q[x]);
        double q = (o - g * A * dt * (eb[x] - ea[x]) / dx) / (1 + g * A * dt * fabs(o) / (K * K)), lim = A * sqrt(G * h); q = lo(hi(q, -lim), lim);
        double wet = n_[x] / k, s = 1.67 * fabs(q) / A * wet / w, v = 1.67 * fabs(q) / A * wet / hi(w, wet); q *= v > fast ? fast / v : 1; s = lo(s, fast); q *= on; out[x] = q; m = hi(m, on * hi(lo(sqrt(wave2), fast), s));      /* s sets the step, v holds the water */
    }
    return m;
}

/* s, c: [ny*nx*n] heights above the lowest and their running sum; base: the lowest height; zx, zy [ny*nx*k]: crest heights to the next square east and north, above
   the lowest crest bx, by.
   from, to [ny]: first and last land square of a row. by_hour: m3 taken by the sinks in each hour, each sink times its share in counts.
   flow: the most each square hands on, mean of its highest hour, m3/s.
   htop, hflow, hx, hy [hour, ny, nx], or all NULL: the same hour by hour: highest level, what the square hands on, and what crosses its east and its north side (m3/s, mean of the hour). -> steps */
I run(I ny, I nx, I n, I k, F s, F c, const double *restrict base, const double *restrict bx, const double *restrict by, F zx, F zy, F rough, const int *from, const int *to, double *restrict V, double *restrict top, double *restrict taken,
      I hours_rain, F rain, F sink, I np, const I *pa, const I *pb, I cap_hours, const double *cap, double *carried, double hours, double res, double cfl, double fast, I open_edge, F counts, double *by_hour, double *flow, double *gone, float *htop, float *hflow, float *hx, float *hy) {
    I N = ny * nx, steps = 0; double dx = k * res, area = dx * dx, t = 0, T = hours * 3600, out = 0, m = .45, wait = 0;
    double *Qx = calloc(N, 8), *Qy = calloc(N, 8), *Ox = calloc(N, 8), *Oy = calloc(N, 8), *E = calloc(N, 8), *W = calloc(N, 8), *S = malloc(N * 8), *K = calloc(N, 8); Slice *at = calloc(N, sizeof(Slice));
#pragma omp parallel for schedule(dynamic, 8)
    for (I y = 0; y < ny; y++) for (I x = 0; x < nx; x++) { I i = y * nx + x; S[i] = 1; E[i] = base[i]; W[i] = 1. / n; at[i].up = -1; if (base[i] < 9000) E[i] += level(V[i], s + i * n, c + i * n, n, at + i, W + i); }
    int nt = lo(omp_get_max_threads(), 1 + N / 4000);      /* small grids: many threads only wait for each other */
    while (t < T) {
        I hr = (I)(t / 3600); hr = hr < hours_rain - 1 ? hr : hours_rain - 1; F R = rain + hr * N; float *ht = htop ? htop + hr * N : 0, *gx = htop ? hx + hr * N : 0, *gy = htop ? hy + hr * N : 0;
        double dt = lo(cfl * dx / m, lo(T - t, ((I)(t / 3600) + 1) * 3600. - t + 1e-6)), mm = .45, went = 0, sunk = 0; steps++;
        { double *a = Ox; Ox = Qx; Qx = a; a = Oy; Oy = Qy; Qy = a; }
#pragma omp parallel num_threads(nt)
        {
            double B[nx]; float f1[nx], f2[nx], f3[nx];
#pragma omp for schedule(dynamic, 8) reduction(max : mm)
            for (I y = 0; y < ny; y++) {
                I a = from[y] - 1 > 0 ? from[y] - 1 : 0, e = to[y] + 1, i = y * nx, nb = e - a; if (nb <= 0) continue;
                I ex = e < nx - 1 ? e : nx - 1;
                for (I x = a; x < ex; x++) B[x] = beside(Ox[i + x], Ox[x ? i + x - 1 : i], Ox[x < nx - 2 ? i + x + 1 : i + x]);
                if (ex > a) mm = hi(mm, edges(ex - a, Ox + i + a, B + a, E + i + a, E + i + a + 1, bx + i + a, zx + (i + a) * k, rough + i + a, rough + i + a + 1, W + i + a, W + i + a + 1, Qx + i + a, f1, f2, f3, k, res, dx, dt, fast));
                if (y == ny - 1) continue;
                I u = y ? nx : 0, d = y < ny - 2 ? nx : 0; for (I x = a; x < e; x++) B[x] = beside(Oy[i + x], Oy[i + x - u], Oy[i + x + d]);
                mm = hi(mm, edges(nb, Oy + i + a, B + a, E + i + a, E + i + a + nx, by + i + a, zy + (i + a) * k, rough + i + a, rough + i + a + nx, W + i + a, W + i + a + nx, Qy + i + a, f1, f2, f3, k, res, dx, dt, fast));
            }
#pragma omp for schedule(dynamic, 8)
            for (I y = 0; y < ny; y++) for (I x = from[y]; x <= to[y]; x++) {      /* no square may give more than it holds */
                I i = y * nx + x; double o = hi(Qx[i], 0) + hi(Qy[i], 0) - (x ? lo(Qx[i - 1], 0) : 0) - (y ? lo(Qy[i - nx], 0) : 0); S[i] = o > 0 ? lo(1, V[i] * area / (o * dt)) : 1;
            }
#pragma omp for schedule(dynamic, 8)
            for (I y = 0; y < ny; y++) for (I x = from[y] - 1 > 0 ? from[y] - 1 : 0; x <= to[y]; x++) { I i = y * nx + x; if (x < nx - 1) Qx[i] *= Qx[i] > 0 ? S[i] : S[i + 1]; if (y < ny - 1) Qy[i] *= Qy[i] > 0 ? S[i] : S[i + nx]; }
#pragma omp for schedule(dynamic, 8) reduction(+ : went, sunk)
            for (I y = 0; y < ny; y++) for (I x = from[y]; x <= to[y]; x++) {
                I i = y * nx + x; if (base[i] > 9000) continue;
                K[i] += (hi(Qx[i], 0) + hi(Qy[i], 0) - (x ? lo(Qx[i - 1], 0) : 0) - (y ? lo(Qy[i - nx], 0) : 0)) * dt;      /* what this square hands on in this hour */
                double d = -Qx[i] - Qy[i] + (x ? Qx[i - 1] : 0) + (y ? Qy[i - nx] : 0), v = hi(V[i] + d * dt / area, 0) + R[i] * dt / 3.6e6;
                if (sink[i] > 0) { double u = lo(v, sink[i] * dt / 3.6e6); v -= u; taken[i] += u; sunk += u * area * counts[i]; }
                if (open_edge && (x == 0 || y == 0 || x == nx - 1 || y == ny - 1)) { double h = level(v, s + i * n, c + i * n, n, at + i, W + i), u = lo(v, v * sqrt(G * hi(h, 0)) * .5 * dt / dx); v -= u; went += u * area; }
                V[i] = v; E[i] = base[i] + level(v, s + i * n, c + i * n, n, at + i, W + i); if (E[i] > top[i] && v > 1e-5) top[i] = E[i];
                if (sink[i] >= 1e6) W[i] = 1;      /* the way out of the basin is always empty; that must not slow the river that reaches it */
                if (ht) { if (v > 1e-5 && E[i] > ht[i]) ht[i] = E[i]; gx[i] += Qx[i] * dt / 3600; gy[i] += Qy[i] * dt / 3600; }
            }
        }
        wait += dt;
        if (np && (wait >= 20 || t + dt >= T || (I)((t + dt) / 3600) > hr)) {      /* pipes, every 20 s: water goes in at one square and comes out at another, while the water there stands lower */
            const double *cp = cap + (cap_hours > 1 ? (hr < cap_hours ? hr : cap_hours - 1) * np : 0);
            for (I p = 0; p < np; p++) {
                I a = pa[p], b = pb[p]; if (V[a] <= 1e-5 || cp[p] <= 0 || E[a] <= E[b]) continue;
                double u = lo(V[a], cp[p] * wait / area); V[a] -= u; V[b] += u; carried[p] += u * area; E[a] = base[a] + level(V[a], s + a * n, c + a * n, n, at + a, W + a); E[b] = base[b] + level(V[b], s + b * n, c + b * n, n, at + b, W + b);
            }
            wait = 0;
        }
        m = mm; out += went; t += dt; by_hour[hr] += sunk;
        if ((I)(t / 3600) > hr || t >= T) for (I i = 0; i < N; i++) { flow[i] = hi(flow[i], K[i] / 3600); if (htop) hflow[hr * N + i] = K[i] / 3600; K[i] = 0; }
    }
    *gone = out; free(Qx); free(Qy); free(Ox); free(Oy); free(E); free(W); free(S); free(K); free(at); return steps;
}
