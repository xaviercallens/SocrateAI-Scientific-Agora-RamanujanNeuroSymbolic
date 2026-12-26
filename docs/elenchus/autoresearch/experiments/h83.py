#!/usr/bin/env python3
"""H83 (round 7). F(s) = -16 (1 - 2^(3-s)) L(s, chi_-4) zeta(s-2) + 4 (1 - 2^(1-s)) zeta(s) L(s-2, chi_-4).
(a) F has exactly one zero in the closed disk of centre c0 = 3.3149 + 8.9535 i and radius 1/100, and every point
    of that disk has real part > 3.3.
(b) for 1 <= n <= 2000 the coefficient of q^n in (sum_m (-1)^m q^(m^2))^6 equals
    -16 A1(n) + 4 A2(n) + [2 | n] (128 A1(n/2) - 8 A2(n/2)),  A1(n) = sum_{d|n} chi_-4(n/d) d^2, A2(n) = sum_{d|n} chi_-4(d) d^2.
Rational interval arithmetic only (round6_lib intervals; round7_lib complex intervals and Taylor models).
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE.

Part (a), method. zeta(s) = S(s; 1, 1) and L(s, chi_-4) = S(s; 4, 1) - S(s; 4, 3), S(s; q, b) = sum_{x>=0} (q x + b)^-s,
each S by Euler-Maclaurin with Lehmer's remainder bound (round7_lib (C3)); the identity is used at Re s >= 1.29 > 1,
where the series converge, so no continuation is needed. On a disk |s - c| <= r every piece is a Taylor model
(polynomial in h = s - c with complex-interval coefficients plus one uniform error bound), so F = sum_k f_k h^k + E,
|E| <= err on the disk. F is analytic on Re s > 3 (the only pole of the pieces is that of zeta(s-2) at s = 3).

 Count 1 (Rouche, round7_lib.zeros_by_rouche). If sum_{k>=2} |f_k| r^k + err < |f_1| r - |f_0|, then on the circle
   |F - (f_0 + f_1 h)| < |f_0 + f_1 h|, so F has as many zeros in the open disk as the linear function, namely one,
   and none on the circle. If |f_0| > sum_{k>=1} |f_k| r^k + err, F has no zero in the closed disk. Otherwise: undecided.
   The same function is applied to the control disks; it has three possible answers, so a certificate "one zero"
   on a disk without zero is impossible unless the enclosures are wrong, and the control disk at 3.3149 + 8.5 i,
   where the answer must be 0, tests that.
 Count 2 (argument principle, different Euler-Maclaurin parameters, degree and centres). The circle is cut at n rational
   points z_j = c + r (1 - u_j^2 + 2 i u_j)/(1 + u_j^2), u_1 < ... < u_n rational, which lie exactly on the circle in
   counterclockwise order. Every chord is checked to have length in [4r/n, 8r/n]; then every gap is smaller than pi
   (a gap near 2 pi would force the other n - 1 gaps, each >= 4/n, to sum to less than 0.2), and the arc from z_j to
   z_{j+1} lies in the disk B_j whose diameter is the chord. A Taylor model centred at the midpoint m_j, of radius
   >= half the chord, gives F(arc_j) inside the disk of centre w_j (midpoint of the box f_0) and radius R_j; the script
   checks 3 R_j <= 2 |w_j|, so every value on the arc is within asin(2/3) < 45 degrees of w_j, F has no zero on the circle,
   and consecutive w_j, w_{j+1} (which see the common value F(z_{j+1})) differ by less than 90 degrees. Hence the
   winding number of F along the circle is (1/4) sum_j d_j, d_j in {-1, 0, 1} the change of quadrant from w_j to w_{j+1}
   (a change by 2 is impossible and is asserted). By the argument principle this is the number of zeros in the open disk.
 Enclosure of the zero. Two Newton steps from the model give a rational point z2; count 1 on a disk |s - z2| <= rho
   contained in the disk of the statement gives a zero within rho of z2, and it is the zero of the statement because
   that disk contains exactly one.

Controls (perturbed statements that must be false):
  K1  "exactly one zero in the closed disk of centre 3.3149 + 8.5 i, radius 1/100": both counts must give 0;
  K2  (a) for the function with 2^(1-s) replaced by 2^(2-s): the count on the disk of the statement must not be 1
      (certified 0 if the model decides);
  K3  (b) with 128 replaced by 127.

Part (b): exact integers; the six-fold product by repeated sparse multiplication, compared with (-1)^n r_6(n) from
(sum_m q^(m^2))^6 computed by Kronecker multiplication, and with the Dirichlet coefficients of F obtained by
Dirichlet convolution of the four factors.
"""
from __future__ import annotations

