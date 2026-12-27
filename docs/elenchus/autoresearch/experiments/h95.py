#!/usr/bin/env python3
"""H95 (round 9). Circulant graph C_n(+-1, ..., +-k): eigenvalues lambda_j = sum_{m=1..k} 2 cos(2 pi j m / n), j = 0..n-1.
Statement: for k in {3, 4, 6} and 2k+1 <= n <= 3000, all eigenvalues other than lambda_0 = 2k have |lambda| <= 2 sqrt(2k-1)
if and only if n <= n0(k), n0 = 18, 19, 24.
Rational enclosures of the cosines (round9_lib.cos_bounds); |lambda| <= 2 sqrt(2k-1) is decided by comparing squares of
rational bounds with 4(2k-1); a comparison that the enclosure does not decide is counted and makes the run fail.
One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round9_lib import cos_bounds

T0 = time.time()
NMAX = 3000
N0 = {3: 18, 4: 19, 6: 24}
undecided = 0
cases = 0


def lam(n: int, k: int, j: int) -> tuple:
    lo = hi = F(0)
    for m in range(1, k + 1):
        c = cos_bounds(j * m, n)
        lo += 2 * c[0]
        hi += 2 * c[1]
    return lo, hi


def within(l: tuple, k: int):
    """True if |lambda| <= 2 sqrt(2k-1) certainly, False if certainly not, None if undecided."""
    b2 = 4 * (2 * k - 1)
    m = max(abs(l[0]), abs(l[1]))
    if m * m <= b2:
        return True
    if l[0] > 0 and l[0] * l[0] > b2:
        return False
    if l[1] < 0 and l[1] * l[1] > b2:
        return False
    return None


def ramanujan(n: int, k: int):
    """True / False / None. For a False answer one eigenvalue outside is enough; j = 1 is tried first."""
    global undecided, cases
    cases += 1
    w = within(lam(n, k, 1), k)
    if w is False:
        return False
    res = True
    for j in range(1, n // 2 + 1):
        w = within(lam(n, k, j), k)
        if w is False:
            return False
        if w is None:
            undecided += 1
            res = None
    return res


TABLE = {k: {n: ramanujan(n, k) for n in range(2 * k + 1, NMAX + 1)} for k in N0}


def threshold_ok(k: int, n0: int) -> bool:
    return all(TABLE[k][n] is (n <= n0) for n in TABLE[k])


ok = undecided == 0 and all(threshold_ok(k, N0[k]) for k in N0)
controls = {
    "K1 n0 = (19, 20, 25)": all(threshold_ok(k, N0[k] + 1) for k in N0),
    "K2 n0 = (17, 18, 23)": all(threshold_ok(k, N0[k] - 1) for k in N0),
    "K3 the three certificate graphs (n = 100) are Ramanujan": all(TABLE[k][100] is True for k in N0),
}
cf = sum(1 for v in controls.values() if not v)
pos = all(lam(2 * k + 1, k, j) == (F(-1), F(-1)) or
          (lam(2 * k + 1, k, j)[0] <= -1 <= lam(2 * k + 1, k, j)[1] and lam(2 * k + 1, k, j)[1] - lam(2 * k + 1, k, j)[0] < F(1, 10 ** 25))
          for k in N0 for j in range(1, 2 * k + 1))
l100 = {k: float(lam(100, k, 1)[0]) for k in N0}
edge = {k: [float(lam(N0[k], k, 1)[1]), float(lam(N0[k] + 1, k, 1)[0])] for k in N0}
detail = {"largest n that is Ramanujan, per k": {k: max(n for n in TABLE[k] if TABLE[k][n] is True) for k in N0},
          "number of n in [2k+1, 3000] that are Ramanujan": {k: sum(1 for n in TABLE[k] if TABLE[k][n] is True) for k in N0},
          "lambda_1 at n0 and n0 + 1 (display only)": edge, "bounds 2 sqrt(2k-1) (display only)": {k: 2 * (2 * k - 1) ** 0.5 for k in N0},
          "lambda_1 at n = 100 (display only; the certificates give 5.9449, 7.8820, 11.6437)": l100,
          "undecided comparisons": undecided, "complete graph n = 2k+1: all other eigenvalues enclose -1 within 1e-25": pos,
          "controls (True = perturbed statement still holds)": controls}
emit("H95", ok, "k in {3,4,6}, 2k+1 <= n <= 3000", cases, cf, len(controls), T0, detail)
if not (pos and undecided == 0 and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
