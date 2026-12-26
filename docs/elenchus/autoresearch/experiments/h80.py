#!/usr/bin/env python3
"""H80 (round 6): zeros of Z_3 (A2^12) to the right of Re s = 12. Rigorous part only.
Integer interval arithmetic with outward rounding (round6_lib). One process, one JSON line.
"controls_failed" counts the perturbed statements / perturbed runs that FAIL, as they must.
No floating-point scan is done here; the exploration is a separate, labelled program.

Z_3(s) = K zeta(s) zeta(s-11) - c L(Delta, s), K = 65520/691, c = 15768/691, kappa = c/K = 219/910.
Write w = s - 11. For Re s > 12, Z_3(s) = 0 iff zeta(w) = kappa L(Delta, s)/zeta(s).

Part A (all heights): no zero with Re s >= 12.2.
  For Re w = x > 1: |zeta(w)| >= zeta(2x)/zeta(x) = prod_p (1 + p^-x)^-1, increasing in x.
  For Re s = y >= 12.2: |zeta(s)| >= 1/zeta(y) >= 1/zeta(12.2), |L(Delta, s)| <= A(y) <= A(12.2),
  A(y) = sum |tau(n)| n^-y (partial sum to NL plus Hecke's tail (6/5) NL^(7-y)/(y-7)).
  So a zero needs zeta(2.4)/zeta(1.2) <= kappa zeta(12.2) A(12.2); the script certifies the opposite inequality.

Part B (|Im s| <= 1000): no zero with 12.001 <= Re s <= 12.2.
  (B1) |L(Delta, s)/zeta(s) - 1| <= d := A(12) zeta(12) - 1 for Re s >= 12 (Dirichlet series of L/zeta,
       coefficients tau * mu, bounded by |tau| * 1). So a zero needs |zeta(w) - kappa| <= kappa d =: eps0.
  (B2) zeta(w) on the strip 1.001 <= Re w <= 1.2 by Euler-Maclaurin (E4) with N = 800, M = 3:
         zeta(w) = D(w) + N^-w (1/2 + N/(w-1)) + [terms k = 1, 2, 3 and remainder: bounded, not evaluated],
       D(w) = sum_{n<N} n^-w. On the box of centre c = 1.1005 + i t_c and half-sides 0.0995, 1/4
       (so |w - c| <= r = 0.27), D is replaced by its Taylor polynomial of degree m = 18 at c,
         a_j = sum_n n^-c (-log n)^j / j!,   |D(w) - sum_{j<=m} a_j (w-c)^j| <= sum_n n^(-Re c + r) (r log n)^(m+1)/(m+1)!.
       The a_j of the 2000 centres t_c = 1/4, 3/4, ... are computed with integer midpoints: the phases
       n^(-i t_c) by repeated multiplication with exp(-i log(n)/2), with the proved error bound
         e_{k+1} <= e_k (1 + e_r) + e_r + eta   (e_r: error of the rotation, eta: rounding),
       and the sums over n exactly (Kronecker packing) before one rounding. The total error of the a_j is
       added to the exclusion radius. At one centre the a_j are recomputed directly, with intervals, and
       must agree; at the last centre the phases are recomputed directly and must agree.
  (B3) On a sub-box Z the polynomial p is enclosed by the mean-value form p(z0) + p'(Z)(Z - z0)
       (complex rectangles), the term N^-w (1/2 + N/(w-1)) by direct interval evaluation; the sub-box is
       excluded when the distance from 0 to the rectangle enclosing zeta(w) - kappa exceeds
       eps0 + Taylor remainder + coefficient error + bound of the Euler-Maclaurin terms. Otherwise it is bisected.
  (B4) The box next to the pole, [1.001, 1.2] x [0, 1/2] (iteration 2, see below): by (E4) with N = 1, M = 1,
       zeta(w) = 1/(w-1) + 1/2 + w/12 + R, |R| <= |w| |w+1| / (12 (Re w + 1)), so on this box
       |zeta(w) - kappa| >= 1/|w-1| - 1/2 - |w|/12 - |w||w+1|/(12 (Re w + 1)) - kappa, with |w-1|^2 <= 0.2^2 + 0.5^2,
       |w| <= 13/10, |w+1| <= 23/10, Re w + 1 >= 2. Exact rationals.
  The lower half plane follows from Z_3(conj s) = conj Z_3(s).

Iterations. Iteration 1 (first run, kept in results/H80.json) used (B3) on every box and certified 1999 of the
2000 boxes: the sub-box [1.001, 1.0072] x [0, 0.0039] at the pole w = 1 could not be excluded at the maximal
depth, because the rectangle enclosure of 1/(w-1) is too wide there. That is a design error of the covering,
not a doubt about the statement (|zeta| is of order 1/|w-1| >= 1.8 on that box). Iteration 2 treats that one box
by (B4) and changes nothing else.

Controls (must fail): the same exclusion with kappa_2 = 674/1365 (A1^24) on a box around the zero certified in
Lean near 12.366224 + 14.008193 i, and on the box of the main strip that contains the zero near
12.100399 + 168.991008 i; and the argument of Part A at 12.05 instead of 12.2 (the inequality must fail: this
shows that the argument does not reach 12.05, it does not show a zero there).
"""
from __future__ import annotations

