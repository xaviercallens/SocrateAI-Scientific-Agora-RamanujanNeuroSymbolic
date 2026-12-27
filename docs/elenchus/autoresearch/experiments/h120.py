#!/usr/bin/env python3
"""H120 (round 10). Triangular lattice, norm m^2 + mk + k^2 = n: S(n) = sum cos(2 pi (m - k)/3) = c_0 - (c_1 + c_2)/2 (counts by m - k mod 3).
Statement for n <= 2000: S(n) = (3 r_A(n/3) - r_A(n))/2 = coefficient of q^n in prod (1 - q^j)^3/(1 - q^(3j)), r_A(n) = 6 sum_{d|n} chi_-3(d),
and S(n) = c_0 - c_1 (honeycomb crystal seen from a + site). One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import ballA, divisor_twist, chi3

T0 = time.time()
N = 2000
c = [[0, 0, 0] for _ in range(N + 1)]
for a, b, n in ballA(N):
    c[n][(a - b) % 3] += 1
S = [F(2 * v[0] - v[1] - v[2], 2) for v in c]
rA = [6 * v for v in divisor_twist(chi3, N + 1)]
rA[0] = 1
enum_r = all(sum(c[n]) == rA[n] for n in range(N + 1))


def third(n: int) -> int:
    return rA[n // 3] if n % 3 == 0 else 0


def product(e3: int) -> list:
    s = [1] + [0] * N
    for j in range(1, N + 1):
        for _ in range(3):
            for i in range(N, j - 1, -1):
                s[i] -= s[i - j]
    for j in range(3, N + 1, 3):
        for _ in range(e3):
            for i in range(j, N + 1):
                s[i] += s[i - j]
    return s


R = range(1, N + 1)
pr = product(1)
ok_formula = all(S[n] == F(3 * third(n) - rA[n], 2) for n in R)
ok_prod = all(S[n] == pr[n] for n in R)
ok_honey = all(S[n] == c[n][0] - c[n][1] for n in R)
dir_ok = all(S[n] == -3 * (rA[n] // 6) + 9 * (third(n) // 6) for n in R)
ok = enum_r and ok_formula and ok_prod and ok_honey
controls = {"K1 (3 r_A(n/3) + r_A(n))/2": all(S[n] == F(3 * third(n) + rA[n], 2) for n in R),
            "K2 the product with (1 - q^(3j))^2 in the denominator": all(S[n] == product(2)[n] for n in range(1, 13)) and S[1:] == product(2)[1:],
            "K3 honeycomb with charges +1, +1": all(S[n] == c[n][0] + c[n][1] for n in R)}
cf = sum(1 for v in controls.values() if not v)
detail = {"S(1..12)": [str(v) for v in S[1:13]], "enumeration reproduces r_A = 6 sum chi_-3(d)": enum_r,
          "formula": ok_formula, "product": ok_prod, "honeycomb crystal from a + site": ok_honey,
          "S(n) = -3 e(n) + 9 e(n/3), e = r_A/6 (the series 3 (3^(1-s) - 1) zeta(s) L(s, chi_-3))": dir_ok,
          "controls (True = perturbed statement still holds)": controls}
emit("H120", ok and dir_ok, "1 <= n <= 2000", 3 * N, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not (ok and dir_ok):
    sys.exit(2)
