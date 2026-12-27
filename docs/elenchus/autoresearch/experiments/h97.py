#!/usr/bin/env python3
"""H97 (round 9). a(n): coefficient of q^n in prod_{d=1..12} prod_{m>=1} (1 - q^(dm))^(e_d),
e = (24, 23, -14, -24, -24, -24, -24, -24, -24, -24, -24, -24) (the 'Deep Burn Candidate' of the dual-scale paper).
Statement: for every 400 <= n <= 2997, a(n) != 0 and a(n) has the sign of a(n+3); both signs occur among a(400), a(401), a(402).
Exact integers (round9_lib.eta_quotient_coeffs). One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time

from round5_lib import emit
from round9_lib import DEEP_BURN, eta_quotient_coeffs, eta_quotient_direct

T0 = time.time()
LO, HI = 400, 2997
A = eta_quotient_coeffs(DEEP_BURN, HI + 4)


def sg(x):
    return (x > 0) - (x < 0)


def periodic(p, lo=LO, hi=HI):
    return all(A[n] != 0 and sg(A[n]) == sg(A[n + p]) for n in range(lo, hi + 1))


both = {sg(A[n]) for n in (400, 401, 402)} == {1, -1}
ok = periodic(3) and both
controls = {"K1 period 2": periodic(2), "K2 all a(n) >= 0 on the range": all(A[n] >= 0 for n in range(LO, HI + 1))}
cf = sum(1 for v in controls.values() if not v)
P = eta_quotient_coeffs((-1,), 201)
pos = P[100] == 190569292 and P[200] == 3972999029388
second = eta_quotient_direct(DEEP_BURN, 301) == A[:301]
# reported, not part of the statement: from which n on the period-3 sign rule holds up to 2997, and the pattern
start = next(n0 for n0 in range(0, HI) if periodic(3, n0, HI))
pattern = {r: sg(A[next(n for n in (400, 401, 402) if n % 3 == r)]) for r in (0, 1, 2)}
zeros = [n for n in range(0, HI + 4) if A[n] == 0]
no14 = eta_quotient_coeffs(tuple(0 if i == 2 else v for i, v in enumerate(DEEP_BURN)), HI + 4)
detail = {"a(0..8)": [str(v) for v in A[:9]], "sign of a(n) by n mod 3 on the range": pattern,
          "least n0 such that the period-3 rule holds on [n0, 2997] (reported)": start,
          "indices with a(n) = 0 up to 3000": zeros[:10], "number of negative a(n), 0 <= n <= 3000": sum(1 for v in A if v < 0),
          "first negative coefficient at n": next(n for n, v in enumerate(A) if v < 0),
          "reported only: same rule for the quotient with e_3 = 0": all(no14[n] != 0 and sg(no14[n]) == sg(no14[n + 3]) for n in range(LO, HI + 1)),
          "positive control p(100), p(200)": pos, "second method (direct products) equal for n <= 300": second,
          "controls (True = perturbed statement still holds)": controls}
emit("H97", ok, "400 <= n <= 2997", HI - LO + 1, cf, len(controls), T0, detail)
if not (pos and second and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