import sys
import time
from fractions import Fraction as F
from math import isqrt

from round5_lib import emit, tau_list
from round6_lib import (P, ONE, RI, UNIT, ZERO, bern_c, exp_iv, logn, pi_iv, zeta_and_deriv)


# ---------------------------------------------------------------------------------------------------------
# EXPLORATION (floating point, NOT evidence):  python3 h80.py --explore <work directory> [T] [step denominator]
# writes the C program below into the work directory, compiles it with gcc, validates the evaluator on the two
# zeros of A1^24 certified in Lean, then scans the line Re s = 12.2 (negative control, t <= 10000) and the line
# Re s = 12.001 (t <= T, default 100000, step 1/64). The output is printed as it is. The rigorous run (no
# argument) does not use any of this.
ZSCAN_C = r'''/* EXPLORATION ONLY: double-precision floating point. Nothing printed by this program is evidence.
 * Scan of u_h(t) = kappa_h rho(12 + x + it) / zeta(1 + x + it) on a vertical line Re w = sigma0 = 1 + x,
 * rho(s) = L(Delta, s)/zeta(s), kappa_2 = 674/1365 (A1^24), kappa_3 = 219/910 (A2^12).
 * Z_h(w + 11) = 0 with Re w > 1 iff u_h = 1. A zero to the right of the line makes g_h = 1 - u_h wind around 0
 * along the line, which needs |u_h| >= 1 somewhere, i.e. |zeta(sigma0 + it)| <= kappa_h |rho|.
 * zeta by Euler-Maclaurin, N = 0.35 t + 60 terms, 25 Bernoulli terms; the phases n^(-it) advance by rotation and
 * are recomputed from cos/sin every 256 steps.
 * usage: zscan mode ...   (see main) */
#include <complex.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MB 25
#define NR 64
static double ck[MB + 1];
static double tau[NR + 1];
static const double PI = 3.14159265358979323846;

static void init(void) {
    for (int k = 1; k <= MB; k++) {              /* c_k = B_2k/(2k)! = (-1)^(k+1) 2 zeta(2k)/(2 pi)^(2k) */
        double z = 0;
        if (k == 1) z = PI * PI / 6; else for (int n = 200000; n >= 1; n--) z += pow((double)n, -2.0 * k);
        ck[k] = ((k % 2) ? 2.0 : -2.0) * z / pow(2 * PI, 2.0 * k);
    }
    double p[NR + 1]; memset(p, 0, sizeof p); p[0] = 1;
    for (int k = 1; k <= NR; k++) for (int r = 0; r < 24; r++) for (int i = NR; i >= k; i--) p[i] -= p[i - k];
    for (int n = 1; n <= NR; n++) tau[n] = p[n - 1];
}

/* tail of Euler-Maclaurin: N^-w (1/2 + N/(w-1)) + sum_k c_k P_{2k-1}(w) N^(-w-2k+1) */
static double complex em_tail(double complex w, int N) {
    double complex Nw = cexp(-w * log((double)N));
    double complex s = Nw * (0.5 + N / (w - 1));
    double complex P = w;                         /* P_1 */
    double complex f = Nw / N;
    for (int k = 1; k <= MB; k++) {
        double complex term = ck[k] * P * f;
        s += term;
        if (cabs(term) < 1e-17 * cabs(s)) break;
        P *= (w + (2 * k - 1)) * (w + 2 * k);
        f /= (double)N * N;
    }
    return s;
}

static double complex zeta_pt(double complex w) {
    int N = (int)(fabs(cimag(w)) * 0.35) + 60;
    double complex s = 0;
    for (int n = N - 1; n >= 1; n--) s += cexp(-w * log((double)n));
    return s + em_tail(w, N);
}

static double complex rho(double complex s) {    /* L(Delta, s)/zeta(s), Re s >= 12 */
    double complex L = 0, z = 0;
    for (int n = NR; n >= 1; n--) { double complex e = cexp(-s * log((double)n)); L += tau[n] * e; z += e; }
    return L / z;
}

static double complex fh(double complex w, double kappa) { return zeta_pt(w) - kappa * rho(w + 11); }

static void newton(double complex w, double kappa, const char *label) {
    double complex f = 0;
    for (int it = 0; it < 60; it++) {
        f = fh(w, kappa);
        double complex d = (fh(w + 1e-6, kappa) - fh(w - 1e-6, kappa)) / 2e-6;
        double complex step = f / d;
        if (cabs(step) > 0.05) step *= 0.05 / cabs(step);
        w -= step;
        if (cabs(step) < 1e-13) break;
    }
    f = fh(w, kappa);
    printf("NEWTON %s root_s = %.12f + %.12f i  |zeta(w) - kappa rho| = %.3e\n", label, creal(w) + 11, cimag(w), cabs(f));
}

typedef struct { double kappa; double wind; double complex gprev; int have; int in_ev; double ev_t0, ev_tmax, ev_umax;
                 double min_g, min_g_t; long nev; long ncross; double complex uprev; } Trk;

static void scan(double sigma0, double T, int den, int nh, const double *kappas, const char *tag, int verbose) {
    double dt = 1.0 / den;
    long steps = (long)(T * den);
    int Nmax = (int)(T * 0.35) + 60 + 8;
    double *lg = malloc(sizeof(double) * Nmax), *cr = malloc(sizeof(double) * Nmax), *ci = malloc(sizeof(double) * Nmax);
    double *re = malloc(sizeof(double) * Nmax), *im = malloc(sizeof(double) * Nmax), *amp = malloc(sizeof(double) * Nmax);
    for (int n = 1; n < Nmax; n++) { lg[n] = log((double)n); cr[n] = cos(dt * lg[n]); ci[n] = -sin(dt * lg[n]); amp[n] = exp(-sigma0 * lg[n]); }
    Trk tr[4]; memset(tr, 0, sizeof tr);
    for (int h = 0; h < nh; h++) { tr[h].kappa = kappas[h]; tr[h].min_g = 1e9; }
    double minz = 1e9, minz_t = 0;
    int N = 0;
    for (long k = 1; k <= steps; k++) {           /* t = k dt, starting at dt (t = 0 is real: u is small) */
        double t = k * dt;
        if ((k - 1) % 256 == 0) {                 /* new block: N for the end of the block, phases from cos/sin */
            N = (int)((t + 256 * dt) * 0.35) + 60;
            for (int n = 1; n < N; n++) { double a = t * lg[n]; re[n] = amp[n] * cos(a); im[n] = -amp[n] * sin(a); }
        }
        double sr = 0, si = 0;
        for (int n = 1; n < N; n++) { double x = re[n], y = im[n]; sr += x; si += y; re[n] = x * cr[n] - y * ci[n]; im[n] = x * ci[n] + y * cr[n]; }
        double complex w = sigma0 + t * I;
        double complex z = (sr + si * I) + em_tail(w, N);
        double az = cabs(z);
        if (az < minz) { minz = az; minz_t = t; }
        double complex r = rho(w + 11);
        for (int h = 0; h < nh; h++) {
            Trk *q = &tr[h];
            double complex u = q->kappa * r / z, g = 1 - u;
            double au = cabs(u), ag = cabs(g);
            if (ag < q->min_g) { q->min_g = ag; q->min_g_t = t; }
            if (q->have) {
                q->wind += carg(g / q->gprev);
                if (creal(u) > 1 && creal(q->uprev) > 1 && (cimag(u) > 0) != (cimag(q->uprev) > 0)) {
                    q->ncross++;
                    if (verbose) printf("CROSS %s kappa=%.6f t=%.6f dir=%+d |u|=%.6f\n", tag, q->kappa, t, cimag(u) > 0 ? 1 : -1, au);
                }
            }
            if (au >= 1) {
                if (!q->in_ev) { q->in_ev = 1; q->ev_t0 = t; q->ev_umax = 0; q->nev++; }
                if (au > q->ev_umax) { q->ev_umax = au; q->ev_tmax = t; }
            } else if (q->in_ev) {
                q->in_ev = 0;
                if (verbose) printf("EVENT %s kappa=%.6f t in [%.6f, %.6f] max|u|=%.6f at t=%.6f winding_after=%.4f\n",
                                    tag, q->kappa, q->ev_t0, t, q->ev_umax, q->ev_tmax, q->wind / (2 * PI));
            }
            q->gprev = g; q->uprev = u; q->have = 1;
        }
    }
    printf("SCAN %s sigma0=%.6f T=%.1f step=1/%d min|zeta(sigma0+it)|=%.6f at t=%.6f\n", tag, sigma0, T, den, minz, minz_t);
    for (int h = 0; h < nh; h++)
        printf("SUMMARY %s kappa=%.9f events(|u|>=1)=%ld ray_crossings=%ld winding(1-u)/2pi=%.4f min|1-u|=%.6f at t=%.6f\n",
               tag, tr[h].kappa, tr[h].nev, tr[h].ncross, tr[h].wind / (2 * PI), tr[h].min_g, tr[h].min_g_t);
    free(lg); free(cr); free(ci); free(re); free(im); free(amp);
}

int main(int argc, char **argv) {
    init();
    const double k2 = 674.0 / 1365.0, k3 = 219.0 / 910.0;
    if (argc >= 2 && !strcmp(argv[1], "validate")) {
        double complex z;
        z = zeta_pt(2.0);                       printf("VALID zeta(2) - pi^2/6 = %.3e\n", creal(z) - PI * PI / 6);
        z = zeta_pt(-1.0);                      printf("VALID zeta(-1) + 1/12 = %.3e\n", creal(z) + 1.0 / 12);
        z = zeta_pt(0.5 + 14.134725141734693 * I); printf("VALID |zeta(1/2 + 14.134725141734693 i)| = %.3e\n", cabs(z));
        z = zeta_pt(0.5 + 9999.0 * I);          printf("VALID zeta(1/2 + 9999 i) = %.12f %+.12f i\n", creal(z), cimag(z));
        printf("VALID tau(2..7) = %.0f %.0f %.0f %.0f %.0f %.0f\n", tau[2], tau[3], tau[4], tau[5], tau[6], tau[7]);
        printf("VALID |f_2| at the certified zero 12.366224027679 + 14.008192766625 i = %.3e\n", cabs(fh(1.366224027679 + 14.008192766625 * I, k2)));
        printf("VALID |f_2| at the certified zero 12.100399082433666 + 168.991008299453984 i = %.3e\n", cabs(fh(1.100399082433666 + 168.991008299453984 * I, k2)));
        newton(1.36 + 14.0 * I, k2, "A1^24 from 12.36+14.0i");
        newton(1.10 + 169.0 * I, k2, "A1^24 from 12.10+169.0i");
        return 0;
    }
    if (argc >= 5 && !strcmp(argv[1], "time")) {  /* timing only: prints nothing about the functions */
        double sigma0 = atof(argv[2]), T = atof(argv[3]); int den = atoi(argv[4]);
        double dt = 1.0 / den; int N = (int)(T * 0.35) + 60; double *re = calloc(N, 8), *im = calloc(N, 8), *cr = calloc(N, 8), *ci = calloc(N, 8);
        for (int n = 1; n < N; n++) { cr[n] = cos(dt * log(n)); ci[n] = -sin(dt * log(n)); re[n] = 1; }
        double s = 0; (void)sigma0;
        for (int k = 0; k < 2000; k++) { for (int n = 1; n < N; n++) s += re[n] + im[n];
            for (int n = 1; n < N; n++) { double x = re[n], y = im[n]; re[n] = x * cr[n] - y * ci[n]; im[n] = x * ci[n] + y * cr[n]; } }
        printf("TIME 2000 steps at N=%d done (%g)\n", N, s * 0);
        return 0;
    }
    if (argc >= 6 && !strcmp(argv[1], "scan")) {
        double sigma0 = atof(argv[2]), T = atof(argv[3]); int den = atoi(argv[4]); int verbose = atoi(argv[5]);
        double ks[2] = {k2, k3};
        scan(sigma0, T, den, 2, ks, "line", verbose);
        return 0;
    }
    if (argc >= 5 && !strcmp(argv[1], "newton")) { newton(atof(argv[2]) - 11 + atof(argv[3]) * I, atoi(argv[4]) == 2 ? k2 : k3, "requested"); return 0; }
    fprintf(stderr, "usage: zscan validate | time sigma0 T den | scan sigma0 T den verbose | newton re_s im_s h\n");
    return 2;
}
'''

