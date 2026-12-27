#!/usr/bin/env python3
"""H98 (round 9). a(n) as in H97 (the 'Deep Burn' eta quotient). Statement: 10^81 <= max(|a(999)|, |a(1000)|, |a(1001)|) <= 4 * 10^82.
Exact integers. One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time

from round5_lib import emit
from round9_lib import DEEP_BURN, eta_quotient_coeffs, eta_quotient_direct

T0 = time.time()
A = eta_quotient_coeffs(DEEP_BURN, 1103)


def window(c, lo=10 ** 81, hi=4 * 10 ** 82):
    return lo <= max(abs(A[c - 1]), abs(A[c]), abs(A[c + 1])) <= hi


ok = window(1000)
controls = {"K1 same window at n = 899..901": window(900), "K2 same window at n = 1099..1101": window(1100),
            "K3 window [10^60, 4*10^61] at n = 999..1001": window(1000, 10 ** 60, 4 * 10 ** 61)}
cf = sum(1 for v in controls.values() if not v)
P = eta_quotient_coeffs((-1,), 201)
pos = P[100] == 190569292 and P[200] == 3972999029388
second = eta_quotient_direct(DEEP_BURN, 301) == A[:301]
mx = {c: max(abs(A[c - 1]), abs(A[c]), abs(A[c + 1])) for c in (900, 1000, 1100)}
detail = {"a(999), a(1000), a(1001)": [str(A[n]) for n in (999, 1000, 1001)],
          "max as mantissa and decimal exponent": {c: [str(v)[:6], len(str(v)) - 1] for c, v in mx.items()},
          "predicted before the run": "about 6e81 (10^81.8)",
          "positive control p(100), p(200)": pos, "second method equal for n <= 300": second,
          "controls (True = perturbed statement still holds)": controls}
emit("H98", ok, "n = 999, 1000, 1001", 3, cf, len(controls), T0, detail)
if not (pos and second and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
