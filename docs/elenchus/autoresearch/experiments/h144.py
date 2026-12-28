#!/usr/bin/env python3
"""H144 (round 11). The four sums of page 54 (RAMA near misses p054-20 .. p054-23) equal products whose Euler
exponents have smallest period 20, for n <= 1000. Exact integers. One JSON line."""
import sys
import time

from round5_lib import emit
from round11_lib import add, euler_exponents, inverse, poch, product_from_exponents, shift, smallest_period

T0 = time.time()
N = 1001
SETS = {"a": {1, 3, 4, 5, 7, 9, 11, 13, 15, 16, 17, 19}, "b": {1, 2, 5, 6, 8, 9, 11, 12, 14, 15, 18, 19},
        "c": {2, 3, 4, 5, 6, 7, 13, 14, 15, 16, 17, 18}, "d": {1, 3, 5, 7, 8, 9, 11, 12, 13, 15, 17, 19}}
TERMS = {"a": (lambda k: k * k, lambda k: 2 * k), "b": (lambda k: k * (k + 1), lambda k: 2 * k + 1),
         "c": (lambda k: k * (k + 1), lambda k: 2 * k), "d": (lambda k: k * (k + 2), lambda k: 2 * k + 1)}


def lhs(expo, den) -> list[int]:
    out = [0] * N
    k = 0
    while expo(k) < N:
        out = add(out, shift(inverse(poch(1, 1, N, den(k)), N), expo(k), N), n=N)
        k += 1
    return out


def prod(s: set[int]) -> list[int]:
    return product_from_exponents({m: 1 for m in range(1, N) if m % 20 in s}, N)


L = {key: lhs(*TERMS[key]) for key in TERMS}
agree = {key: L[key] == prod(SETS[key]) for key in SETS}
periods = {key: smallest_period(euler_exponents(L[key])) for key in L}
ok = all(agree.values()) and all(p == 20 for p in periods.values())
k1 = L["a"] == prod((SETS["a"] - {16}) | {14})
k2 = lhs(lambda k: k * k, lambda k: 2 * k + 1) == prod(SETS["b"])
k3 = periods["c"] is not None and periods["c"] <= 12
controls = {"K1 (a) with 14 in place of 16": k1, "K2 (b) with exponent k^2": k2, "K3 period of (c) <= 12": k3}
cf = sum(1 for v in controls.values() if not v)
first_diff = {key: next((i for i in range(N) if L[key][i] != prod(SETS[key])[i]), None) for key in L}
detail = {"agree to x^1000": agree, "smallest period of the Euler exponents": periods,
          "first index where a side differs (None = none)": first_diff,
          "controls (True = perturbed statement still holds)": controls}
emit("H144", ok, "coefficients of x^0 .. x^1000", 4 * N, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