if "--explore" in sys.argv:
    import os
    import subprocess
    _i = sys.argv.index("--explore")
    _wd = sys.argv[_i + 1]
    _T = sys.argv[_i + 2] if len(sys.argv) > _i + 2 else "100000"
    _den = sys.argv[_i + 3] if len(sys.argv) > _i + 3 else "64"
    os.makedirs(_wd, exist_ok=True)
    with open(os.path.join(_wd, "zscan.c"), "w") as _f:
        _f.write(ZSCAN_C)
    subprocess.run(["gcc", "-O3", "-march=native", "-o", "zscan", "zscan.c", "-lm"], cwd=_wd, check=True)
    print("EXPLORATION ONLY (double precision); nothing below is evidence.", flush=True)
    for _args in (["validate"], ["scan", "1.2", "10000", _den, "1"], ["scan", "1.001", _T, _den, "1"]):
        subprocess.run([os.path.join(_wd, "zscan")] + _args, check=True)
    sys.exit(0)

T0 = time.time()
BUDGET = 240.0
K = F(65520, 691)
KAPPA3 = F(219, 910)
KAPPA2 = F(674, 1365)
NL = 300
N = 800
MT = 18                      # Taylor degree
MEM = 3                      # Euler-Maclaurin terms (bounded, not evaluated)
DT = F(1, 2)
TMAX = 1000
RBOX = F(27, 100)
POINT = [(8, 12)]
MAXDEPTH = 12


