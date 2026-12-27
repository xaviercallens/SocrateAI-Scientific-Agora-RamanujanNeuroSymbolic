#!/usr/bin/env python3
"""H82 (round 6): rank of the coprime multiplication table of the coefficients of eta^46 on the
window a, b <= 300 (m <= 9 * 10^4), with the method of h66.py and h79.py. Exact integers.
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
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


CACHE: dict = {}


def coeff_fn(n: int, mmax: int):
    g = gcd(n, 24)
    step = 24 // g
    off = n // g
    kmax = (mmax - off) // step + 1
    if n not in CACHE or len(CACHE[n]) < kmax + 1:
        CACHE[n] = eta_power(n, kmax + 1)
    p = CACHE[n]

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


p1_100, p2_100 = alternate(100)
rule_ok = (p1_100 == P1_H66 and p2_100 == P2_H66)
MMAX = 90000
P1, P2 = alternate(300)
A3, B3 = smooth(P1, 300), smooth(P2, 300)
p1_200, p2_200 = alternate(200)
A2, B2 = smooth(p1_200, 200), smooth(p2_200, 200)
prefix_ok = (P1[:len(p1_200)] == p1_200 and P2[:len(p2_200)] == p2_200)

m46 = table(46, A3, B3, MMAX)
r46 = ranks(m46)
r46_t = rank_int([list(col) for col in zip(*m46)])
r46_200 = ranks(table(46, A2, B2, MMAX))
r24 = ranks(table(24, A3, B3, MMAX))
r44 = ranks(table(44, A3, B3, MMAX))
calib = rule_ok and prefix_ok and r46_200 == [8, 8, 8] and r24 == [1, 1, 1]
consistent = len(set(r46)) == 1 and r46_t == r46[0]
ok = calib and consistent and r46[0] == 8

random.seed(20261226)
rnd = [[(random.randint(-10 ** 6, 10 ** 6) if v != 0 else 0) for v in row] for row in m46]
r_rnd = rank_int(rnd)
controls = {
    "rank <= 7 for n = 46 on the tripled window": r46[0] <= 7,
    "rank 8 for n = 44 on the tripled window": r44[0] == 8,
    "rank <= 8 for a pseudo-random matrix with the zero pattern of n = 46 (tripled window)": r_rnd <= 8,
}
cf = sum(1 for v in controls.values() if not v)
detail = {
    "P1 (to 293)": P1, "P2 (to 293)": P2, "matrix_shape": [len(A3), len(B3)],
    "the alternation rule reproduces the H66 lists up to 97 and the H79 lists up to 199": [rule_ok, prefix_ok],
    "largest index used": max(A3) * max(B3), "coefficients computed for m up to": MMAX,
    "rank n = 46, tripled window [over Q, mod 2^61-1, mod 2^89-1]": r46,
    "rank n = 46, tripled window, transposed elimination": r46_t,
    "calibration: rank n = 46 on the doubled window": r46_200,
    "calibration: rank n = 24 on the tripled window": r24,
    "rank n = 44 on the tripled window": r44,
    "rank of the pseudo-random matrix with the same zero pattern": r_rnd,
    "predicted": 8, "measured": r46[0], "calibration_ok": calib,
    "controls_hold(should be false)": controls,
    "statements_tried": 1 + len(controls),
}
emit("H82", ok, f"n = 46, a, b <= 300 ({len(A3)} x {len(B3)}), m <= {MMAX}", len(A3) * len(B3),
     cf, len(controls), T0, detail)
if not (calib and consistent and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