import math
import sys
import time
from fractions import Fraction as F

from round5_lib import emit, kmul
from round6_lib import ONE, RI, ZERO
from round7_lib import CI, CZERO, TM, cfrac, n_pow, prog_tm, tm_npow, zeros_by_rouche

T0 = time.time()
NB = 2000
C0 = (F(33149, 10000), F(89535, 10000))
C1 = (F(33149, 10000), F(85, 10))
R0 = F(1, 100)
PAR_MAIN = dict(Nz=30, Mz=10, Nl=20, Ml=10)
PAR_ALT = dict(Nz=44, Mz=12, Nl=28, Ml=12)
PAR_ARC = dict(Nz=20, Mz=8, Nl=12, Ml=8)
PAR_FINE = dict(Nz=44, Mz=14, Nl=30, Ml=14)


def chi4(n: int) -> int:
    return (0, 1, 0, -1)[n % 4]


# ---------------------------------------------------------------- part (b)
def theta_power(signed: bool) -> list:
    base = [0] * (NB + 1)
    m = 0
    while m * m <= NB:
        base[m * m] = (1 if m == 0 else 2) * ((-1) ** m if signed else 1)
        m += 1
    sup = [(k, v) for k, v in enumerate(base) if v]
    out = base[:]
    for _ in range(5):
        new = [0] * (NB + 1)
        for i, x in enumerate(out):
            if x:
                for k, v in sup:
                    if i + k > NB:
                        break
                    new[i + k] += x * v
        out = new
    return out