class CI:
    """Complex rectangle re + i im, re and im real intervals."""
    __slots__ = ("re", "im")

    def __init__(self, re: RI, im: RI):
        self.re = re
        self.im = im

    def __add__(self, o):
        return CI(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return CI(self.re - o.re, self.im - o.im)

    def __mul__(self, o):
        if isinstance(o, int):
            return CI(self.re * o, self.im * o)
        return CI(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def inv(self):
        den = sq(self.re) + sq(self.im)
        assert den.lo > 0
        d = den.inv()
        return CI(self.re * d, -(self.im * d))


def sq(x: RI) -> RI:
    a, b = abs(x.lo), abs(x.hi)
    lo = 0 if x.lo <= 0 <= x.hi else (min(a, b) ** 2) >> P
    return RI(lo, -((-(max(a, b) ** 2)) >> P))


def cos_sin(x: RI):
    """Enclosures of cos and sin over x: Taylor at the midpoint after reduction modulo 2 pi (alternating
    series, 45 pairs of terms, |y| <= 4, remainder below one unit), widened by the radius (|cos'|, |sin'| <= 1)."""
    tp = pi_iv() * 2
    mid = (x.lo + x.hi) >> 1
    k = (2 * mid + tp.lo) // (2 * tp.lo)
    y = x - tp * k
    rad = (y.hi - y.lo + 1) // 2
    ym = y.mid()
    assert abs(ym.lo) < (4 << P)
    y2 = ym * ym
    c = UNIT
    s = ym
    tc = UNIT
    ts = ym
    for j in range(1, 46):
        tc = -((tc * y2) / ((2 * j - 1) * (2 * j)))
        ts = -((ts * y2) / ((2 * j) * (2 * j + 1)))
        c = c + tc
        s = s + ts
    pad = RI(-rad - 2, rad + 2)
    c = c + pad
    s = s + pad
    return RI(max(c.lo, -ONE), min(c.hi, ONE)), RI(max(s.lo, -ONE), min(s.hi, ONE))


def unpack(total: int, cnt: int, B: int) -> list:
    out = []
    half = 1 << (B - 1)
    mask = (1 << B) - 1
    for _ in range(cnt):
        v = ((total + half) & mask) - half
        out.append(v)
        total = (total - v) >> B
    assert total == 0
    return out


LN = [None, ZERO] + [logn(n) for n in range(2, N + 1)]
LOGN = LN[N]
FACT = [1]
for _j in range(1, MT + 2):
    FACT.append(FACT[-1] * _j)


class Strip:
    """Data for boxes [slo, shi] x [t_c - 1/4, t_c + 1/4] in the w-plane."""

    def __init__(self, slo: F, shi: F):
        self.slo, self.shi = slo, shi
        self.sc = (slo + shi) / 2
        hs = (shi - slo) / 2
        assert hs * hs + (DT / 2) ** 2 <= RBOX * RBOX and slo > 1
        sc = RI.of(self.sc)
        self.lam = [None]                    # lam[n][j]: RI, n^-sc (-log n)^j / j!
        tm = ZERO
        r = RI.of(RBOX)
        for n in range(1, N):
            ln = LN[n]
            base = exp_iv(-(sc * ln))
            row = [base]
            for j in range(1, MT + 1):
                row.append(-(row[-1] * ln) / j)
            self.lam.append(row)
            x = r * ln
            xp = UNIT
            for _ in range(MT + 1):
                xp = xp * x
            tm = tm + exp_iv(-((sc - r) * ln)) * xp / FACT[MT + 1]
        self.taylor_rem = tm.hi              # scale 2^P, upper bound
        self.Nsig = exp_iv(-(RI.of(slo) * LOGN))          # N^-slo

    def em_bound(self, tc: F) -> int:
        """Upper bound (scale 2^P) of sum_{k=1}^{MEM} |c_k P_{2k-1}(w)| N^(-Re w - 2k + 1) + |R| on the box."""
        wabs = tc + DT / 2 + self.shi
        c = bern_c(MEM)
        tot = F(0)
        prod = F(1)
        for j in range(1, 2 * MEM + 1):
            prod *= wabs + (j - 1)
            if j % 2 == 1:
                k = (j + 1) // 2
                tot += abs(c[k]) * prod * F(1, N) ** (2 * k - 1)
        a1 = self.slo + 2 * MEM - 1
        tot += abs(c[MEM]) * prod * F(1, N) ** (2 * MEM - 1) / a1
        return (self.Nsig * RI.of(tot)).hi

    def coeffs_direct(self, tc: F) -> list:
        """a_j at the centre sc + i tc as complex rectangles, all in interval arithmetic (slow path)."""
        acc = [CI(ZERO, ZERO) for _ in range(MT + 1)]
        t = RI.of(tc)
        for n in range(1, N):
            c, s = cos_sin(t * LN[n])
            om = CI(c, -s)
            row = self.lam[n]
            for j in range(MT + 1):
                acc[j] = acc[j] + CI(om.re * row[j], om.im * row[j])
        return acc

    def excluded(self, a: list, tc: F, kappa: F, eps: int, s1: F, s2: F, t1: F, t2: F):
        """True when zeta(w) - kappa is at distance > eps/2^P from 0 on the sub-box [s1, s2] x [t1, t2].
        a: Taylor coefficients (complex rectangles) at the centre sc + i tc. Returns (bool, lower bound of distance - eps)."""
        Z = CI(RI.span(s1 - self.sc, s2 - self.sc), RI.span(t1 - tc, t2 - tc))
        z0 = CI(RI.of((s1 + s2) / 2 - self.sc), RI.of((t1 + t2) / 2 - tc))
        p = a[MT]
        dp = a[MT] * MT
        for j in range(MT - 1, -1, -1):
            p = p * z0 + a[j]
            if j >= 1:
                dp = dp * Z + a[j] * j
        encl = p + dp * (Z - z0)
        Wre, Wim = RI.span(s1, s2), RI.span(t1, t2)
        mag = exp_iv(-(Wre * LOGN))
        c, s = cos_sin(Wim * LOGN)
        Nw = CI(mag * c, -(mag * s))                          # N^-w
        q = CI(Wre - 1, Wim).inv() * N + CI(RI.of(F(1, 2)), ZERO)
        tot = encl + Nw * q
        re = tot.re - RI.of(kappa)
        im = tot.im
        mr = re.lo if re.lo > 0 else (-re.hi if re.hi < 0 else 0)
        mi = im.lo if im.lo > 0 else (-im.hi if im.hi < 0 else 0)
        d2 = mr * mr + mi * mi
        return d2 > eps * eps, isqrt(d2) - eps

    def certify_box(self, a: list, tc: F, kappa: F, eps: int, stats: dict) -> bool:
        stack = [(self.slo, self.shi, tc - DT / 2, tc + DT / 2, 0)]
        while stack:
            s1, s2, t1, t2, d = stack.pop()
            okb, margin = self.excluded(a, tc, kappa, eps, s1, s2, t1, t2)
            stats["evals"] += 1
            if okb:
                stats["leaves"] += 1
                if stats["min_margin"] is None or margin < stats["min_margin"][0]:
                    stats["min_margin"] = (margin, float((s1 + s2) / 2), float((t1 + t2) / 2))
                continue
            if d >= MAXDEPTH:
                stats["fail"] = [float(s1), float(s2), float(t1), float(t2)]
                return False
            if (s2 - s1) >= (t2 - t1):
                m = (s1 + s2) / 2
                stack.append((s1, m, t1, t2, d + 1))
                stack.append((m, s2, t1, t2, d + 1))
            else:
                m = (t1 + t2) / 2
                stack.append((s1, s2, t1, m, d + 1))
                stack.append((s1, s2, m, t2, d + 1))
        return True


# ------------------------------------------------------------------ Part A and constants
tau = tau_list(NL)
hecke_ok = all(5 * abs(tau[n]) <= 6 * n ** 6 for n in range(1, NL + 1))


def A_bound(y: F) -> RI:
    """Upper enclosure of sum |tau(n)| n^-y, y > 7."""
    yy = RI.of(y)
    s = ZERO
    for n in range(1, NL + 1):
        s = s + exp_iv(-(yy * logn(n))) * abs(tau[n])
    tail = exp_iv(-((yy - 7) * logn(NL))) * RI.of(F(6, 5) / (y - 7))
    return s + RI(0, tail.hi)


def zeta_real(x: F) -> RI:
    return zeta_and_deriv(RI.of(x), POINT)[0]


def partA(x: F):
    """Certified?  zeta(2x)/zeta(x) > kappa zeta(11+x) A(11+x)."""
    lhs = zeta_real(2 * x) / zeta_real(x)
    rhs = zeta_real(11 + x) * A_bound(11 + x) * RI.of(KAPPA3)
    return lhs.gt(rhs), lhs, rhs


A_ok, A_lhs, A_rhs = partA(F(6, 5))
A05_ok, A05_lhs, A05_rhs = partA(F(21, 20))
dlt = A_bound(F(12)) * zeta_real(F(12)) - 1                      # d of (B1)
eps0_3 = (dlt * RI.of(KAPPA3)).hi
eps0_2 = (dlt * RI.of(KAPPA2)).hi

# ------------------------------------------------------------------ Part B: main strip
main = Strip(F(1001, 1000), F(6, 5))
B = 2 * P + 24
LAMMID = [None]
rho_lam = 0
S_abs = [0] * (MT + 1)
for n in range(1, N):
    row = main.lam[n]
    mids = []
    for j in range(MT + 1):
        m = (row[j].lo + row[j].hi) >> 1
        mids.append(m)
        rho_lam = max(rho_lam, row[j].hi - m, m - row[j].lo)
        S_abs[j] += max(abs(row[j].lo), abs(row[j].hi))
    LAMMID.append(sum(v << (j * B) for j, v in enumerate(mids)))

# rotations exp(-i DT log n) and starting phases exp(-i (DT/2) log n): midpoints and error radii
rr, ri, wr, wi = [0], [0], [0], [0]
e_r = 0
e_0 = 0
for n in range(1, N):
    c, s = cos_sin(RI.of(DT) * LN[n])
    rr.append((c.lo + c.hi) >> 1)
    ri.append(-((s.lo + s.hi) >> 1))
    e_r = max(e_r, 2 * (max(c.hi - c.lo, s.hi - s.lo) + 1))
    c, s = cos_sin(RI.of(DT / 2) * LN[n])
    wr.append((c.lo + c.hi) >> 1)
    wi.append(-((s.lo + s.hi) >> 1))
    e_0 = max(e_0, 2 * (max(c.hi - c.lo, s.hi - s.lo) + 1))
NCEN = int(TMAX / DT)
E_OM = e_0 + 2 * (NCEN + 1) * (e_r + 2)          # bound of every phase error up to the last centre
assert E_OM < (1 << (P - 80))
ERR = [((S_abs[j] * E_OM) >> P) + 2 * N * (rho_lam + 1) + 4 for j in range(MT + 1)]
coef_err = max(ERR) * 2                           # sum_j err_j r^j <= max err / (1 - r) <= 2 max err
RNG = range(1, N)

def pole_box_ok(eps: int):
    """(B4): certified lower bound of |zeta(w) - kappa| - eps on [1.001, 1.2] x [0, 1/2]; exact rationals."""
    d2max = F(1, 5) ** 2 + F(1, 2) ** 2                      # |w - 1|^2 <= this (Re w - 1 <= 0.199 < 1/5)
    wabs, w1abs, re1 = F(13, 10), F(23, 10), F(2)            # |w| <= sqrt(1.2^2 + 0.5^2) = 1.3, |w+1| <= sqrt(2.2^2 + 0.5^2) < 2.3
    assert F(6, 5) ** 2 + F(1, 2) ** 2 <= wabs ** 2 and F(11, 5) ** 2 + F(1, 2) ** 2 <= w1abs ** 2
    rest = F(1, 2) + wabs / 12 + wabs * w1abs / (12 * re1) + KAPPA3 + F(eps + 1, ONE)
    return rest > 0 and rest * rest * d2max < 1, rest          # 1/|w-1| > rest


stats = {"evals": 0, "leaves": 0, "min_margin": None, "fail": None}
certified_centres = 0
pole_info = None
uncertified = []
cross = {}
stopped = None
ctrl_coeffs_169 = None
for kc in range(NCEN):
    tc = DT / 2 + kc * DT
    tot_r = 0
    tot_i = 0
    for n in RNG:
        L = LAMMID[n]
        tot_r += L * wr[n]
        tot_i += L * wi[n]
    ar = unpack(tot_r, MT + 1, B)
    ai = unpack(tot_i, MT + 1, B)
    a = [CI(RI(ar[j] >> P, (ar[j] >> P) + 1), RI(ai[j] >> P, (ai[j] >> P) + 1)) for j in range(MT + 1)]
    eps = eps0_3 + main.taylor_rem + coef_err + main.em_bound(tc)
    if kc == 337:                                 # box [168.5, 169.0]: cross-check and control data
        direct = main.coeffs_direct(tc)
        agree = all(direct[j].re.lo - ERR[j] <= (ar[j] >> P) <= direct[j].re.hi + ERR[j]
                    and direct[j].im.lo - ERR[j] <= (ai[j] >> P) <= direct[j].im.hi + ERR[j] for j in range(MT + 1))
        cross["coefficients at t_c = 168.75: fast path inside the direct interval enclosures"] = agree
        ctrl_coeffs_169 = (direct, tc, eps - eps0_3 + eps0_2)
    st = {"evals": 0, "leaves": 0, "min_margin": stats["min_margin"], "fail": None}
    if kc == 0:
        okp0, rest0 = pole_box_ok(eps)
        pole_info = [okp0, float(rest0), float(1 / (F(1, 5) ** 2 + F(1, 2) ** 2)) ** 0.5]
        st["leaves"] = 1 if okp0 else 0
        st["evals"] = 1
        if okp0:
            certified_centres += 1
        else:
            uncertified.append([0.0, 0.5, None])
    elif main.certify_box(a, tc, KAPPA3, eps, st):
        certified_centres += 1
    else:
        uncertified.append([float(tc - DT / 2), float(tc + DT / 2), st["fail"]])
    stats["evals"] += st["evals"]
    stats["leaves"] += st["leaves"]
    stats["min_margin"] = st["min_margin"]
    if kc == NCEN - 1:                            # re-anchor check of the phases at the last centre
        okp = True
        for n in (2, 3, 5, 7, 101, 499, 799):
            c, s = cos_sin(RI.of(tc) * LN[n])
            okp = okp and c.lo - E_OM <= wr[n] <= c.hi + E_OM and -s.hi - E_OM <= wi[n] <= -s.lo + E_OM
        cross["phases at the last centre: recurrence inside the direct enclosures (n = 2, 3, 5, 7, 101, 499, 799)"] = okp
    nwr = [0] * N
    nwi = [0] * N
    for n in RNG:
        x, y, u, v = wr[n], wi[n], rr[n], ri[n]
        nwr[n] = (x * u - y * v) >> P
        nwi[n] = (x * v + y * u) >> P
    wr, wi = nwr, nwi
    if time.time() - T0 > BUDGET and kc < NCEN - 1:
        stopped = float(tc + DT / 2)
        break

height_done = stopped if stopped is not None else float(TMAX)
B_ok = (stopped is None) and not uncertified and certified_centres == NCEN

# self-check on the real axis: the box machinery must reproduce zeta(11/10)
a0 = main.coeffs_direct(DT / 2)
h = F(1, 1 << 20)
Zs = (F(11, 10), F(11, 10) + h, F(0), h)
Zc = CI(RI.span(Zs[0] - main.sc, Zs[1] - main.sc), RI.span(Zs[2] - DT / 2, Zs[3] - DT / 2))
pz = a0[MT]
for j in range(MT - 1, -1, -1):
    pz = pz * Zc + a0[j]
Wre, Wim = RI.span(Zs[0], Zs[1]), RI.span(Zs[2], Zs[3])
mg = exp_iv(-(Wre * LOGN))
cc, ss = cos_sin(Wim * LOGN)
zbox = pz + CI(mg * cc, -(mg * ss)) * (CI(Wre - 1, Wim).inv() * N + CI(RI.of(F(1, 2)), ZERO))
slack = main.taylor_rem + main.em_bound(DT / 2)
z11 = zeta_real(F(11, 10))
cross["zeta(11/10) from the real evaluator inside the box enclosure near 11/10 + 0 i"] = (
    zbox.re.lo - slack <= z11.hi and z11.lo <= zbox.re.hi + slack and zbox.im.lo - slack <= 0 <= zbox.im.hi + slack)
cross_ok = all(cross.values()) and len(cross) == (3 if stopped is None else len(cross))

# ------------------------------------------------------------------ controls
ctl = {}
c_stats = {}
# (1) A1^24 on [1.3, 1.45] x [13.75, 14.25], which contains the zero near 12.366224 + 14.008193 i
s14 = Strip(F(13, 10), F(29, 20))
a14 = s14.coeffs_direct(F(14))
st1 = {"evals": 0, "leaves": 0, "min_margin": None, "fail": None}
eps14 = eps0_2 + s14.taylor_rem + s14.em_bound(F(14))
ctl["exclusion for Z_2 on [12.3, 12.45] x [13.75, 14.25] (contains the certified zero near 12.366224 + 14.008193 i)"] = \
    s14.certify_box(a14, F(14), KAPPA2, eps14, st1)
c_stats["Z_2 near 14.008: box that could not be excluded"] = st1["fail"]
# (2) A1^24 on the box of the main strip that contains the zero near 12.100399 + 168.991008 i
if ctrl_coeffs_169 is not None:
    st2 = {"evals": 0, "leaves": 0, "min_margin": None, "fail": None}
    ctl["exclusion for Z_2 on [12.001, 12.2] x [168.5, 169.0] (contains the certified zero near 12.100399 + 168.991008 i)"] = \
        main.certify_box(ctrl_coeffs_169[0], ctrl_coeffs_169[1], KAPPA2, ctrl_coeffs_169[2], st2)
    c_stats["Z_2 near 168.991: box that could not be excluded"] = st2["fail"]
    # and the same box is excluded for Z_3 with the direct coefficients (positive counterpart)
    st3 = {"evals": 0, "leaves": 0, "min_margin": None, "fail": None}
    cross["Z_3 on [12.001, 12.2] x [168.5, 169.0] excluded again with the direct coefficients"] = \
        main.certify_box(ctrl_coeffs_169[0], ctrl_coeffs_169[1], KAPPA3, ctrl_coeffs_169[2] - eps0_2 + eps0_3, st3)
    cross_ok = cross_ok and cross["Z_3 on [12.001, 12.2] x [168.5, 169.0] excluded again with the direct coefficients"]
# (3) the argument of Part A at 12.05
ctl["the Euler-product argument of Part A proves 'Re s < 12.05' (method-level control)"] = A05_ok
cf = sum(1 for v in ctl.values() if not v)


def near(box, pt) -> bool:
    tol = 0.01            # the sub-box that fails first may be a neighbour of the one that holds the zero
    return box is not None and box[0] - tol <= pt[0] <= box[1] + tol and box[2] - tol <= pt[1] <= box[3] + tol


loc_ok = (near(c_stats.get("Z_2 near 14.008: box that could not be excluded"), (1.366224027679, 14.008192766625))
          and (ctrl_coeffs_169 is None
               or near(c_stats.get("Z_2 near 168.991: box that could not be excluded"), (1.100399082433666, 168.991008299453984))))

ok = hecke_ok and A_ok and B_ok
mm = stats["min_margin"]
detail = {
    "Part A certified: no zero with Re s >= 12.2 (all heights)": A_ok,
    "Part A: zeta(2.4)/zeta(1.2) (lower) and kappa zeta(12.2) A(12.2) (upper) (display)": [A_lhs.fl()[0], A_rhs.fl()[1]],
    "Part B certified: no zero in [12.001, 12.2] x [-1000, 1000]": B_ok,
    "Part B: certified up to |Im s| <=": height_done if not uncertified else None,
    "Part B: boxes [t1, t2] not certified (with the sub-box that failed)": uncertified[:20],
    "Part B: number of boxes not certified": len(uncertified),
    "Part B: centres certified / total": [certified_centres, NCEN],
    "Part B: sub-box evaluations, leaves": [stats["evals"], stats["leaves"]],
    "Part B: pole box [1.001, 1.2] x [0, 1/2] by (B4) [ok, bound of the other terms, lower bound of 1/|w-1| (display)]": pole_info,
    "iteration": 2,
    "Part B: stopped by the time budget at height": stopped,
    "(B1) d = sup |L/zeta - 1| bound, eps0 = kappa d (display)": [dlt.fl()[1], eps0_3 / ONE],
    "exclusion radius at the last centre: eps0, Taylor remainder, coefficient error, Euler-Maclaurin bound (display)":
        [eps0_3 / ONE, main.taylor_rem / ONE, coef_err / ONE, main.em_bound(DT / 2 + (NCEN - 1) * DT) / ONE],
    "smallest certified margin  dist(0, enclosure of zeta(w) - kappa) - radius  over the leaves, at w = (display)":
        None if mm is None else [mm[0] / ONE, mm[1], mm[2]],
    "phase error bound E_OM (display)": E_OM / ONE,
    "cross-checks": cross, "cross-checks ok": cross_ok,
    "controls: the non-excluded sub-box is within 0.01 of the certified zero": loc_ok,
    "controls: sub-boxes that could not be excluded (w-plane: s1, s2, t1, t2)": c_stats,
    "control: Part A at 12.05: zeta(2.1)/zeta(1.05) (upper) and right side (lower) (display)": [A05_lhs.fl()[1], A05_rhs.fl()[0]],
    "Hecke bound checked for n <= NL": [hecke_ok, NL],
    "controls_hold(should be false)": ctl,
    "statements_tried": 2 + len(ctl),
    "parameters": {"N": N, "Taylor degree": MT, "box": "0.199 x 0.5", "max depth": MAXDEPTH, "P bits": P},
}
emit("H80", ok, "Re s >= 12.2 (all heights); [12.001, 12.2] x [-%s, %s]" % (height_done, height_done),
     stats["leaves"], cf, len(ctl), T0, detail)
if not (cross_ok and loc_ok and cf == len(ctl)):
    sys.exit(1)
if not ok:
    sys.exit(2)
