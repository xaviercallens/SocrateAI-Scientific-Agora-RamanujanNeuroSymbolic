#!/usr/bin/env python3
"""H78 (round 6): no real zero in (0, 12) of Z_h for h = 0, 2, 3 (Leech, A1^24, A2^12).
Rational interval arithmetic only (round6_lib: integer endpoints, outward rounding).
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE.

Z_h(s) = K zeta(s) zeta(s-11) + (24 h - K) L(Delta, s), K = 65520/691.

Analytic inputs (classical, not proved here), besides those listed in round6_lib:
  (M1) Lambda(s) := (2 pi)^-s Gamma(s) L(Delta, s) = int_1^oo Delta(iy) (y^(s-1) + y^(11-s)) dy for all s
       (Hecke; from Delta(i/y) = y^12 Delta(iy)), Delta(iy) = sum tau(n) exp(-2 pi n y)
       = exp(-2 pi y) prod (1 - exp(-2 pi n y))^24 > 0.
  (M2) Gamma is positive and logarithmically convex on (0, oo); so G(s) := (2 pi)^-s Gamma(s) is convex and
       G(s) <= max(G(k), G(k+1)) on [k, k+1].
  (M3) Hecke's bound |tau(n)| <= (6/5) n^6 (proved in Lean in the trust base).
Consequences used:
  - L(Delta, s) = Lambda(s)/G(s) > 0 for every real s > 0: this is (a), and it needs no computation.
  - Lambda'(s) = int_1^oo Delta(iy) log y (y^(s-1) - y^(11-s)) dy >= 0 for s >= 6, so Lambda is non-decreasing
    on [6, oo), and for an integer k >= 6:  L(Delta, s) >= Lambda(k) / max(G(k), G(k+1))  on [k, k+1].
    Lambda(k) is a finite sum of closed forms plus a tail (round6_lib.mellin_Lambda); G(k) = (k-1)!/(2 pi)^k.
    This gives certified numerical lower bounds of L on [6, 12], unit interval by unit interval.

What is certified.
(a) L(Delta, s) > 0 on [6, 12]: by (M1), (M2); in addition the numerical lower bounds above, k = 6 .. 11.
(b) K zeta(s) zeta(s-11) <= 1 on [7, 9]: zeta(s) by Dirichlet partial sums with the integral tail, zeta(s-11)
    by Euler-Maclaurin (N = 1 and N = 3, mean-value form), on a subdivision.
    (24 h - K) L(Delta, s) <= -11 on [7, 9] for h = 0, 2, 3: from the lower bounds of L on [7, 8] and [8, 9].
(c) zeta(u) <= 0 on [-5, -4] and on [-2, 1): direct enclosures away from the zeros -4 and -2; next to them
    zeta(-4) = 0 and zeta(-2) = 0 exactly (Euler-Maclaurin, remainder zero) and the sign of zeta'.
Then Z_h < 0 on [6, 12) for h = 0, 2, 3 is logic: on [6, 7] and [9, 12) the first term is <= 0 (zeta(s) > 0)
and the second is < 0; on [7, 9] the sum is <= 1 - 11. The functional equation carries this to (0, 6].

Independent second computations: L(Delta, s) at s = 8, 9, 10, 11 by Dirichlet sums against the Mellin closed
forms; the bound L >= 11 |c_3|^-1 on [8, 9] again by Dirichlet sums on subintervals; zeta at -5/2, -7/2, -9/2
through the functional equation, zeta(-5/2) = (15/64) zeta(7/2)/pi^3, zeta(-7/2) = (105/256) zeta(9/2)/pi^4,
zeta(-9/2) = -(945/1024) zeta(11/2)/pi^5; the exact values zeta(-1) = -1/12, zeta(-3) = 1/120, zeta(-5) = -1/252.
"""
from __future__ import annotations

import sys
import time
from fractions import Fraction as F

from round5_lib import emit, tau_list
from round6_lib import (RI, ONE, certify, dirichlet_L, dirichlet_zeta, exp_iv, log_iv, mellin_Lambda,
                        pi_iv, zeta_and_deriv, zeta_h)

