#!/usr/bin/env python3
"""H106 (round 9). theta(q) = sum_{m in Z} (-1)^m q^(m^2). Statement: for 1 <= n <= 3000 the coefficient of q^n in theta^4 is the n-th
Dirichlet coefficient of -8 (1 - 2^(1-s)) (1 - 2^(2-s)) zeta(s) zeta(s-1), i.e. -8 (sigma(n) - 6 sigma(n/2) + 8 sigma(n/4)), and in
theta^8 it is that of -16 (1 - 2^(4-s)) zeta(s) zeta(s-3), i.e. -16 (sigma_3(n) - 16 sigma_3(n/2)) (sigma of a non-integer is 0).
Exact integers. One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from math import gcd

from round5_lib import emit
from round9_lib import theta_signed

T0 = time.time()
N = 3001
TH = theta_signed(N)
SP = [(i, v) for i, v in enumerate(TH) if v]


def times_theta(a: list) -> list:
    out = [0] * N
    for i, v in SP:
        for j in range(N - i):
            if a[j]:
                out[i + j] += v * a[j]
    return out


POW = {1: TH}
for d in range(2, 9):
    POW[d] = times_theta(POW[d - 1])


def sigma(k: int, n) -> int:
    return sum(d ** k for d in range(1, n + 1) if n % d == 0)


S1 = [0] + [sigma(1, n) for n in range(1, N)]
S3 = [0] + [sigma(3, n) for n in range(1, N)]
h = lambda S, n, m: S[n // m] if n % m == 0 else 0
c4 = [0] + [-8 * (S1[n] - 6 * h(S1, n, 2) + 8 * h(S1, n, 4)) for n in range(1, N)]
c8 = [0] + [-16 * (S3[n] - 16 * h(S3, n, 2)) for n in range(1, N)]
bad4 = [n for n in range(1, N) if POW[4][n] != c4[n]]
bad8 = [n for n in range(1, N) if POW[8][n] != c8[n]]
ok = not bad4 and not bad8


def multiplicative(c: list):
    """First coprime pair (m, n), m, n >= 2, mn < N, with c(m) c(n) != c(1) c(mn); None if there is none."""
    for m in range(2, N):
        for n in range(m + 1, (N - 1) // m + 1):
            if gcd(m, n) == 1 and c[m] * c[n] != c[1] * c[m * n]:
                return (m, n)
    return None


m4, m6, m8 = multiplicative(POW[4]), multiplicative(POW[6]), multiplicative(POW[8])
controls = {"K1 the sixth power is multiplicative after normalisation": m6 is None,
            "K2 dimension 8 with 2^(3-s)": all(POW[8][n] == -16 * (S3[n] - 8 * h(S3, n, 2)) for n in range(1, N)),
            "K3 dimension 4 without (1 - 2^(2-s))": all(POW[4][n] == -8 * (S1[n] - 2 * h(S1, n, 2)) for n in range(1, N))}
cf = sum(1 for v in controls.values() if not v)
pos = m4 is None and m8 is None and POW[4][1:5] == [-8, 24, -32, 24] and POW[6][1] == -12 and POW[6][3] == -160 and POW[6][21] == -4608
detail = {"first failures (dimension 4, dimension 8)": [bad4[:3], bad8[:3]],
          "first coprime pair where the sixth power is not multiplicative": m6,
          "positive check: dimensions 4 and 8 multiplicative on all coprime pairs with product <= 3000; hand values": pos,
          "coefficients of theta^6 at 1, 3, 7, 21": [POW[6][n] for n in (1, 3, 7, 21)],
          "controls (True = perturbed statement still holds)": controls}
emit("H106", ok, "1 <= n <= 3000, dimensions 4 and 8", 2 * (N - 1), cf, len(controls), T0, detail)
if not (pos and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
