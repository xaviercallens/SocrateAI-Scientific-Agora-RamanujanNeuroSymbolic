#!/usr/bin/env python3
"""H125 (round 10). Single-stripe order of Z^4. By H124, Z_1(s) = 4 L(s) L(s-1) + 8 X^2 (4X - 1)(1 - 2X) zeta(s) zeta(s-1), X = 2^(-s),
L = L(., chi_-4). Z_1(s) = 0 iff R(s) = -1, R = 2 X^2 (4X - 1)/(1 - X) * prod_{p = 3 mod 4} h_p(p^(-s)), h_p(y) = (1+y)(1+py)/((1-y)(1-py)).
h_p has non-negative Taylor coefficients, |4X - 1| <= 1 + 4x, |1/(1 - X)| <= 1/(1 - x), so |R(sigma + it)| <= M_1(sigma) with
M_1(sigma) = 2 x^2 (1 + 4x)(1 - 2x) zeta(sigma) zeta(sigma - 1)/(L(sigma) L(sigma - 1)), x = 2^(-sigma).
Statement: M_1(23/10) < 1 < M_1(43/20); consequently no zero with Re s >= 2.3 (M_1 decreases: each factor of the product form does).
Certified: the two inequalities (rational intervals); exactly, the signs of the Taylor coefficients; two assembly checks at sigma = 5.
The implication itself is the argument above, not a computation. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit, primes_upto, spow
from round6_lib import RI
from round10_lib import npow, zeta_iv, lchi4_iv, ratio_coeffs, theta3, theta4, mul

T0 = time.time()
CACHE = {}


def parts(s: F) -> dict:
    if s not in CACHE:
        CACHE[s] = {"z": zeta_iv(s), "z1": zeta_iv(s - 1), "L": lchi4_iv(s), "L1": lchi4_iv(s - 1)}
    return CACHE[s]


def M1(s: F, variant: bool = False) -> RI:
    p = parts(s)
    x = npow(2, s)
    one = RI.of(1)
    if variant:      # K3 as written in the hypothesis file: (1 + 2x) in place of (1 - 2x), zeta and L exchanged at sigma - 1
        return x * x * 2 * (one + x * 4) * (one + x * 2) * p["z"] * p["L1"] / (p["L"] * p["z1"])
    return x * x * 2 * (one + x * 4) * (one - x * 2) * p["z"] * p["z1"] / (p["L"] * p["L1"])


v230, v215, v240, v220 = M1(F(23, 10)), M1(F(43, 20)), M1(F(24, 10)), M1(F(22, 10))
ok = v230.lt(F(1)) and v215.gt(F(1))
k3 = M1(F(23, 10), True)
controls = {"K1 M_1(2.15) < 1": not v215.gt(F(1)), "K2 1 < M_1(2.4)": not v240.lt(F(1)),
            "K3 M_1(2.3) < 1 with (1 + 2x) for (1 - 2x) and zeta, L exchanged at sigma - 1": not k3.gt(F(1))}
cf = sum(1 for v in controls.values() if not v)
P3 = [p for p in primes_upto(1999) if p % 4 == 3]
hp_ok = all(all(v >= 0 for v in ratio_coeffs([1, p + 1, p], [1, -(p + 1), p], 40)) for p in P3 if p < 200)
# assembly at sigma = 5
S5 = F(5)
p5 = parts(S5)
x5 = npow(2, S5)
one = RI.of(1)
NS = 4000
a1 = mul(spow(theta3(NS + 1), 3, NS + 1), theta4(NS + 1), NS + 1)
ds = RI.of(0)
for n in range(1, NS + 1):
    if a1[n]:
        ds = ds + npow(n, S5) * a1[n]
tail = F(12, NS * NS)                    # |a_1(n)| <= r_4(n) <= 24 sigma(n) <= 24 n^2, sum_{n > NS} 24 n^(-3) <= 12/NS^2
ds = RI(ds.lo - RI.of(tail).hi, ds.hi + RI.of(tail).hi)
closed = p5["L"] * p5["L1"] * 4 + x5 * x5 * 8 * (x5 * 4 - one) * (one - x5 * 2) * p5["z"] * p5["z1"]
asm1 = ds.overlaps(closed)
prod = x5 * x5 * 2 * (one + x5 * 4) / (one - x5)
for p in P3:
    y = npow(p, S5)
    y1 = npow(p, S5 - 1)
    prod = prod * ((one + y) * (one + y1)) / ((one - y) * (one - y1))
tol = RI.span(F(999999, 1000000), F(1000001, 1000000))
asm2 = (prod * tol).overlaps(M1(S5))
nonvac = (v230.hi - v230.lo) * 10 ** 6 < v230.lo and (v215.hi - v215.lo) * 10 ** 6 < v215.lo
detail = {"M_1(2.15), M_1(2.2), M_1(2.3), M_1(2.4) (display of the enclosures)": [v215.fl(), v220.fl(), v230.fl(), v240.fl()],
          "hand estimates written before the run": "M_1(2.3) about 0.64, M_1(2.2) about 1.09, M_1(2.15) about 1.55",
          "K3 value (display)": k3.fl(),
          "K3 comment": "K3 was badly designed: exchanging zeta and L at sigma - 1 makes the bound smaller (compare the K3 value with M_1(2.3)), "
                        "so the perturbed inequality is true for a trivial reason. It is counted as a control that did not fail.",
          "coefficients of h_p non-negative (p = 3 mod 4, p < 200, first 40)": hp_ok,
          "assembly: Dirichlet series of a_1 at 5 (n <= 4000, tail 12/4000^2) overlaps the closed form": asm1,
          "Dirichlet series at 5 (display)": ds.fl(), "closed form at 5 (display)": closed.fl(),
          "assembly: M_1(5) overlaps its product form (p < 2000, tolerance 1e-6)": asm2,
          "non-vacuity: relative width of the enclosures below 1e-6": nonvac,
          "controls (True = perturbed statement still holds)": controls}
emit("H125", ok, "sigma = 2.15, 2.2, 2.3, 2.4; assembly at 5", 4, cf, len(controls), T0, detail)
if not (hp_ok and asm1 and asm2 and nonvac and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