def A1(n: int) -> int:
    return sum(chi4(n // d) * d * d for d in range(1, n + 1) if n % d == 0)


def A2(n: int) -> int:
    return sum(chi4(d) * d * d for d in range(1, n + 1) if n % d == 0)


a1 = [0] + [A1(n) for n in range(1, NB + 1)]
a2 = [0] + [A2(n) for n in range(1, NB + 1)]


def formula(n: int, k128: int = 128) -> int:
    v = -16 * a1[n] + 4 * a2[n]
    if n % 2 == 0:
        v += k128 * a1[n // 2] - 8 * a2[n // 2]
    return v


th4_6 = theta_power(True)
b_bad = [n for n in range(1, NB + 1) if th4_6[n] != formula(n)]
b_ok = not b_bad
# independent: (-1)^n r_6(n), r_6 by Kronecker multiplication of the unsigned theta series
t3 = [0] * (NB + 1)
m = 0
while m * m <= NB:
    t3[m * m] = 1 if m == 0 else 2
    m += 1
t3_2 = kmul(t3, t3, NB + 1)
t3_6 = kmul(kmul(t3_2, t3_2, NB + 1), t3_2, NB + 1)
b_indep1 = all(th4_6[n] == (-1) ** n * t3_6[n] for n in range(NB + 1))
b_jacobi = all(t3_6[n] == 16 * a1[n] - 4 * a2[n] for n in range(1, NB + 1))


def dconv(u: list, v: list) -> list:
    w = [0] * (NB + 1)
    for i in range(1, NB + 1):
        if u[i]:
            for j in range(1, NB // i + 1):
                w[i * j] += u[i] * v[j]
    return w


chi = [0] + [chi4(n) for n in range(1, NB + 1)]
sq = [0] + [n * n for n in range(1, NB + 1)]
one = [0] + [1] * NB
e_a = [0] * (NB + 1)
e_a[1], e_a[2] = 1, -8                                # 1 - 2^(3-s)
e_b = [0] * (NB + 1)
e_b[1], e_b[2] = 1, -2                                # 1 - 2^(1-s)
dF1 = dconv(e_a, dconv(chi, sq))                      # (1 - 2^(3-s)) L(s) zeta(s-2)
dF2 = dconv(e_b, dconv(one, [0] + [chi[n] * sq[n] for n in range(1, NB + 1)]))   # (1 - 2^(1-s)) zeta(s) L(s-2)
b_dirichlet = all(-16 * dF1[n] + 4 * dF2[n] == formula(n) for n in range(1, NB + 1))
b_nonvac = th4_6[:5] == [1, -12, 60, -160, 252] and sum(1 for n in range(1, NB + 1) if th4_6[n] == 0) == 0
k3_bad = [n for n in range(1, NB + 1) if th4_6[n] != formula(n, 127)]


# ---------------------------------------------------------------- part (a)
def F_model(c: CI, K: int, r: F, par: dict, mult2: int = 2, parts: bool = False):
    """Taylor model of F on |s - c| <= r. mult2 = 2 gives 1 - 2^(1-s); the control uses mult2 = 4 (1 - 2^(2-s))."""
    two = tm_npow(2, c, K, r)                         # 2^-s
    A = 1 - two.scale(8)
    B = 1 - two.scale(mult2)
    c2 = c - 2
    Zs = prog_tm(c, 1, 1, par["Nz"], par["Mz"], K, r)
    Zs2 = prog_tm(c2, 1, 1, par["Nz"], par["Mz"], K, r)
    S1 = prog_tm(c, 4, 1, par["Nl"], par["Ml"], K, r)
    S3 = prog_tm(c, 4, 3, par["Nl"], par["Ml"], K, r)
    S1b = prog_tm(c2, 4, 1, par["Nl"], par["Ml"], K, r)
    S3b = prog_tm(c2, 4, 3, par["Nl"], par["Ml"], K, r)
    Ls = S1 - S3
    Ls2 = S1b - S3b
    Fm = (A * Ls * Zs2).scale(-16) + (B * Zs * Ls2).scale(4)
    if parts:
        return Fm, {"zeta(s)": Zs, "zeta(s-2)": Zs2, "L(s)": Ls, "L(s-2)": Ls2, "S1(s-2)": S1b, "S3(s-2)": S3b, "2^-s": two}
    return Fm


def box(tm: TM) -> CI:
    """A rectangle containing the value at the centre: f_0 widened by err."""
    e = tm.err.pm()
    return CI(tm.c[0].re + e, tm.c[0].im + e)


def frac_mid(z: CI) -> tuple:
    return F(z.re.lo + z.re.hi, 2 * ONE), F(z.im.lo + z.im.hi, 2 * ONE)


def circle_points(n: int) -> list:
    """n rational parameters u_1 < ... < u_n; the points (1 - u^2 + 2 i u)/(1 + u^2) go once around the unit circle,
    counterclockwise. The float tangent only chooses the rationals."""
    us = []
    for j in range(n):
        th = -math.pi + 2 * math.pi * (j + 0.5) / n
        us.append(F(math.tan(th / 2)).limit_denominator(10 ** 6))
    assert all(us[j] < us[j + 1] for j in range(n - 1))
    return [(F(1 - u * u, 1 + u * u), F(2 * u, 1 + u * u)) for u in us]


def sqrt_up(q: F) -> F:
    """A rational upper bound of sqrt(q), q >= 0."""
    s = 10 ** 30
    return F(math.isqrt((q.numerator * s * s) // q.denominator) + 1, s)


def quadrant(re: F, im: F) -> int:
    if re > 0 and im >= 0:
        return 0
    if re <= 0 and im > 0:
        return 1
    if re < 0 and im <= 0:
        return 2
    assert re >= 0 and im < 0
    return 3


def winding(centre: tuple, r: F, n: int, par: dict, K: int, mult2: int = 2):
    """Count 2. Returns (winding number or None, smallest value of 2 |w_j| / (3 R_j), smallest |w_j|)."""
    pts = [(centre[0] + r * x, centre[1] + r * y) for x, y in circle_points(n)]
    ws = []
    worst = None
    wmin = None
    for j in range(n):
        z, zn = pts[j], pts[(j + 1) % n]
        ch2 = (zn[0] - z[0]) ** 2 + (zn[1] - z[1]) ** 2
        assert (4 * r / n) ** 2 <= ch2 <= (8 * r / n) ** 2, "chord out of range"
        rho = sqrt_up(ch2 / 4)
        mid = cfrac((z[0] + zn[0]) / 2, (z[1] + zn[1]) / 2)
        fm = F_model(mid, K, rho, par, mult2)
        w = frac_mid(fm.c[0])
        Rj = fm.c[0].rad_hi() + fm.poly_bound(1) + fm.err
        wabs = cfrac(w[0], w[1]).abs_lo()
        if not (Rj * 3).hi <= (wabs * 2).lo:
            return None, 0.0, 0.0
        ratio = (wabs * 2).lo / max(1, (Rj * 3).hi)
        worst = ratio if worst is None else min(worst, ratio)
        wmin = wabs.lo / ONE if wmin is None else min(wmin, wabs.lo / ONE)
        ws.append(quadrant(*w))
    tot = 0
    for j in range(n):
        d = (ws[(j + 1) % n] - ws[j]) % 4
        assert d != 2, "quadrant jump by 2: impossible under the checked bound"
        tot += 1 if d == 1 else (-1 if d == 3 else 0)
    assert tot % 4 == 0
    return tot // 4, worst, wmin


# --- the disk of the statement
re_ok = C0[0] - R0 > F(33, 10)                        # every point of the disk has real part > 3.3
c0 = cfrac(*C0)
Fm, parts = F_model(c0, 8, R0, PAR_MAIN, parts=True)
count_main, margin_main = zeros_by_rouche(Fm)
Fm_alt, parts_alt = F_model(c0, 8, R0, PAR_ALT, parts=True)
count_alt, margin_alt = zeros_by_rouche(Fm_alt)
wind_main, wratio_main, wmin_main = winding(C0, R0, 24, PAR_ARC, 2)

# --- cross-checks of the four functions at the centre
cross = {}
cross_ok = True
for name in ("zeta(s)", "zeta(s-2)", "L(s)", "L(s-2)"):
    x, y = box(parts[name]), box(parts_alt[name])
    good = x.overlaps(y)
    cross_ok = cross_ok and good
    cross[name + ": two Euler-Maclaurin parameter sets overlap"] = [good, x.mid().fl()[0][0], x.mid().fl()[1][0], x.width()]
# odd part of zeta from the two progressions modulo 4: (1 - 2^-w) zeta(w) = S(w; 4, 1) + S(w; 4, 3) at w = c0 - 2
lhs = (1 - tm_npow(2, c0 - 2, 8, R0)) * parts["zeta(s-2)"]
rhs = parts["S1(s-2)"] + parts["S3(s-2)"]
good = box(lhs).overlaps(box(rhs))
cross_ok = cross_ok and good
cross["(1 - 2^-w) zeta(w) = S(w;4,1) + S(w;4,3) at w = c0 - 2 (q = 1 code against q = 4 code)"] = good
# Dirichlet partial sums with the tail bound sum_{n>N} n^-sigma <= N^(1-sigma)/(sigma-1), at s = c0 (Re s = 3.3149)
ND = 1500
dz = CZERO
dl = CZERO
for n in range(1, ND + 1):
    t = n_pow(n, c0)
    dz = dz + t
    if n % 2:
        dl = dl + t * chi4(n)
tail = RI.of(F(1, ND) ** 2) * RI.of(F(10000, 23149))  # N^(1-sigma)/(sigma-1) <= N^-2/(sigma-1), sigma - 1 = 2.3149
tb = tail.pm()
dzb = CI(dz.re + tb, dz.im + tb)
dlb = CI(dl.re + tb, dl.im + tb)
g1 = dzb.overlaps(box(parts["zeta(s)"]))
g2 = dlb.overlaps(box(parts["L(s)"]))
cross_ok = cross_ok and g1 and g2
cross["zeta(c0) by 1500 terms of the Dirichlet series and its tail overlaps"] = g1
cross["L(c0, chi_-4) by 1500 terms of the Dirichlet series and its tail overlaps"] = g2

# --- enclosure of the zero
z1 = None
zero = None
if count_main == 1:
    f0, f1 = Fm.c[0].mid(), Fm.c[1].mid()
    st = f0 * f1.inv()
    s0, s1 = frac_mid(st)
    z1 = (C0[0] - s0, C0[1] - s1)
    z1 = (F(z1[0]).limit_denominator(10 ** 12), F(z1[1]).limit_denominator(10 ** 12))
    m1 = F_model(cfrac(*z1), 6, F(1, 10 ** 5), PAR_FINE)
    st = m1.c[0].mid() * m1.c[1].mid().inv()
    s0, s1 = frac_mid(st)
    z2 = (F(z1[0] - s0).limit_denominator(10 ** 40), F(z1[1] - s1).limit_denominator(10 ** 40))
    for e in (24, 21, 18, 15, 12, 9):
        rho = F(1, 10 ** e)
        m2 = F_model(cfrac(*z2), 4, rho, PAR_FINE)
        cnt, mg = zeros_by_rouche(m2)
        dist2 = (z2[0] - C0[0]) ** 2 + (z2[1] - C0[1]) ** 2
        inside = sqrt_up(dist2) + rho < R0
        if cnt == 1 and inside:
            zero = {"centre": [str(z2[0]), str(z2[1])], "centre (decimal display)": [float(z2[0]), float(z2[1])],
                    "radius": f"1e-{e}", "inside the disk of the statement": inside,
                    "centre, 30 digits (display)": [f"{z2[0].numerator * 10 ** 30 // z2[0].denominator}e-30",
                                                    f"{z2[1].numerator * 10 ** 30 // z2[1].denominator}e-30"]}
            break

a_ok = re_ok and count_main == 1 and count_alt == 1 and wind_main == 1

# --- control K1: the disk at 3.3149 + 8.5 i
Fc1 = F_model(cfrac(*C1), 8, R0, PAR_MAIN)
count_c1, margin_c1 = zeros_by_rouche(Fc1)
wind_c1, wratio_c1, wmin_c1 = winding(C1, R0, 24, PAR_ARC, 2)
# --- control K2: 2^(1-s) replaced by 2^(2-s), on the disk of the statement
Fc2 = F_model(c0, 8, R0, PAR_MAIN, mult2=4)
count_c2, margin_c2 = zeros_by_rouche(Fc2)
wind_c2, wratio_c2, wmin_c2 = winding(C0, R0, 24, PAR_ARC, 2, mult2=4)

controls = {
    "K1: exactly one zero in the disk of centre 3.3149 + 8.5 i [false when both counts are 0]":
        not (count_c1 == 0 and wind_c1 == 0),
    "K2: (a) with 2^(1-s) replaced by 2^(2-s) [false when the count on the disk of the statement is certified 0]":
        not (count_c2 == 0 and wind_c2 == 0),
    "K3: (b) with 128 replaced by 127 [false when a coefficient disagrees]": not k3_bad,
}
cf = sum(1 for v in controls.values() if not v)
# honest count: the two methods agree on each of the three disks, the Rouche function returned both answers 0 and 1,
# and the linear coefficient is far from 0 on the disk of the statement
honest = (count_main == wind_main == 1 and count_c1 == wind_c1 == 0 and count_c2 is not None and count_c2 == wind_c2)
nonvac = b_nonvac and Fm.c[1].abs_lo().lo > ONE and honest
indep_ok = cross_ok and b_indep1 and b_jacobi and b_dirichlet

ok = a_ok and b_ok
detail = {
    "(a) every point of the disk has real part > 3.3 (exact)": re_ok,
    "(a) count by Rouche, parameters N = 30/20, M = 10 [count, margin]": [count_main, margin_main],
    "(a) count by Rouche, parameters N = 44/28, M = 12 [count, margin]": [count_alt, margin_alt],
    "(a) count by the argument principle, 24 arcs [winding number, smallest 2|w|/(3R) (needs >= 1), smallest |w_j|]":
        [wind_main, wratio_main, wmin_main],
    "(a) model at the centre: f_0 (display)": Fm.c[0].mid().fl(),
    "(a) model at the centre: f_1 = F'(c0) (display)": Fm.c[1].mid().fl(),
    "(a) model at the centre: |f_k| r^k for k = 0..8 and err (display)":
        [[(Fm.c[k].abs_hi() * Fm.rpow(k)).hi / ONE for k in range(9)], Fm.err.hi / ONE],
    "(a) certified: exactly one zero in the closed disk": a_ok,
    "(a) certified enclosure of the zero": zero,
    "(a) first Newton point (display)": None if z1 is None else [float(z1[0]), float(z1[1])],
    "(b) coefficients equal for 1 <= n <= 2000": b_ok,
    "(b) first disagreements": b_bad[:5],
    "(b) first coefficients of the six-fold product": th4_6[:8],
    "(b) equals (-1)^n r_6(n), r_6 by Kronecker multiplication": b_indep1,
    "(b) r_6(n) = 16 A1(n) - 4 A2(n) for n <= 2000 (Jacobi)": b_jacobi,
    "(b) equals the Dirichlet coefficients of F by Dirichlet convolution of the factors": b_dirichlet,
    "cross-checks": cross,
    "cross-checks and independent computations agree": indep_ok,
    "control K1: Rouche [count, margin]; argument principle [winding, ratio, smallest |w_j|]":
        [[count_c1, margin_c1], [wind_c1, wratio_c1, wmin_c1]],
    "control K1: f_0 at 3.3149 + 8.5 i (display)": Fc1.c[0].mid().fl(),
    "control K2: Rouche [count, margin]; argument principle [winding, ratio, smallest |w_j|]":
        [[count_c2, margin_c2], [wind_c2, wratio_c2, wmin_c2]],
    "control K2: f_0 of the modified function at the centre (display)": Fc2.c[0].mid().fl(),
    "control K3: first n where the formula with 127 disagrees, and how many n <= 2000 disagree": [k3_bad[:3], len(k3_bad)],
    "controls_hold(should be false)": controls,
    "honest count: the two methods agree on the three disks and give both answers": honest,
    "non-vacuity ok": nonvac,
    "statements_tried": 2 + len(controls),
}
emit("H83", ok, "(a) closed disk |s - (3.3149 + 8.9535 i)| <= 1/100; (b) 1 <= n <= 2000", NB + 3 * 24 + 4, cf, len(controls), T0, detail)
if not (indep_ok and nonvac and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
