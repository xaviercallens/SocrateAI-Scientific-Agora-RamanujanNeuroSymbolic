#!/usr/bin/env python3
"""H87 (round 7, new id after H86). G, M as in H86, T'(t) = 1 - 3t + (57/2) t^2 - (873/2) t^3, t_j = 1/(10 * 2^j):
  (a) |M - G - T'| <= 20000 t^4 for j = 0..11;
  (b) 8500 < (M - G - T')/t^4 < 9500 for j = 6..11;
  (c) with -921/2 (the T of H86): |M - G - T| > 20000 t^4 for j = 6..11.
Integer interval arithmetic only, endpoints at scale 2^-PP with PP = 8192, written here because round6_lib is fixed at
128 bits and G(1/20480) is about e^3369 = 2^4860.
Bug fix after the first launch (statement unchanged): the first version had PP = 2048 and JMAX = 330. A fixed-point number
obtained by squaring carries a RELATIVE error of about 2^-PP, so M(1/20480), of size 2^4860, had an absolute error of
about 2^2800; the enclosures were useless and the script stopped with an OverflowError while printing a width (exit
code 1, no JSON line). PP must exceed 4860 + 57 (for t^4) plus guard bits; it is now 8192, with JMAX = 1000 so that the
Taylor remainder (1/2)^1001/1001! stays below 2^-8192. The second launch stopped on a NameError of the display
helper `fl` (defined after its first use; exit code 1, no JSON line); the third launch is the one recorded. All quantities handled as intervals are positive, so every operation is
monotone: lower ends are rounded down, upper ends up. One process, one JSON line. "controls_failed" counts the
perturbed statements that are FALSE.

Analytic inputs (classical, not proved here):
  (X1) for 0 <= y <= 1/2: sum_{j<=J} y^j/j! <= exp(y) <= sum_{j<=J} y^j/j! + 2 y^(J+1)/(J+1)!.
  (X2) Machin: pi = 16 atan(1/5) - 4 atan(1/239); the alternating series of atan(1/q) is bracketed by consecutive partial sums.
  (X3) tail of G, as in H86: w_n = w_{n-1} q^n (1 + q^n); once q^(N+1) <= 1/4, sum_{n>N} w_n <= w_N.
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from fractions import Fraction as F

from round5_lib import emit

T0 = time.time()
PP = 8192
ONE = 1 << PP
JMAX = 1000
BOUND = 20000
JS = list(range(12))
SMALL = list(range(6, 12))


def mul(a: tuple, b: tuple) -> tuple:
    """Product of two intervals with non-negative ends."""
    return (a[0] * b[0]) >> PP, -((-(a[1] * b[1])) >> PP)


def inv(a: tuple) -> tuple:
    assert a[0] > 0
    return (ONE * ONE) // a[1], -((-(ONE * ONE)) // a[0])


def of_frac(q: F) -> tuple:
    return (q.numerator << PP) // q.denominator, -((-(q.numerator << PP)) // q.denominator)


def exp_small(y: tuple) -> tuple:
    """exp over [y0, y1], 0 <= y0 <= y1 <= 1/2, by (X1)."""
    assert 0 <= y[0] <= y[1] <= ONE // 2
    lo = hi = ONE
    tl = th = ONE
    for j in range(1, JMAX + 1):
        tl = ((tl * y[0]) >> PP) // j
        th = -((-(-((-(th * y[1])) >> PP))) // j)
        lo += tl
        hi += th
    rem = -((-(-((-(th * y[1])) >> PP))) // (JMAX + 1))
    return lo, hi + 2 * rem + 1


def exp_pos(x: tuple) -> tuple:
    """exp over [x0, x1], x0 >= 0: halving until the argument is below 1/2, (X1), then squaring."""
    assert x[0] >= 0
    m = max(0, x[1].bit_length() - PP + 1)
    y = (x[0] >> m, -((-x[1]) >> m))
    e = exp_small(y)
    for _ in range(m):
        e = mul(e, e)
    return e


def atan_inv(q: int) -> tuple:
    """Integers (lo, hi) at scale 2^-PP around atan(1/q), by (X2): 2 units per term cover the rounding."""
    s = 0
    k = 0
    p = ONE // q
    q2 = q * q
    while p:
        term = p // (2 * k + 1)
        s += term if k % 2 == 0 else -term
        p //= q2
        k += 1
    return s - 2 * k - 2, s + 2 * k + 2


a5, a239 = atan_inv(5), atan_inv(239)
PI = (16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0])
S5 = (math.isqrt(5 << (2 * PP)), math.isqrt(5 << (2 * PP)) + 1)
PI2 = mul(PI, PI)


def G_iv(t: F):
    q = inv(exp_small(of_frac(t)))
    qn = (ONE, ONE)
    w = (ONE, ONE)
    Slo = Shi = ONE
    n = 0
    while True:
        n += 1
        qn = mul(qn, q)
        w = mul(mul(w, qn), (qn[0] + ONE, qn[1] + ONE))
        Slo += w[0]
        Shi += w[1]
        assert n < 200000
        if mul(qn, q)[1] <= ONE // 4 and w[1] < (ONE >> 400):
            break
    return (Slo, Shi + w[1]), n


def M_iv(t: F, lin: F = F(11, 60)) -> tuple:
    # 2 pi / ((5 - sqrt 5) t), t = a/b
    a, b = t.numerator, t.denominator
    den = ((5 * ONE - S5[1]) * a, (5 * ONE - S5[0]) * a)
    arg = ((2 * PI[0] * b << PP) // den[1], -((-(2 * PI[1] * b << PP)) // den[0]))
    pref = (math.isqrt(arg[0] << PP), math.isqrt(arg[1] << PP) + 1)
    c = 1 / (60 * t)
    ex = ((PI2[0] * c.numerator) // c.denominator, -((-(PI2[1] * c.numerator)) // c.denominator))
    l = of_frac(lin * t)
    return mul(pref, exp_pos((ex[0] + l[0], ex[1] + l[1])))


def scaled(t: F, g: tuple, c3: F, lin: F = F(11, 60)) -> tuple:
    """Fractions (lo, hi) enclosing (M - G - T)/t^4, T = 1 - 3t + (57/2) t^2 + c3 t^3."""
    m = M_iv(t, lin)
    T = 1 - 3 * t + F(57, 2) * t ** 2 + c3 * t ** 3
    lo = F(m[0] - g[1], ONE) - T
    hi = F(m[1] - g[0], ONE) - T
    return lo / t ** 4, hi / t ** 4


def fl(x: F) -> float:
    """Display only: the fraction rounded to 10^-12 first, so that huge numerators cannot overflow a float."""
    return round(x * 10 ** 12) / 10 ** 12


TS = {j: F(1, 10 * 2 ** j) for j in JS}
GS = {j: G_iv(TS[j]) for j in JS}
C_NEW = F(-873, 2)
C_OLD = F(-921, 2)
new = {j: scaled(TS[j], GS[j][0], C_NEW) for j in JS}
old = {j: scaled(TS[j], GS[j][0], C_OLD) for j in JS}

a_fail = [j for j in JS if not (new[j][0] >= -BOUND and new[j][1] <= BOUND)]
b_fail = [j for j in SMALL if not (new[j][0] > 8500 and new[j][1] < 9500)]
c_fail = [j for j in SMALL if not (old[j][0] > BOUND or old[j][1] < -BOUND)]
a_ok, b_ok, c_ok = not a_fail, not b_fail, not c_fail


def band_violated(vals: dict) -> bool:
    """(b) is certified false at one point at least."""
    return any(vals[j][1] <= 8500 or vals[j][0] >= 9500 for j in SMALL)


k1 = {j: scaled(TS[j], GS[j][0], F(-436)) for j in SMALL}
k2 = {j: scaled(TS[j], GS[j][0], F(-437)) for j in SMALL}
k3 = {j: scaled(TS[j], GS[j][0], C_NEW, lin=F(0)) for j in JS}
controls = {
    "K1: (b) with -873/2 replaced by -436": not band_violated(k1),
    "K2: (b) with -873/2 replaced by -437": not band_violated(k2),
    "K3: (a) with 11/60 replaced by 0 in M": not any(v[0] > BOUND or v[1] < -BOUND for v in k3.values()),
}
cf = sum(1 for v in controls.values() if not v)

# cross-check against H86 (other arithmetic: round6_lib at 128 bits): the enclosures of (M - G - T)/t^4 with -921/2
# at t = 1/10, 1/20, 1/40, 1/80 must contain or meet the ones stored in results/H86.json
cross = {}
cross_ok = True
p86 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "H86.json")
h86 = json.load(open(p86))["run_detail"]["(M - G - T)/t^4, enclosures at the four points"]
for j in range(4):
    lo, hi = h86[str(TS[j])]
    mine = old[j]
    good = fl(mine[0]) <= hi * (1 + 1e-12) and fl(mine[1]) >= lo * (1 - 1e-12)
    cross_ok = cross_ok and good
    cross[str(TS[j])] = {"H86": lo, "here": fl(mine[0]), "agree to the printed precision": good}
# pi and exp against 128-bit values of round6_lib (integer comparison after truncation)
from round6_lib import P as P6, exp_iv, pi_iv, RI  # noqa: E402
pi6 = pi_iv()
sh = PP - P6
pi_ok = pi6.lo <= (PI[1] >> sh) + 1 and pi6.hi >= (PI[0] >> sh)
e6 = exp_iv(RI.of(F(7, 2)))
e7 = exp_pos(of_frac(F(7, 2)))
exp_ok = e6.lo <= (e7[1] >> sh) + 1 and e6.hi >= (e7[0] >> sh)
cross_ok = cross_ok and pi_ok and exp_ok

nonvac = all(new[j][1] - new[j][0] < F(1, 10 ** 6) for j in JS)
widths = {str(TS[j]): float(F(new[j][1] - new[j][0]).limit_denominator(10 ** 300)) for j in JS}


def show(d: dict) -> dict:
    return {str(TS[j]): [fl(v[0]), fl(v[1])] for j, v in d.items()}


ok = a_ok and b_ok and c_ok
detail = {
    "(M - G - T')/t^4 with -873/2, enclosures (display of exact rational ends)": show(new),
    "(M - G - T)/t^4 with -921/2 (the T of H86)": show(old),
    "(a) holds at j = 0..11": a_ok,
    "(a) failing j": a_fail,
    "(b) 8500 < value < 9500 at j = 6..11": b_ok,
    "(b) failing j": b_fail,
    "(b) the two points never explored before the statement was fixed (j = 10, 11)": show({j: new[j] for j in (10, 11)}),
    "(c) bound of H86 certified violated at j = 6..11": c_ok,
    "(c) failing j": c_fail,
    "G: number of terms": {str(TS[j]): GS[j][1] for j in JS},
    "enclosure widths": widths,
    "non-vacuity ok (all widths < 1e-6)": nonvac,
    "cross-check with results/H86.json": cross,
    "cross-check: pi and exp(7/2) agree with round6_lib": [pi_ok, exp_ok],
    "cross-checks ok": cross_ok,
    "control K1 values": show(k1),
    "control K2 values": show(k2),
    "control K3 values (j = 0..3)": show({j: k3[j] for j in range(4)}),
    "controls_hold(should be false)": controls,
    "statements_tried": 3 + len(controls),
}
emit("H87", ok, "t = 1/(10 * 2^j), j = 0..11", len(JS), cf, len(controls), T0, detail)
if not (cross_ok and nonvac and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
