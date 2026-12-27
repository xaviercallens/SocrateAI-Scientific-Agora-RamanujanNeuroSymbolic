#!/usr/bin/env python3
"""H124 (round 10). Stripe orders of Z^4: a_k(n) = sum_{|v|^2 = n} (-1)^(v_1 + ... + v_k) = [q^n] theta_3^(4-k) theta_4^k, n <= 5000.
Statement: a_2(n) = a_4(n/2); a_1(n) = 4 chi_-4(n) sigma(n) = -a_3(n) for n odd; for n = 2^j u: a_1 = a_3 = 0 (j = 1), -8 sigma(u) (j = 2),
24 sigma(u) (j >= 3); a_1 = coefficients of 4 L(s) L(s-1) + 8 X^2 (4X - 1)(1 - 2X) zeta(s) zeta(s-1), X = 2^(-s); a_1(4u)/a_1(u) takes both
values -2 and 2 for odd u. Exact integer series; a brute-force enumeration of Z^4 checks the series for n <= 40. One JSON line."""
import sys
import time
from itertools import product

from round5_lib import emit, spow
from round10_lib import theta3, theta4, mul, sigma_k, chi4, odd_part

T0 = time.time()
N = 5000
M1 = N + 1
t3, t4 = theta3(M1), theta4(M1)
a = {k: mul(spow(t3, 4 - k, M1), spow(t4, k, M1), M1) for k in range(5)}
s1 = sigma_k(1, M1)
# brute force for n <= 40
B = 40
bf = {k: [0] * (B + 1) for k in range(5)}
for v in product(range(-6, 7), repeat=4):
    n = sum(c * c for c in v)
    if n <= B:
        for k in range(5):
            bf[k][n] += -1 if sum(v[:k]) % 2 else 1
bf_ok = all(bf[k] == a[k][:B + 1] for k in range(5))
R = range(1, M1)


def a1_formula(n: int, plain: bool = False, always8: bool = False) -> int:
    j, u = odd_part(n)
    if j == 0:
        return 4 * (1 if plain else chi4(n)) * s1[n]
    if j == 1:
        return 0
    if j == 2 or always8:
        return -8 * s1[u]
    return 24 * s1[u]


ok_a2 = all(a[2][n] == (a[4][n // 2] if n % 2 == 0 else 0) for n in R)
ok_a1 = all(a[1][n] == a1_formula(n) for n in R)
ok_a3 = all(a[3][n] == (-a[1][n] if n % 2 else a[1][n]) for n in R)
# Dirichlet form
LL = [0] * M1                                         # coefficients of L(s) L(s-1)
for d in range(1, M1):
    if chi4(d):
        for m in range(d, M1, d):
            LL[m] += chi4(d) * chi4(m // d) * (m // d)
poly = [0, 0, -8, 48, -64]                            # 8 X^2 (4X - 1)(1 - 2X)
second = [sum(c * (s1[n >> j] if n % (1 << j) == 0 else 0) for j, c in enumerate(poly)) for n in range(M1)]
dir_ok = all(a[1][n] == 4 * LL[n] + second[n] for n in R)
diff_ok = all(a[1][n] - a[3][n] == 8 * LL[n] for n in R)
ratios = sorted({a[1][4 * u] // a[1][u] for u in range(1, N // 4 + 1, 2) if a[1][4 * u] % a[1][u] == 0})
ok = bf_ok and ok_a2 and ok_a1 and ok_a3 and dir_ok and ratios == [-2, 2]
controls = {"K1 a_1(n) = 4 sigma(n) for n odd": all(a[1][n] == a1_formula(n, plain=True) for n in R),
            "K2 a_1(n) = -8 sigma(u) for all j >= 2": all(a[1][n] == a1_formula(n, always8=True) for n in R),
            "K3 a_2(n) = a_4(n)": all(a[2][n] == a[4][n] for n in R)}
cf = sum(1 for v in controls.values() if not v)
detail = {"a_1(1..16)": a[1][1:17], "a_3(1..16)": a[3][1:17], "a_2(1..8)": a[2][1:9], "brute force = series for n <= 40": bf_ok,
          "parts (a_2, a_1, a_3)": [ok_a2, ok_a1, ok_a3], "a_1 = 4 LL + 8 X^2 (4X - 1)(1 - 2X) zeta zeta, coefficientwise": dir_ok,
          "a_1 - a_3 = 8 * coefficients of L(s) L(s-1)": diff_ok, "values of a_1(4u)/a_1(u), u odd": ratios,
          "controls (True = perturbed statement still holds)": controls}
emit("H124", ok, "1 <= n <= 5000, k = 1..4", 4 * N, cf, len(controls), T0, detail)
if not (diff_ok and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
