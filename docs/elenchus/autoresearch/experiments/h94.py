#!/usr/bin/env python3
"""H94 (round 9). a(n): coefficients of sum q^m/((q;q)_m (q;q^2)_m) (ledger entry p025-05).
Statement: a(n)^2 > a(n-1) a(n+1) for every 2 <= n <= 2000. Exact integers. One JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round9_lib import series_a, series_b

T0 = time.time()
NMAX = 2000
A = series_a(NMAX + 2)
B = series_b(NMAX + 2)
bad = [n for n in range(2, NMAX + 1) if not A[n] * A[n] > A[n - 1] * A[n + 1]]
ok = not bad
controls = {
    "K1 the inequality at n = 1": A[1] * A[1] > A[0] * A[2],
    "K2 a(n)^2 > (1 + 1/n) a(n-1) a(n+1) for all 2 <= n <= 2000": all(n * A[n] * A[n] > (n + 1) * A[n - 1] * A[n + 1] for n in range(2, NMAX + 1)),
    "K3 reversed inequality at some n in the range": any(A[n] * A[n] < A[n - 1] * A[n + 1] for n in range(2, NMAX + 1)),
}
cf = sum(1 for v in controls.values() if not v)
margin = min((F(A[n] * A[n], A[n - 1] * A[n + 1]), n) for n in range(2, NMAX + 1))
bbad = [n for n in range(1, NMAX + 1) if not B[n] * B[n] > B[n - 1] * B[n + 1]]
pos = A[:10] == [1, 1, 3, 6, 11, 19, 32, 51, 81, 125]
# scale of the excess: n^(3/2) (a(n)^2/(a(n-1)a(n+1)) - 1), display only
scale = {n: float((F(A[n] * A[n], A[n - 1] * A[n + 1]) - 1) * F(n) ** 1) * n ** 0.5 for n in (100, 500, 1000, 2000)}
detail = {"n where the statement fails": bad[:5], "smallest ratio a(n)^2/(a(n-1)a(n+1)) and its n (display only)": [float(margin[0]), margin[1]],
          "n^(3/2) (ratio - 1) at n = 100, 500, 1000, 2000 (display only)": scale,
          "comparison sequence b(n) of H92: n in 1..2000 where it is not strictly log-concave": bbad[:20],
          "ledger coefficients reproduced": pos,
          "controls (True = perturbed statement still holds)": controls}
emit("H94", ok, "2 <= n <= 2000", NMAX - 1, cf, len(controls), T0, detail)
if not (pos and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
