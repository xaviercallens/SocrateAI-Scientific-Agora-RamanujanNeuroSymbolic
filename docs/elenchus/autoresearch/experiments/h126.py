#!/usr/bin/env python3
"""H126 (round 10). Epstein zeta function of Z^6: Z(s) = sum r_6(n) n^(-s) = 16 zeta(s-2) L(s) - 4 zeta(s) L(s-2), L = L(., chi_-4) (Jacobi).
Z(s) = 0 iff Q'(s) = 1/4, Q' = ((1 - X)/(1 - 4X)) prod_{p = 3 mod 4} g_p(p^(-s)), g_p(y) = (1-y)(1+p^2 y)/((1+y)(1-p^2 y)), X = 2^(-s).
1/g_p(y) = g_p(-y) and g_p has non-negative Taylor coefficients (checked exactly below), so
|1/Q'(sigma + it)| <= M_0(sigma) = (1 + 4x)/(1 - x) prod g_p(p^(-sigma)) = (1+4x)(1-4x) zeta(sigma-2) L(sigma)/((1-x)^2 zeta(sigma) L(sigma-2)).
Statement: M_0(67/20) < 4 < M_0(33/10); consequently no zero with Re s >= 3.35. The implication is the argument above. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit, primes_upto
from round6_lib import RI
from round10_lib import npow, zeta_iv, lchi4_iv, ratio_coeffs, r_list, chi4

T0 = time.time()
CACHE = {}


def parts(s: F) -> dict:
    if s not in CACHE:
        CACHE[s] = {"z": zeta_iv(s), "z2": zeta_iv(s - 2), "L": lchi4_iv(s), "L2": lchi4_iv(s - 2)}
    return CACHE[s]


def M0(s: F, variant: bool = False) -> RI:
    p = parts(s)
    x = npow(2, s)
    one = RI.of(1)
    pre = (one + x * 4) * (one - x * 4) / ((one - x) * (one - x))
    if variant:
        return pre * p["z2"] * p["z"] / (p["L"] * p["L2"])
    return pre * p["z2"] * p["L"] / (p["z"] * p["L2"])


v335, v330, v345, v340 = M0(F(67, 20)), M0(F(33, 10)), M0(F(69, 20)), M0(F(34, 10))
ok = v335.lt(F(4)) and v330.gt(F(4))
k3 = M0(F(67, 20), True)
controls = {"K1 M_0(3.3) < 4": not v330.gt(F(4)), "K2 4 < M_0(3.45)": not v345.lt(F(4)),
            "K3 M_0(3.35) < 4 with L(sigma)/zeta(sigma) inverted": not k3.gt(F(4))}
cf = sum(1 for v in controls.values() if not v)
# exact: Jacobi's formula against theta_3^6
NJ = 3000
r6 = r_list(6, NJ + 1)
jac = [0] * (NJ + 1)
for d in range(1, NJ + 1):
    for m in range(d, NJ + 1, d):
        jac[m] += 16 * chi4(m // d) * d * d - 4 * chi4(d) * d * d
jac_ok = all(r6[n] == jac[n] for n in range(1, NJ + 1))
P3 = [p for p in primes_upto(1999) if p % 4 == 3]
gp_ok = all(all(v >= 0 for v in ratio_coeffs([1, p * p - 1, -p * p], [1, 1 - p * p, -p * p], 40)) for p in P3 if p < 200)
S5 = F(5)
p5 = parts(S5)
x5 = npow(2, S5)
one = RI.of(1)
ds = RI.of(0)
for n in range(1, NJ + 1):
    ds = ds + npow(n, S5) * r6[n]
tail = F(33, 2 * NJ * NJ)       # r_6(n) <= 20 sigma_2(n) <= 20 zeta(2) n^2 <= 33 n^2; sum_{n > NJ} 33 n^(-3) <= 33/(2 NJ^2)
ds = RI(ds.lo, ds.hi + RI.of(tail).hi)
closed = p5["z2"] * p5["L"] * 16 - p5["z"] * p5["L2"] * 4
asm1 = ds.overlaps(closed)
prod = (one + x5 * 4) / (one - x5)
for p in P3:
    y = npow(p, S5)
    y2 = npow(p, S5 - 2)
    prod = prod * ((one - y) * (one + y2)) / ((one + y) * (one - y2))
tol = RI.span(F(999999, 1000000), F(1000001, 1000000))
asm2 = (prod * tol).overlaps(M0(S5))
nonvac = (v335.hi - v335.lo) * 10 ** 6 < v335.lo and (v330.hi - v330.lo) * 10 ** 6 < v330.lo
detail = {"M_0(3.3), M_0(3.35), M_0(3.4), M_0(3.45) (display of the enclosures)": [v330.fl(), v335.fl(), v340.fl(), v345.fl()],
          "hand estimates written before the run": "M_0(3.4) about 3.35, M_0(3.35) about 3.76, M_0(3.3) about 4.23",
          "K3 value (display)": k3.fl(), "Jacobi's formula for r_6(n), n <= 3000": jac_ok,
          "coefficients of g_p non-negative (p = 3 mod 4, p < 200, first 40)": gp_ok,
          "assembly: Dirichlet series of r_6 at 5 overlaps 16 zeta(3) L(5) - 4 zeta(5) L(3)": asm1,
          "assembly: M_0(5) overlaps its product form (p < 2000, tolerance 1e-6)": asm2,
          "non-vacuity: relative width of the enclosures below 1e-6": nonvac,
          "controls (True = perturbed statement still holds)": controls}
emit("H126", ok, "sigma = 3.3, 3.35, 3.4, 3.45; assembly at 5", 4, cf, len(controls), T0, detail)
if not (jac_ok and gp_ok and asm1 and asm2 and nonvac and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
