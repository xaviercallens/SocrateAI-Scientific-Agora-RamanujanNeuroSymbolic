#!/usr/bin/env python3
"""H141 (round 10). Kagome against honeycomb at equal density: Delta(p) = (2 a(p^9) + a(p^36))/3 - (a(p^8) + a(p^24))/2, a = theta series of A2.
Statement: Delta(7/10) < 0 < Delta(4/5), and on the grid p = j/40 Delta is negative up to some j_0 and positive after it.
Exact rationals; tails (T1) with r_A(n) <= 6n below 1e-60. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import ra_list, series_at, terms_needed

T0 = time.time()
NMAX = 1200
rA = ra_list(NMAX + 1)
CACHE = {}


def a(q: F) -> tuple:
    if q not in CACHE:
        n = terms_needed(q, 60)
        assert n <= NMAX
        CACHE[q] = series_at(rA[:n + 1], q, 6)
    return CACHE[q]


def delta(p: F, eh: tuple = (8, 24)) -> tuple:
    k1, k2, h1, h2 = a(p ** 9), a(p ** 36), a(p ** eh[0]), a(p ** eh[1])
    lo = (2 * k1[0] + k2[0]) / 3 - (h1[1] + h2[1]) / 2
    hi = (2 * k1[1] + k2[1]) / 3 - (h1[0] + h2[0]) / 2
    return lo, hi


def signs(eh: tuple) -> list:
    out = []
    for j in range(1, 40):
        lo, hi = delta(F(j, 40), eh)
        out.append(-1 if hi < 0 else 1 if lo > 0 else 0)
    return out


def one_change(s: list) -> bool:
    if 0 in s or s[0] != -1 or s[-1] != 1:
        return False
    return sum(1 for x, y in zip(s, s[1:]) if x != y) == 1


sg = signs((8, 24))
ok = sg[27] == -1 and sg[31] == 1 and one_change(sg)
j0 = max((j + 1 for j, v in enumerate(sg) if v == -1), default=None)
controls = {"K1 Delta < 0 on the whole grid": all(v == -1 for v in sg), "K2 Delta > 0 on the whole grid": all(v == 1 for v in sg),
            "K3 one change of sign with a(p^8) replaced by a(p^9) (as written)": one_change(signs((9, 24)))}
cf = sum(1 for v in controls.values() if not v)
detail = {"signs on the grid j = 1..39": "".join("-0+"[v + 1] for v in sg), "j_0 (last negative j)": j0,
          "prediction": "j_0 between 28 and 31", "Delta(7/10), Delta(3/4), Delta(4/5) (display)": [float(delta(F(j, 40))[0]) for j in (28, 30, 32)],
          "K3 variants: signs with (a(p^9), a(p^24)) and with (a(p^9), a(p^27)) (the honeycomb at the scale of the kagome)":
              ["".join("-0+"[v + 1] for v in signs((9, 24))), "".join("-0+"[v + 1] for v in signs((9, 27)))],
          "controls (True = perturbed statement still holds)": controls}
emit("H141", ok, "p = j/40, j = 1..39", 39, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
