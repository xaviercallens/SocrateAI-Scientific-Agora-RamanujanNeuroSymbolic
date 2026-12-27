#!/usr/bin/env python3
"""H101 (round 9). F(s) = A(s) + B(s), A = -16 (1 - 2^(3-s)) L(s) zeta(s-2), B = 4 (1 - 2^(1-s)) zeta(s) L(s-2), L = L(., chi_-4).
M(sigma) = (1 - 2^(1-sigma)) (1 - 2^(2-sigma))^2 zeta(sigma-2) L(sigma) / ((1 - 2^(3-sigma)) (1 - 2^(-sigma))^2 L(sigma-2) zeta(sigma)).
Statement: M(3.48) < 4 < M(3.46), and consequently F(s) != 0 for Re s >= 3.48.

What the run certifies (rational intervals, round6_lib): the two inequalities; exactly, that the Taylor coefficients of
f_2(x) = (1-2x)(1-4x)/((1-8x)(1-x)) (first 60) and of g_p(y) = (1-y)(1+p^2 y)/((1+y)(1-p^2 y)) (p = 3 mod 4, p < 200, first 40)
are non-negative; and two assembly checks at sigma = 5 against Euler products truncated at p < 2000 (tail factor within 1 +- 1e-6):
-A(5)/B(5) * Q(5) = 4 and M(5) = f_2(2^-5) prod g_p(p^-5).
What it does not compute: the implication. It is the argument: for Re s > 3, F(s) = 0 iff Q(s) = 4, where
Q(s) = f_2(2^-s) prod_{p = 3 mod 4} g_p(-p^-s); non-negative coefficients give |Q(sigma + it)| <= f_2(2^-sigma) prod g_p(p^-sigma) = M(sigma),
and M decreases in sigma for the same reason.
zeta by Euler-Maclaurin (round6_lib.zeta_and_deriv); L(s) = sum_k ((4k+1)^-s - (4k+3)^-s) = (partial sum to K) + T, where the tail
T = a_0 - a_1 + a_2 - ... with a_j = (4K + 1 + 2j)^-s positive, decreasing and convex in j, so that a_0/2 <= T <= a_0/2 + (a_0 - a_1)/2
(2T = a_0 + sum (-1)^j d_j with d_j = a_j - a_(j+1) positive and decreasing).
One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit, primes_upto
from round6_lib import RI, exp_iv, logn, zeta_and_deriv

T0 = time.time()
PAIRS = [(8, 12)]
KL = 3000


def npow(n: int, s: F) -> RI:
    """n^(-s)."""
    return exp_iv(-(RI.of(s) * logn(n)))


def Lchi(s: F) -> RI:
    lo = RI.of(0)
    for k in range(KL):
        lo = lo + (npow(4 * k + 1, s) - npow(4 * k + 3, s))
    a, a1 = npow(4 * KL + 1, s), npow(4 * KL + 3, s)
    half = RI.of(F(1, 2))
    low = lo + a * half
    upp = low + (a - a1) * half
    return RI(low.lo, upp.hi)


def zeta(s: F) -> RI:
    return zeta_and_deriv(RI.of(s), PAIRS)[0]


def two(e: F, s: F) -> RI:
    """1 - 2^(e - s)."""
    return RI.of(1) - npow(2, s - e)


CACHE = {}


def parts(s: F) -> dict:
    if s not in CACHE:
        CACHE[s] = {"z": zeta(s), "z2": zeta(s - 2), "L": Lchi(s), "L2": Lchi(s - 2)}
    return CACHE[s]


def M(s: F, power: int = 2) -> RI:
    p = parts(s)
    t2 = two(F(2), s)
    num = two(F(1), s) * (t2 * t2 if power == 2 else t2) * p["z2"] * p["L"]
    t0 = two(F(0), s)
    den = two(F(3), s) * t0 * t0 * p["L2"] * p["z"]
    return num / den


m348, m346, m344, m350 = M(F(348, 100)), M(F(346, 100)), M(F(344, 100)), M(F(350, 100))
ok = m348.lt(F(4)) and m346.gt(F(4))
controls = {"K1 M(3.44) < 4": not m344.gt(F(4)), "K2 M(3.5) > 4": not m350.lt(F(4)),
            "K3 M(3.48) < 4 with (1 - 2^(2-sigma)) to the first power": not M(F(348, 100), 1).gt(F(4))}
cf = sum(1 for v in controls.values() if not v)


# exact coefficient signs
def coeffs(num: list, den: list, n: int) -> list:
    c = []
    for i in range(n):
        v = F(num[i] if i < len(num) else 0) - sum(den[j] * c[i - j] for j in range(1, min(i, len(den) - 1) + 1))
        c.append(v / den[0])
    return c


f2 = coeffs([1, -6, 8], [1, -9, 8], 60)
f2_ok = all(v >= 0 for v in f2) and f2[1:5] == [3, 27, 219, 1755] and all(f2[k] == F(3 * (8 ** k - 1), 7) for k in range(1, 60))
P3 = [p for p in primes_upto(1999) if p % 4 == 3]
gp_ok = all(all(v >= 0 for v in coeffs([1, p * p - 1, -p * p], [1, 1 - p * p, -p * p], 40)) for p in P3 if p < 200)

# assembly checks at sigma = 5
S5 = F(5)
p5 = parts(S5)
A5 = RI.of(-16) * two(F(3), S5) * p5["L"] * p5["z2"]
B5 = RI.of(4) * two(F(1), S5) * p5["z"] * p5["L2"]
one = RI.of(1)
f2_at = (two(F(1), S5) * two(F(2), S5)) / (two(F(3), S5) * two(F(0), S5))
Q5 = f2_at
M5 = f2_at
for p in P3:
    y = npow(p, S5)
    y2 = npow(p, S5 - 2)
    Q5 = Q5 * ((one + y) * (one - y2)) / ((one - y) * (one + y2))
    M5 = M5 * ((one - y) * (one + y2)) / ((one + y) * (one - y2))
tol = RI.span(F(999999, 1000000), F(1000001, 1000000))
asm1 = ((RI.of(0) - A5 / B5) * Q5 * tol).contains(F(4))
asm2 = (M5 * tol).overlaps(M(S5))
nonvac = (m346.hi - m346.lo) * 10 ** 6 < m346.lo and (m348.hi - m348.lo) * 10 ** 6 < m348.lo
detail = {"M(3.44), M(3.46), M(3.48), M(3.50) (display of the enclosures)": [m344.fl(), m346.fl(), m348.fl(), m350.fl()],
          "predicted before the run": "M(3.48) about 3.93, M(3.46) about 4.14",
          "coefficients of f_2 non-negative and equal to 3(8^k - 1)/7 (first 60)": f2_ok,
          "coefficients of g_p non-negative (p = 3 mod 4, p < 200, first 40)": gp_ok,
          "assembly: -A(5)/B(5) Q(5) contains 4 (Euler product to p < 2000)": asm1,
          "assembly: M(5) overlaps its product form": asm2, "M(5) (display)": M(S5).fl(),
          "non-vacuity: relative width of the enclosures below 1e-6": nonvac,
          "controls (True = perturbed statement still holds)": controls}
emit("H101", ok, "sigma = 3.44, 3.46, 3.48, 3.50; assembly at 5", 4, cf, len(controls), T0, detail)
if not (f2_ok and gp_ok and asm1 and asm2 and nonvac and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
