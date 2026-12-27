#!/usr/bin/env python3
"""H92 (round 9). a(n): coefficients of sum q^m/((q;q)_m (q;q^2)_m); b(n): of sum q^m (-q;q^2)_m/(q;q)_(2m).
Statement: a(n) = b(n) for 0 <= n <= 3 and 0 < a(n) - b(n) < a(n+1) - b(n+1) for 4 <= n <= 2000.
Exact integers. One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time

from round5_lib import emit
from round9_lib import series_a, series_b

T0 = time.time()
NMAX = 2000
A, B = series_a(NMAX + 2), series_b(NMAX + 2)
D = [x - y for x, y in zip(A, B)]
LA = [1, 1, 3, 6, 11, 19, 32, 51, 81, 125, 189, 282, 415, 601, 863, 1225]
LB = [1, 1, 3, 6, 10, 17, 28, 43, 66, 100, 146, 212, 305, 430, 602, 835]
pos = A[:16] == LA and B[:16] == LB
bad = [n for n in range(4, NMAX + 1) if not 0 < D[n] < D[n + 1]]
ok = D[:4] == [0, 0, 0, 0] and not bad
controls = {
    "K1 a(n) - b(n) >= 1 for all 0 <= n <= 2000": all(D[n] >= 1 for n in range(NMAX + 1)),
    "K2 d(n+1) >= 2 d(n) for 4 <= n <= 2000": all(D[n + 1] >= 2 * D[n] for n in range(4, NMAX + 1)),
    "K3 reversed: 0 > d(n) > d(n+1)": all(0 > D[n] > D[n + 1] for n in range(4, NMAX + 1)),
}
cf = sum(1 for v in controls.values() if not v)
first_k2 = next(n for n in range(4, NMAX + 1) if D[n + 1] < 2 * D[n])
detail = {"d(0..20)": D[:21], "first n with the statement false": bad[:5],
          "digits of a(2000), b(2000), d(2000)": [len(str(A[2000])), len(str(B[2000])), len(str(D[2000]))],
          "d(2000)/a(2000) (display only)": float(D[2000] / A[2000]) if A[2000] else None,
          "first n where K2 fails": first_k2, "ledger coefficients reproduced (16 + 16)": pos,
          "controls (True = perturbed statement still holds)": controls}
emit("H92", ok, "0 <= n <= 2000", NMAX + 1, cf, len(controls), T0, detail)
if not (pos and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
