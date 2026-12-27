#!/usr/bin/env python3
"""H88 (round 8). G, M as in H86. g_k + 2 sum_{j=1..k} C(2k,2j) 100^j g_(k-j) = 9^k, c_k = sum_j (11/60)^(k-j)/(k-j)! g_j/(60^j j!),
T_5 = sum_{k<=5} c_k t^k, t_j = 1/(10 * 2^j), R_j = (M - G - T_5)/t_j^6:
  (a) |R_j - c_6| <= 2 |c_7| t_j for j = 6..13;   (b) |R_j - c_6 - c_7 t_j| <= 2 |c_8| t_j^2 for j = 6..13.
Integer interval arithmetic only, same formulas as h87.py (exp by Taylor series and squaring, pi by Machin, integer
square roots). All interval quantities are positive, so every operation is monotone: lower ends are rounded down, upper
ends up. One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE.

Changes of the SCRIPT after the first launch (statement unchanged; no value had been printed): the first version copied
h87.py with one precision of 32768 bits for every point and four products per term of G; after 20 minutes without output
I stopped it (a product of that size takes about 2 ms here, and G(1/81920) has 113564 terms). This version (1) chooses
the precision per point, PP_j = about log2 M(t_j) + 700 bits (M and G agree to log2 M bits, so nothing less is enough);
(2) uses three products per term; (3) keeps each term of G as an interval mantissa times 2^e, so that products stay at
PP bits. The run still exceeds the budget of 300 s of program.md, which is recorded as a deviation.

Analytic inputs (classical, not proved here):
  (X1) for 0 <= y <= 1/2: sum_{j<=J} y^j/j! <= exp(y) <= sum_{j<=J} y^j/j! + 2 y^(J+1)/(J+1)!.
  (X2) Machin: pi = 16 atan(1/5) - 4 atan(1/239); the alternating series of atan(1/q) is bracketed by consecutive partial sums.
  (X3) tail of G: w_n = w_(n-1) q^n (1 + q^n); once q^n <= 1/4, w_(n+1) <= w_n / 2, so sum_{m>n} w_m <= w_n.
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from fractions import Fraction as F
from math import comb, factorial

from round5_lib import emit

T0 = time.time()
JS = list(range(6, 14))
FRESH = [12, 13]


class Ctx:
    """Interval arithmetic on non-negative numbers; an interval is a pair of integers at scale 2^-PP."""

    def __init__(self, pp: int):
        self.PP = pp
        self.ONE = 1 << pp
        self.JMAX = pp // 9 + 60
        a5, a239 = self.atan_inv(5), self.atan_inv(239)
        self.PI = (16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0])
        self.S5 = (math.isqrt(5 << (2 * pp)), math.isqrt(5 << (2 * pp)) + 1)
        self.PI2 = self.mul(self.PI, self.PI)

    def mul(self, a: tuple, b: tuple) -> tuple:
        return (a[0] * b[0]) >> self.PP, -((-(a[1] * b[1])) >> self.PP)

    def inv(self, a: tuple) -> tuple:
        assert a[0] > 0
        return (self.ONE * self.ONE) // a[1], -((-(self.ONE * self.ONE)) // a[0])

    def of_frac(self, q: F) -> tuple:
        return (q.numerator << self.PP) // q.denominator, -((-(q.numerator << self.PP)) // q.denominator)

    def exp_small(self, y: tuple) -> tuple:
        """exp over [y0, y1], 0 <= y0 <= y1 <= 1/2, by (X1)."""
        PP, ONE = self.PP, self.ONE
        assert 0 <= y[0] <= y[1] <= ONE // 2
        lo = hi = ONE
        tl = th = ONE
        for j in range(1, self.JMAX + 1):
            tl = ((tl * y[0]) >> PP) // j
            th = -((-(-((-(th * y[1])) >> PP))) // j)
            lo += tl
            hi += th
        rem = -((-(-((-(th * y[1])) >> PP))) // (self.JMAX + 1))
        return lo, hi + 2 * rem + 1

    def exp_pos(self, x: tuple) -> tuple:
        """exp over [x0, x1], x0 >= 0: halving until the argument is below 1/2, (X1), then squaring."""
        assert x[0] >= 0
        m = max(0, x[1].bit_length() - self.PP + 1)
        y = (x[0] >> m, -((-x[1]) >> m))
        e = self.exp_small(y)
        for _ in range(m):
            e = self.mul(e, e)
        return e

    def atan_inv(self, q: int) -> tuple:
        """Integers (lo, hi) at scale 2^-PP around atan(1/q), by (X2): 2 units per term cover the rounding."""
        s = 0
        k = 0
        p = self.ONE // q
        q2 = q * q
        while p:
            term = p // (2 * k + 1)
            s += term if k % 2 == 0 else -term
            p //= q2
            k += 1
        return s - 2 * k - 2, s + 2 * k + 2

    def G_iv(self, t: F):
        """Enclosure of G(t) = sum w_n, w_n = w_(n-1) q^n (1 + q^n). Each term is kept as (lo, hi) * 2^e."""
        PP, ONE = self.PP, self.ONE
        q = self.inv(self.exp_small(self.of_frac(t)))
        qn = (ONE, ONE)
        w = (ONE, ONE)
        e = 0
        Slo = Shi = ONE
        n = 0
        big, small = 1 << (PP + 64), ONE >> 64
        while True:
            n += 1
            qn = self.mul(qn, q)
            w = self.mul(w, self.mul(qn, (qn[0] + ONE, qn[1] + ONE)))
            while w[1] >= big:
                w = (w[0] >> 64, -((-w[1]) >> 64))
                e += 64
            while w[1] < small and e > -4 * PP:
                w = (w[0] << 64, w[1] << 64)
                e -= 64
            if e >= 0:
                tlo, thi = w[0] << e, w[1] << e
            else:
                tlo, thi = w[0] >> (-e), -((-w[1]) >> (-e))
            Slo += tlo
            Shi += thi
            assert n < 400000
            if qn[1] <= ONE // 4 and thi < (ONE >> 400):
                return (Slo, Shi + thi), n          # (X3)

    def M_iv(self, t: F, lin: F = F(11, 60)) -> tuple:
        PP, ONE = self.PP, self.ONE
        a, b = t.numerator, t.denominator
        den = ((5 * ONE - self.S5[1]) * a, (5 * ONE - self.S5[0]) * a)
        arg = ((2 * self.PI[0] * b << PP) // den[1], -((-(2 * self.PI[1] * b << PP)) // den[0]))
        pref = (math.isqrt(arg[0] << PP), math.isqrt(arg[1] << PP) + 1)
        c = 1 / (60 * t)
        ex = ((self.PI2[0] * c.numerator) // c.denominator, -((-(self.PI2[1] * c.numerator)) // c.denominator))
        l = self.of_frac(lin * t)
        return self.mul(pref, self.exp_pos((ex[0] + l[0], ex[1] + l[1])))


def precision(j: int) -> int:
    """log2 M(t_j) = pi^2 * 10 * 2^j / (60 ln 2) < 2.374 * 2^j; 700 further bits for t^6, the sum and the guard."""
    return 256 * ((2374 * 2 ** j // 1000 + 700) // 256 + 1)


def coefficients(num: int = 3, kmax: int = 8) -> list:
    """c_0..c_kmax for the generating function cosh(num y) / (2 cosh(10 y) - 1), exactly."""
    g = []
    for k in range(kmax + 1):
        g.append(num ** (2 * k) - 2 * sum(comb(2 * k, 2 * j) * 100 ** j * g[k - j] for j in range(1, k + 1)))
    return [sum(F(11, 60) ** (k - j) / factorial(k - j) * F(g[j], 60 ** j * factorial(j)) for j in range(k + 1))
            for k in range(kmax + 1)]


C = coefficients()
STATED = [F(1), F(-3), F(57, 2), F(-873, 2), F(74555, 8), F(-10217361, 40), F(684086113, 80),
          F(-189382318291, 560), F(41472649672847, 2688)]
coeff_ok = C == STATED

TS = {j: F(1, 10 * 2 ** j) for j in JS}
DIFF = {}
NTERMS = {}
PPS = {}
for j in JS:
    cx = Ctx(precision(j))
    g, n = cx.G_iv(TS[j])
    m = cx.M_iv(TS[j])
    DIFF[j] = (F(m[0] - g[1], cx.ONE), F(m[1] - g[0], cx.ONE))      # enclosure of M - G
    NTERMS[j] = n
    PPS[j] = cx.PP


def R(j: int, c: list, order: int = 5) -> tuple:
    """Enclosure of (M - G - sum_{k<=order} c_k t^k) / t^(order+1) at t_j."""
    t = TS[j]
    T = sum(c[k] * t ** k for k in range(order + 1))
    return (DIFF[j][0] - T) / t ** (order + 1), (DIFF[j][1] - T) / t ** (order + 1)


def holds_a(j: int, r: tuple, c: list) -> bool:
    b = 2 * abs(c[7]) * TS[j]
    return r[0] >= c[6] - b and r[1] <= c[6] + b


def holds_b(j: int, r: tuple, c: list) -> bool:
    mid = c[6] + c[7] * TS[j]
    b = 2 * abs(c[8]) * TS[j] ** 2
    return r[0] >= mid - b and r[1] <= mid + b


def fl(x: F) -> float:
    return round(x * 10 ** 6) / 10 ** 6


RS = {j: R(j, C) for j in JS}
a_fail = [j for j in JS if not holds_a(j, RS[j], C)]
b_fail = [j for j in JS if not holds_b(j, RS[j], C)]
ok = coeff_ok and not a_fail and not b_fail

# controls: each perturbed statement must be FALSE at one point at least
c1 = list(C); c1[4] = F(223713, 24)
c2 = list(C); c2[5] = F(-30663603, 120)
c3 = list(C); c3[6] = C[6] * F(1001, 1000)
c4 = coefficients(num=1)


def stmt(c: list, cref: list) -> bool:
    """(a) and (b) with T_5 built from c and the windows built from cref."""
    return all(holds_a(j, R(j, c), cref) and holds_b(j, R(j, c), cref) for j in JS)


controls = {
    "K1: c_4 = 223713/24 (best single cosh(rho y)/cosh(y))": stmt(c1, C),
    "K2: c_5 = -30663603/120 (same single function)": stmt(c2, C),
    "K3: c_6 (1 + 1/1000) in the windows": stmt(C, c3),
    "K4: cosh(y) in place of cosh(3y)": stmt(c4, c4),
}
cf = sum(1 for v in controls.values() if not v)

# positive control: the stored H87 values of (M - G - T_3)/t^4 at j = 6..11
p87 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "H87.json")
h87 = json.load(open(p87))["run_detail"]["(M - G - T')/t^4 with -873/2, enclosures (display of exact rational ends)"]
anchor = {}
anchor_ok = True
for j in range(6, 12):
    lo, hi = R(j, C, order=3)
    ref = h87[str(TS[j])][0]
    good = abs(float(lo) - ref) <= 1e-9 * abs(ref) and abs(float(hi) - ref) <= 1e-9 * abs(ref)
    anchor_ok = anchor_ok and good
    anchor[str(TS[j])] = {"H87": ref, "here": fl(lo), "agree": good}
anchor_ok = anchor_ok and F(93069, 10) < R(11, C, order=3)[0] and R(11, C, order=3)[1] < F(9307)

nonvac = all(RS[j][1] - RS[j][0] < 1 for j in JS)
pred = {j: C[6] + C[7] * TS[j] + C[8] * TS[j] ** 2 for j in JS}
detail = {
    "coefficients c_0..c_8 equal the stated ones": coeff_ok,
    "c_k": [str(x) for x in C],
    "R_j enclosures (rounded to 1e-6)": {str(TS[j]): [fl(RS[j][0]), fl(RS[j][1])] for j in JS},
    "R_j - c_6 (rounded)": {str(TS[j]): fl(RS[j][0] - C[6]) for j in JS},
    "window of (a): 2 |c_7| t_j": {str(TS[j]): fl(2 * abs(C[7]) * TS[j]) for j in JS},
    "R_j - c_6 - c_7 t_j (rounded)": {str(TS[j]): fl(RS[j][0] - C[6] - C[7] * TS[j]) for j in JS},
    "window of (b): 2 |c_8| t_j^2": {str(TS[j]): fl(2 * abs(C[8]) * TS[j] ** 2) for j in JS},
    "c_8 t_j^2, for comparison with the line above": {str(TS[j]): fl(C[8] * TS[j] ** 2) for j in JS},
    "(a) failing j": a_fail,
    "(b) failing j": b_fail,
    "fresh points (j = 12, 13): R_j and the value c_6 + c_7 t + c_8 t^2 written in H88.md": {
        str(TS[j]): [fl(RS[j][0]), fl(pred[j])] for j in FRESH},
    "G: number of terms": {str(TS[j]): NTERMS[j] for j in JS},
    "precision in bits": {str(TS[j]): PPS[j] for j in JS},
    "non-vacuity ok (all widths < 1)": nonvac,
    "positive control against results/H87.json": anchor,
    "positive control ok": anchor_ok,
    "controls_hold(should be false)": controls,
    "statements_tried": 2 + len(controls),
}
emit("H88", ok, "t = 1/(10 * 2^j), j = 6..13", len(JS), cf, len(controls), T0, detail)
if not (anchor_ok and nonvac and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