T0 = time.time()
K = F(65520, 691)
PAIRS = [(1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (3, 8)]
POINT = [(8, 12)]
NZ = 40
NL = 300
HS = [0, 2, 3]
C = {h: 24 * h - K for h in (0, 2, 3, 4)}

tau = tau_list(NL)
hecke_ok = all(5 * abs(tau[n]) <= 6 * n ** 6 for n in range(1, NL + 1))
pi = pi_iv()
l2pi = log_iv(pi * 2)


def fact(n: int) -> int:
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


# ---- (a): numerical lower bounds of L on [k, k+1], k = 6 .. 11
Lam = {k: mellin_Lambda(k, tau, 12)[0] for k in range(6, 12)}
Gk = {k: RI.of(fact(k - 1)) * exp_iv(-(l2pi * k)) for k in range(6, 13)}     # (k-1)!/(2 pi)^k
Lpt = {k: Lam[k] / Gk[k] for k in range(6, 12)}                               # L(Delta, k), enclosure
Llow = {}
for k in range(6, 12):
    gmax = RI(max(Gk[k].hi, Gk[k + 1].hi), max(Gk[k].hi, Gk[k + 1].hi))
    Llow[k] = RI(Lam[k].lo, Lam[k].lo) / gmax
a_ok = hecke_ok and all(Lam[k].gt(0) and Llow[k].gt(0) for k in range(6, 12))

# ---- (b)
stat = {"prodmax": None}


def pred_b1(J: RI) -> bool:
    zs, _ = dirichlet_zeta(J, NZ)
    zu, _ = zeta_and_deriv(J - 11, PAIRS)
    p = zs * zu * RI.of(K)
    if p.le(1):
        stat["prodmax"] = p.hi if stat["prodmax"] is None else max(stat["prodmax"], p.hi)
        return True
    return False


b1 = certify(F(7), F(9), pred_b1, F(1, 32))
b2 = {str(h): all((Llow[k] * RI.of(C[h])).le(-11) for k in (7, 8)) for h in HS}
b_ok = b1[0] and all(b2.values())

# ---- (c)
zeta_m2_exact = (F(1, 2) + F(1, -3) + F(1, 12) * (-2) == 0)                   # remainder factor P_4(-2) = 0
zeta_m4_exact = (F(1, 2) + F(1, -5) + F(1, 12) * (-4) + F(-1, 720) * (-4) * (-3) * (-2) == 0)  # P_5(-4) = P_6(-4) = 0


def pred_neg(J: RI) -> bool:
    return zeta_and_deriv(J, PAIRS)[0].lt(0)


def pred_dpos(J: RI) -> bool:
    return zeta_and_deriv(J, PAIRS)[1].gt(0)


def pred_dneg(J: RI) -> bool:
    return zeta_and_deriv(J, PAIRS)[1].lt(0)


def pred_hpos(J: RI) -> bool:
    return zeta_h(J, PAIRS)[0].gt(0)


c1 = certify(F(-5), F(-65, 16), pred_neg, F(1, 32))          # zeta < 0 on [-5, -65/16]
c2 = certify(F(-65, 16), F(-4), pred_dpos, F(1, 64))         # zeta' > 0 on [-65/16, -4], zeta(-4) = 0
c3 = certify(F(-2), F(-31, 16), pred_dneg, F(1, 64))         # zeta' < 0 on [-2, -31/16], zeta(-2) = 0
c4 = certify(F(-31, 16), F(1), pred_hpos, F(1, 32))          # (u-1) zeta(u) > 0 on [-31/16, 1]
c_ok = zeta_m2_exact and zeta_m4_exact and c1[0] and c2[0] and c3[0] and c4[0]

# ---- conclusion (logic): Z_h < 0 on [6, 12), h = 0, 2, 3
neg_coeff = all(C[h] < 0 for h in HS)
concl = a_ok and b_ok and c_ok and neg_coeff
ok = concl

# ---- independent second computations
indep = {}
indep_ok = True
for s in (8, 9, 10, 11):
    Ld, _ = dirichlet_L(RI.of(s), tau, NL)
    agree = Ld.overlaps(Lpt[s])
    indep_ok = indep_ok and agree
    indep[f"L(Delta, {s})"] = {"Mellin": Lpt[s].fl(), "Dirichlet": Ld.fl(), "overlap": agree}
need = RI.of(F(11) / (-C[3]))
d89 = certify(F(8), F(9), lambda J: dirichlet_L(J, tau, NL)[0].ge(need), F(1, 8))
indep_ok = indep_ok and d89[0]
indep["L >= 11/|c_3| on [8, 9] by Dirichlet sums [ok, leaves]"] = [d89[0], d89[1]]
fe = {
    "-5/2": (F(-5, 2), F(15, 64), F(7, 2), 3),
    "-7/2": (F(-7, 2), F(105, 256), F(9, 2), 4),
    "-9/2": (F(-9, 2), F(-945, 1024), F(11, 2), 5),
}
for name, (u, coef, v, e) in fe.items():
    zv, _ = dirichlet_zeta(RI.of(v), 400)
    p = pi
    for _ in range(e - 1):
        p = p * pi
    zf = zv * RI.of(coef) / p
    zA, _ = zeta_and_deriv(RI.of(u), PAIRS)
    zB, _ = zeta_and_deriv(RI.of(u), POINT)
    agree = zf.overlaps(zA) and zf.overlaps(zB) and zA.overlaps(zB)
    indep_ok = indep_ok and agree
    indep[f"zeta({name})"] = {"functional equation": zf.fl(), "Euler-Maclaurin N=1,3": zA.fl(),
                              "Euler-Maclaurin N=8": zB.fl(), "overlap": agree}
for u, val in ((-1, F(-1, 12)), (-3, F(1, 120)), (-5, F(-1, 252))):
    zA, _ = zeta_and_deriv(RI.of(u), PAIRS[2:])
    zB, _ = zeta_and_deriv(RI.of(u), POINT)
    good = zA.contains(val) and zB.contains(val)
    indep_ok = indep_ok and good
    indep[f"zeta({u}) = {val} inside both enclosures"] = good

# ---- controls: perturbed statements, each refuted by a certified counterexample
z9, _ = dirichlet_zeta(RI.of(9), NZ)
zm2, _ = zeta_and_deriv(RI.of(-2), POINT)
Z4_9 = z9 * zm2 * RI.of(K) + Lpt[9] * RI.of(C[4])
zm3, _ = zeta_and_deriv(RI.of(-3), POINT)
c3L8 = Lpt[8] * RI.of(C[3])
controls = {
    "(b) with -30 in place of -11 at h = 3 [refuted at s = 8 when c_3 L(Delta, 8) > -30]": not c3L8.gt(-30),
    "Z_4(s) < 0 on [6, 12) [refuted at s = 9 when the enclosure of Z_4(9) is positive]": not Z4_9.gt(0),
    "(c) on [7, 9]: zeta(s-11) <= 0 [refuted at s = 8 when the enclosure of zeta(-3) is positive]": not zm3.gt(0),
}
cf = sum(1 for v in controls.values() if not v)

leaves = b1[1] + c1[1] + c2[1] + c3[1] + c4[1]
detail = {
    "(a) L(Delta, s) > 0 on [6, 12] (theorem from M1, M2; plus the bounds below)": a_ok,
    "(a) certified lower bound of L(Delta, s) on [k, k+1] (display)": {f"[{k}, {k + 1}]": Llow[k].fl()[0] for k in range(6, 12)},
    "(a) L(Delta, k) from the Mellin closed forms (display)": {str(k): Lpt[k].fl() for k in range(6, 12)},
    "(b) K zeta(s) zeta(s-11) <= 1 on [7, 9] [ok, leaves, smallest width, failing interval]":
        [b1[0], b1[1], float(b1[2]), b1[3]],
    "(b) largest upper end of K zeta(s) zeta(s-11) over the leaves (display)":
        None if stat["prodmax"] is None else stat["prodmax"] / ONE,
    "(b) (24h - K) L <= -11 on [7, 9], from the lower bounds of L on [7, 8] and [8, 9]": b2,
    "(b) upper bounds of (24h - K) L on [7, 8] and [8, 9] (display)":
        {str(h): [(Llow[k] * RI.of(C[h])).fl()[1] for k in (7, 8)] for h in HS},
    "(b) certified": b_ok,
    "(c) zeta(-2) = 0 and zeta(-4) = 0 exactly from Euler-Maclaurin": [zeta_m2_exact, zeta_m4_exact],
    "(c) zeta < 0 on [-5, -65/16] [ok, leaves, smallest width, failing interval]": [c1[0], c1[1], float(c1[2]), c1[3]],
    "(c) zeta' > 0 on [-65/16, -4]": [c2[0], c2[1], float(c2[2]), c2[3]],
    "(c) zeta' < 0 on [-2, -31/16]": [c3[0], c3[1], float(c3[2]), c3[3]],
    "(c) (u-1) zeta(u) > 0 on [-31/16, 1]": [c4[0], c4[1], float(c4[2]), c4[3]],
    "(c) certified: zeta <= 0 on [-5, -4] and on [-2, 1)": c_ok,
    "24h - K < 0 for h = 0, 2, 3": neg_coeff,
    "conclusion: Z_h < 0 on [6, 12) for h = 0, 2, 3, hence no zero in (0, 12)": concl,
    "Hecke bound checked for n <= NL": [hecke_ok, NL],
    "independent computations": indep,
    "independent computations agree": indep_ok,
    "control enclosures (display)": {"c_3 L(Delta, 8)": c3L8.fl(), "Z_4(9)": Z4_9.fl(), "zeta(-3)": zm3.fl()},
    "controls_hold(should be false)": controls,
    "statements_tried": 4 + len(controls),
}
emit("H78", ok, "s in [6, 12) (and (0, 6] by the functional equation); h = 0, 2, 3", leaves, cf, len(controls), T0, detail)
if not (indep_ok and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
