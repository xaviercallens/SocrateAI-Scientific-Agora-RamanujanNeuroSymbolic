#!/usr/bin/env python3
"""H128 (round 10). Twelve squares: r_12(n) = 8 sigma_5(n) - 512 sigma_5(n/4) + 16 c(n), sum c(n) q^n = q prod (1 - q^(2j))^12, n <= 3000;
c(n) = 0 for n even; c multiplicative on coprime pairs with mn <= 3000. Exact integer series. One JSON line."""
import sys
import time
from math import gcd

from round5_lib import emit, spow, euler_series
from round10_lib import r_list, sigma_k, dil

T0 = time.time()
N = 3000
M1 = N + 1
r12 = r_list(12, M1)
s5 = sigma_k(5, M1)
eta2_12 = spow(dil(euler_series(M1), 2, M1), 12, M1)
c = [0] + eta2_12[:N]
eta1_12 = spow(euler_series(M1), 12, M1)
cbad = [0] + eta1_12[:N]
R = range(1, M1)
eis = lambda n: 8 * s5[n] - (512 * s5[n // 4] if n % 4 == 0 else 0)
ok_formula = all(r12[n] == eis(n) + 16 * c[n] for n in R)
ok_even = all(c[n] == 0 for n in range(2, M1, 2))
pairs = [(m, n) for m in range(2, 55) for n in range(m + 1, N // m + 1) if gcd(m, n) == 1]
ok_mult = all(c[m * n] == c[m] * c[n] for m, n in pairs)
ok = ok_formula and ok_even and ok_mult
controls = {"K1 8 sigma_5(n) - 512 sigma_5(n/4) alone": all(r12[n] == eis(n) for n in R),
            "K2 16 c(n) replaced by 16 times the coefficients of q prod (1 - q^j)^12": all(r12[n] == eis(n) + 16 * cbad[n] for n in R),
            "K3 r_12(n)/24 multiplicative on the same pairs": all(r12[m * n] * 24 == r12[m] * r12[n] for m, n in pairs)}
cf = sum(1 for v in controls.values() if not v)
detail = {"r_12(1..6)": r12[1:7], "c(1..15)": c[1:16], "formula": ok_formula, "c vanishes at even n": ok_even,
          "coprime pairs tested": len(pairs), "c multiplicative": ok_mult, "controls (True = perturbed statement still holds)": controls}
emit("H128", ok, "1 <= n <= 3000", N + len(pairs), cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
