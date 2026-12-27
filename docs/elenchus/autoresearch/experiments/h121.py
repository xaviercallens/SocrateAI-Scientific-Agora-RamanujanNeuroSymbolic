#!/usr/bin/env python3
"""H121 (round 10). Kagome sites: (m, k) in Z^2 not both even (norm m^2 + mk + k^2); colour j = 0, 1, 2 for the parity classes
(1,0), (0,1), (1,1). c(n) = sum over the sites y at squared distance n from the site (1, 0) of cos(2 pi (j(y) - j(x))/3).
Statement for n <= 2000: c(n) = (4 r_A(n/4) - r_A(n))/3; c(1) = c(3) = -2; the Dirichlet series is (8 X^2 - 2) sum e(n) n^(-s),
X = 2^(-s), e = r_A/6 (tested as c(n) = -2 e(n) + 8 e(n/4)). One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import ballA, ra_list

T0 = time.time()
N = 2000
COL = {(1, 0): 0, (0, 1): 1, (1, 1): 2}


def shell(charges: tuple) -> list:
    out = [F(0)] * (N + 1)
    for a, b, n in ballA(N):
        if n == 0:
            continue
        key = ((1 + a) % 2, b % 2)
        if key == (0, 0):
            continue
        out[n] += charges[COL[key]]
    return out


c = shell((F(1), F(-1, 2), F(-1, 2)))
rA = ra_list(N + 1)
e = [F(v, 6) for v in rA]
R = range(1, N + 1)
q = lambda n, d: rA[n // d] if n % d == 0 else 0
ok_formula = all(c[n] == F(4 * q(n, 4) - rA[n], 3) for n in R)
ok_first = c[1] == c[3] == -2 and c[2] == 0
dir_ok = all(c[n] == -2 * e[n] + 8 * (e[n // 4] if n % 4 == 0 else 0) for n in R)
# no factor at 3: c(3u)/c(u) is the ratio of the plain lattice, for u prime to 6 (c(u) = -r_A(u)/3)
three_ok = all(c[3 * u] * rA[u] == c[u] * rA[3 * u] for u in range(1, N // 3 + 1) if u % 2 and u % 3)
ok = ok_formula and ok_first and dir_ok and three_ok
controls = {"K1 c(n) = (3 r_A(n/3) - r_A(n))/2": all(c[n] == F(3 * q(n, 3) - rA[n], 2) for n in R),
            "K2 c(n) = (4 r_A(n/4) + r_A(n))/3": all(c[n] == F(4 * q(n, 4) + rA[n], 3) for n in R),
            "K3 the same c(n) with charges (1, -1, 0)": shell((F(1), F(-1), F(0))) == c}
cf = sum(1 for v in controls.values() if not v)
detail = {"c(1..16)": [str(v) for v in c[1:17]], "formula": ok_formula, "c(1) = c(3) = -2": ok_first,
          "c(n) = -2 e(n) + 8 e(n/4)": dir_ok, "c(3u)/c(u) = r_A(3u)/r_A(u) for u prime to 6": three_ok,
          "two-layer rule": "first layers n = 1, 3 with the same sign: predicted heights (2j+1) pi / ln 3; "
                            "actual factor 8 X^2 - 2 = 2 (2X - 1)(2X + 1): heights pi j / ln 2 on Re s = 1",
          "controls (True = perturbed statement still holds)": controls}
emit("H121", ok, "1 <= n <= 2000", N, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
