#!/usr/bin/env python3
"""H79 (round 6): rank of the coprime multiplication table of the coefficients of eta^46 on the
window a, b <= 200 (m <= 4 * 10^4), with the method of h66.py. Exact integers.
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE.

Calibration inside the run: the H66 window (a, b <= 100) must give rank 7 for n = 46 and rank 1
for n = 24; the doubled window must give rank 1 for n = 24."""
from __future__ import annotations

import random
import sys
import time
from math import gcd

from round5_lib import emit, eta_power, primes_upto, rank_int, rank_mod

T0 = time.time()
BIGP = [(1 << 61) - 1, (1 << 89) - 1]
P1_H66 = [5, 11, 17, 23, 31, 41, 47, 59, 67, 73, 83, 97]
P2_H66 = [7, 13, 19, 29, 37, 43, 53, 61, 71, 79, 89]


def alternate(lim: int) -> tuple[list[int], list[int]]:
    """Primes from 5 to lim, dealt alternately to P1 and P2 (the rule of H66)."""
    ps = [p for p in primes_upto(lim) if p >= 5]
    return ps[0::2], ps[1::2]


def smooth(primes: list[int], lim: int) -> list[int]:
    out = []
    for m in range(1, lim + 1):
        x = m
        for p in primes:
            while x % p == 0:
                x //= p
        if x == 1:
            out.append(m)
    return out


COEFF_CACHE: dict = {}


def coeff_fn(n: int, mmax: int):
    g = gcd(n, 24)
    step = 24 // g
    off = n // g
    kmax = (mmax - off) // step + 1
    key = (n, kmax)
    if key not in COEFF_CACHE:
        COEFF_CACHE[key] = eta_power(n, kmax + 1)
    p = COEFF_CACHE[key]

    def c(m: int) -> int:
        if m < off or (m - off) % step:
            return 0
        return p[(m - off) // step]
    return c


def table(n: int, rows: list[int], cols: list[int], mmax: int) -> list[list[int]]:
    c = coeff_fn(n, mmax)
    return [[c(a * b) for b in cols] for a in rows]


def ranks(mat: list[list[int]]) -> list[int]:
    return [rank_int(mat)] + [rank_mod(mat, p) for p in BIGP]


# the rule reproduces the H66 lists on the H66 window
p1_100, p2_100 = alternate(100)
rule_ok = (p1_100 == P1_H66 and p2_100 == P2_H66)
A1, B1 = smooth(p1_100, 100), smooth(p2_100, 100)
P1, P2 = alternate(200)
A2, B2 = smooth(P1, 200), smooth(P2, 200)
MMAX = 40000

r46_h66 = ranks(table(46, A1, B1, 10000))
r24_h66 = ranks(table(24, A1, B1, 10000))
r44_h66 = ranks(table(44, A1, B1, 10000))
m46 = table(46, A2, B2, MMAX)
r46 = ranks(m46)
r24 = ranks(table(24, A2, B2, MMAX))
r44 = ranks(table(44, A2, B2, MMAX))
# transposed elimination as a second pass on the main table
r46_t = rank_int([list(col) for col in zip(*m46)])

calib = (rule_ok and r46_h66 == [7, 7, 7] and r24_h66 == [1, 1, 1] and r24 == [1, 1, 1])
consistent = (len(set(r46)) == 1 and r46_t == r46[0])
ok = calib and consistent and r46[0] == 7

random.seed(20261226)
rnd = [[(random.randint(-10 ** 6, 10 ** 6) if v != 0 else 0) for v in row] for row in m46]
r_rnd = rank_int(rnd)
nonzero_rows = sum(1 for row in m46 if any(row))
nonzero_cols = sum(1 for col in zip(*m46) if any(col))
controls = {
    "rank <= 6 for n = 46 on the doubled window": r46[0] <= 6,
    "rank 7 for n = 44 on the H66 window (H66 measured 4)": r44_h66[0] == 7,
    "rank 7 for n = 44 on the doubled window": r44[0] == 7,
    "rank <= 7 for a pseudo-random matrix with the zero pattern of n = 46 (doubled window)": r_rnd <= 7,
}
cf = sum(1 for v in controls.values() if not v)
detail = {
    "P1 (to 199)": P1, "P2 (to 199)": P2,
    "the alternation rule reproduces the H66 lists up to 97": rule_ok,
    "A": A2, "B": B2, "matrix_shape": [len(A2), len(B2)],
    "nonzero rows, columns of the n = 46 table": [nonzero_rows, nonzero_cols],
    "largest index used": max(A2) * max(B2), "coefficients computed for m up to": MMAX,
    "rank n = 46, doubled window [over Q, mod 2^61-1, mod 2^89-1]": r46,
    "rank n = 46, doubled window, transposed elimination": r46_t,
    "calibration: rank n = 46 on the H66 window": r46_h66,
    "calibration: rank n = 24 on the H66 window": r24_h66,
    "calibration: rank n = 24 on the doubled window": r24,
    "rank n = 44 on the H66 window": r44_h66, "rank n = 44 on the doubled window": r44,
    "rank of the pseudo-random matrix with the same zero pattern": r_rnd,
    "predicted": 7, "measured": r46[0], "calibration_ok": calib,
    "controls_hold(should be false)": controls,
    "statements_tried": 1 + len(controls),
}
emit("H79", ok, f"n = 46, a, b <= 200 ({len(A2)} x {len(B2)}), m <= {MMAX}", len(A2) * len(B2),
     cf, len(controls), T0, detail)
if not (calib and consistent and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
