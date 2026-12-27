#!/usr/bin/env python3
"""H142 (round 10). Z^2 minus a class of 2Z^2 (Lieb; E_4(q) = (2 T(q) + T(q^4))/3) against Z^2 minus a class of the sublattice x + 2y = 0 mod 5
(E_5(q) = (3 T(q) + T(q^5))/4), T = theta^2, at equal density: Delta(p) = E_5(p^16) - E_4(p^15).
Statement: Delta(4/5) < 0 < Delta(19/20) and exactly one change of sign on the grid j/40. Exact rationals, tails (T1) with r_2(n) <= 4n.
(The two per-point formulas are the case m = 4, M = 2Z^2 and m = 5, M = sqrt5 Z^2 of the pair-count formula checked in h138.py.) One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import r_list, series_at, terms_needed, sublattice_series

T0 = time.time()
NMAX = 800
r2 = r_list(2, NMAX + 1)
sq = lambda x, y: x * x + y * y
sub5 = sublattice_series(((5, 0), (3, 1)), sq, 400)                 # (3, 1): 3 + 2 = 5 = 0 mod 5
sub_ok = all(sub5[n] == (r2[n // 5] if n % 5 == 0 else 0) for n in range(401))
CACHE = {}


def T(q: F) -> tuple:
    if q not in CACHE:
        n = terms_needed(q, 60, 4)
        assert n <= NMAX
        CACHE[q] = series_at(r2[:n + 1], q, 4)
    return CACHE[q]


def delta(p: F, e5: int = 16, e4: int = 15) -> tuple:
    a, b, c, d = T(p ** e5), T(p ** (5 * e5)), T(p ** e4), T(p ** (4 * e4))
    return (3 * a[0] + b[0]) / 4 - (2 * c[1] + d[1]) / 3, (3 * a[1] + b[1]) / 4 - (2 * c[0] + d[0]) / 3


def signs(e5: int, e4: int) -> list:
    out = []
    for j in range(1, 40):
        lo, hi = delta(F(j, 40), e5, e4)
        out.append(-1 if hi < 0 else 1 if lo > 0 else 0)
    return out


sg = signs(16, 15)
changes = sum(1 for x, y in zip(sg, sg[1:]) if x != y)
ok = sub_ok and 0 not in sg and sg[31] == -1 and sg[37] == 1 and changes == 1
sx = signs(15, 16)
controls = {"K1 no change of sign": changes == 0,
            "K2 the statement with the exponents 15 and 16 exchanged": 0 not in sx and sx[31] == -1 and sx[37] == 1 and sum(1 for x, y in zip(sx, sx[1:]) if x != y) == 1,
            "K3 Delta(1/2) > 0": sg[19] == 1}
cf = sum(1 for v in controls.values() if not v)
detail = {"signs on the grid j = 1..39": "".join("-0+"[v + 1] for v in sg), "last negative j": max(j + 1 for j, v in enumerate(sg) if v == -1),
          "the sublattice x + 2y = 0 mod 5 has the series T(q^5)": sub_ok,
          "Delta(4/5), Delta(19/20) (display)": [float(delta(F(4, 5))[0]), float(delta(F(19, 20))[0])],
          "hand estimates written before the run": "E at 4/5: 1.0868 against 1.0971; at 19/20: 3.137 against 3.120",
          "signs with the exponents exchanged": "".join("-0+"[v + 1] for v in sx),
          "controls (True = perturbed statement still holds)": controls}
emit("H142", ok, "p = j/40, j = 1..39", 39, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
