#!/usr/bin/env python3
"""H66 (round 5): rank of the coprime multiplication table of the coefficients of eta^n
(lost notebook p. 122). Exact integers. One process, one JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import random
import time
from math import gcd

from round5_lib import emit, eta_power, rank_int, rank_mod

T0 = time.time()
LIM = 100
P1 = [5, 11, 17, 23, 31, 41, 47, 59, 67, 73, 83, 97]
P2 = [7, 13, 19, 29, 37, 43, 53, 61, 71, 79, 89]
PRED = {1: [2, 4, 6, 8, 12, 24], 2: [10, 14, 16, 18, 20, 36, 48], 3: [28, 30, 32],
        4: [22, 26, 40, 42, 44], 6: [34, 38], 8: [46]}
BIGP = [(1 << 61) - 1, (1 << 89) - 1]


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


A = smooth(P1, LIM)
B = smooth(P2, LIM)


def coeff_fn(n: int):
    g = gcd(n, 24)
    step = 24 // g
    off = n // g
    kmax = (LIM * LIM - off) // step + 1
    p = eta_power(n, kmax + 1)

    def c(m: int) -> int:
        if m < off or (m - off) % step:
            return 0
        return p[(m - off) // step]
    return c


def table(n: int, rows: list[int], cols: list[int]) -> list[list[int]]:
    c = coeff_fn(n)
    return [[c(a * b) for b in cols] for a in rows]


measured = {}
agree = {}
ranks_mod = {}
for r, ns in PRED.items():
    for n in ns:
        mat = table(n, A, B)
        rk = rank_int(mat)
        measured[n] = rk
        ranks_mod[n] = [rank_mod(mat, p) for p in BIGP]
        agree[n] = (rk == r)
consistent = all(ranks_mod[n] == [measured[n]] * 2 for n in measured)
ok = all(agree.values()) and consistent

# Ramanujan's list and the complement among even n <= 48
ram = [10, 14, 16, 18, 20, 22, 28, 30, 32, 36, 48]
mordell = [2, 4, 6, 8, 12, 24]
by_rank: dict = {}
for n, rk in sorted(measured.items()):
    by_rank.setdefault(rk, []).append(n)

# controls
mat24_nc = table(24, A, A)
random.seed(20261226)
m46 = table(46, A, B)
rnd = [[(random.randint(-10 ** 6, 10 ** 6) if v != 0 else 0) for v in row] for row in m46]
controls = {
    "rank 1 for n = 24 on pairs (a, a') that are not coprime": rank_int(mat24_nc) == 1,
    "rank <= 8 for a pseudo-random matrix with the zero pattern of n = 46": rank_int(rnd) <= 8,
    "r(10) = 1": measured[10] == 1,
}
cf = sum(1 for v in controls.values() if not v)
detail = {
    "A": A, "B": B, "matrix_shape": [len(A), len(B)],
    "predicted": {str(r): ns for r, ns in PRED.items()},
    "measured_rank": {str(n): measured[n] for n in sorted(measured)},
    "measured_by_rank": {str(r): ns for r, ns in sorted(by_rank.items())},
    "prediction_correct": {str(n): agree[n] for n in sorted(agree)},
    "wrong_predictions": {str(n): {"predicted": next(r for r, ns in PRED.items() if n in ns),
                                   "measured": measured[n]} for n in sorted(agree) if not agree[n]},
    "rank over Q equals rank modulo 2^61-1 and 2^89-1": consistent,
    "Ramanujan's conjectured list": {str(n): measured[n] for n in ram},
    "Mordell's list": {str(n): measured[n] for n in mordell},
    "even n <= 48 not on the page": {str(n): measured[n] for n in sorted(measured) if n not in ram + mordell},
    "control ranks": {"n = 24 on A x A": rank_int(mat24_nc), "random, pattern of 46": rank_int(rnd)},
    "controls_hold(should be false)": controls,
    "statements_tried": len(measured) + len(controls),
}
emit("H66", ok, f"n even in 2..48 (23 values), a, b <= {LIM}, m <= {LIM * LIM}", len(measured),
     cf, len(controls), T0, detail)
