#!/usr/bin/env python3
"""H129 (round 10). Ramanujan's formula for 24 squares, n <= 2000:
r_24(n) = (16/691) sigma*_11(n) + (128/691) ((-1)^(n-1) 259 tau(n) - 512 tau(n/2)),
sigma*_11(n) = sigma_11(n) for n odd, (sum of d^11 over even divisors) - (sum over odd divisors) for n even. Exact. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit, tau_list
from round10_lib import r_list

T0 = time.time()
N = 2000
M1 = N + 1
r24 = r_list(24, M1)
tau = tau_list(M1)
star = [0] * M1
plain = [0] * M1
for d in range(1, M1):
    d11 = d ** 11
    for m in range(d, M1, d):
        plain[m] += d11
        star[m] += d11 if (m % 2 or d % 2 == 0) else -d11


def formula(n: int, k: int = 259, half: bool = True, sig: list = star) -> F:
    t2 = tau[n // 2] if (n % 2 == 0 and half) else 0
    return F(16 * sig[n] + 128 * ((1 if n % 2 else -1) * k * tau[n] - 512 * t2), 691)


R = range(1, M1)
ok = all(r24[n] == formula(n) for n in R)
controls = {"K1 259 replaced by 258": all(r24[n] == formula(n, 258) for n in R),
            "K2 the term -512 tau(n/2) dropped": all(r24[n] == formula(n, 259, False) for n in R),
            "K3 sigma*_11 replaced by sigma_11": all(r24[n] == formula(n, 259, True, plain) for n in R)}
cf = sum(1 for v in controls.values() if not v)
detail = {"r_24(1..5)": r24[1:6], "share of tau in r_24(1) = 48": str(F(128 * 259, 691) / 48),
          "first n where each control fails": {k: next(n for n in R if r24[n] != f(n)) for k, f in
                                               (("K1", lambda n: formula(n, 258)), ("K2", lambda n: formula(n, 259, False)), ("K3", lambda n: formula(n, 259, True, plain)))},
          "controls (True = perturbed statement still holds)": controls}
emit("H129", ok, "1 <= n <= 2000", N, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
