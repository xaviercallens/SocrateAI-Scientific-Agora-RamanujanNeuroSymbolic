#!/usr/bin/env python3
"""H140 (round 10). Z minus one residue class modulo m, at equal density with Z:
(m-2) theta(p^((m-1)^2)) + theta(p^((m-1)^2 m^2)) >= (m-1) theta(p^(m^2)) for 2 <= m <= 8, p = j/20, equality exactly for m = 2
(theta(q) = sum q^(n^2)). A consequence of the Cohn-Kumar theorem (Z is universally optimal). Exact rationals, tails below 1e-60. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import theta_at

T0 = time.time()
XS = [F(j, 20) for j in range(1, 20)]
strict = {}
k2_false = False
k3_holds = True
margin = None
for m in range(2, 9):
    st = True
    for p in XS:
        a = theta_at(p, (m - 1) ** 2)
        b = theta_at(p, (m - 1) ** 2 * m * m)
        c = theta_at(p, m * m)
        lo = (m - 2) * a[0] + b[0]
        if not lo > (m - 1) * c[1]:
            st = False
        elif margin is None or lo - (m - 1) * c[1] < margin[0]:
            margin = (lo - (m - 1) * c[1], m, str(p))
        if m == 3 and lo > (m - 1) * c[1]:
            k2_false = True
        b3 = theta_at(p, (m - 1) * m * m)
        if (m - 2) * a[1] + b3[1] < (m - 1) * c[0]:
            k3_holds = False
    strict[m] = st
ok = (not strict[2]) and all(strict[m] for m in range(3, 9))          # m = 2: the two sides are the same expression theta(p^4)
controls = {"K1 strict inequality for m = 2": strict[2], "K2 the reverse inequality for m = 3": not k2_false,
            "K3 exponent (m-1) m^2 in place of (m-1)^2 m^2": k3_holds}
cf = sum(1 for v in controls.values() if not v)
detail = {"strict by m": {str(m): v for m, v in strict.items()}, "smallest certified margin (display; m, p)": [float(margin[0]), margin[1], margin[2]],
          "K3 comment": "K3 was badly designed: a smaller exponent makes theta larger, so the perturbed inequality is weaker than the statement and true. "
                        "It is counted as a control that did not fail.",
          "controls (True = perturbed statement still holds)": controls}
emit("H140", ok, "2 <= m <= 8, p = j/20", 7 * len(XS), cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
