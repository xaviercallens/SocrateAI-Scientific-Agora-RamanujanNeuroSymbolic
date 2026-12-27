#!/usr/bin/env python3
"""H136 (round 10). Five equivalent registries: for every cyclic word of length <= 9 over five letters and x = j/20,
sum_{k >= 1} (rho_k - [5 | k]) x^(k^2) >= 0, with equality exactly for the repetitions of a word of length 5 with five different letters.
Exact rationals with the tail bound (T4). One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import autocorr_classes, stack_scan, Gauss, cycle_ac

T0 = time.time()
M_REG, LMAX = 5, 9
XS = [F(j, 20) for j in range(1, 20)]
CL = autocorr_classes(M_REG, LMAX)
res = stack_scan(M_REG, CL, XS)
ok = not res["neg"] and not res["undecided"] and res["equal"] == 1            # length 5
res4 = stack_scan(M_REG, CL, XS, mod=4)
k3 = True
for xx in XS:
    gg = Gauss(xx)
    if any(ac != cycle_ac(M_REG, len(ac)) and gg.dsum(ac, M_REG)[1] < xx ** 16 / 9 for ac in CL):
        k3 = False
        break
controls = {"K1 the same statement with [4 | k]": not res4["neg"],
            "K2 strict inequality for all words": res["equal"] == 0 and not res["neg"] and not res["undecided"],
            "K3 D >= x^16/9 for the other words": k3}
cf = sum(1 for v in controls.values() if not v)
detail = {"autocorrelation classes": len(CL), "classes of the 5-cycle (equality)": res["equal"], "certified negative": res["neg"][:5],
          "not certified positive": res["undecided"][:5],
          "least lower bound of D among the other classes (x, value, word)": [[str(xx), float(v[0]), "".join("ABCDE"[c] for c in v[1])] for xx, v in res["minlo"].items()],
          "controls (True = perturbed statement still holds)": controls}
emit("H136", ok, "words of length <= 9 over 5 letters, x = j/20", len(CL) * len(XS), cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
