#!/usr/bin/env python3
"""H132 (round 10). All cyclic words of length <= 10 over three letters (no adjacency constraint), x = j/20:
D_s(x) = sum_{k >= 1} (rho_k(s) - [3 | k]) x^(k^2) >= 0, with equality exactly for the repetitions of ABC (and ACB, the same up to renaming).
Exact rationals with the tail bound (T4) of round10_lib. One JSON line; "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import autocorr_classes, stack_scan, Gauss, cycle_ac

T0 = time.time()
XS = [F(j, 20) for j in range(1, 20)]
CL = autocorr_classes(3, 10)
res = stack_scan(3, CL, XS)
ok = not res["neg"] and not res["undecided"] and res["equal"] == 3          # lengths 3, 6, 9
res2 = stack_scan(3, CL, XS, mod=2)
# K3: D >= x^4/3 for every non-cubic class at every x
k3 = True
for x in XS:
    g = Gauss(x)
    for ac in CL:
        if ac != cycle_ac(3, len(ac)) and g.dsum(ac, 3)[1] < x ** 4 / 3:
            k3 = False
            break
    if not k3:
        break
controls = {"K1 strict inequality for all words": res["equal"] == 0 and not res["neg"] and not res["undecided"],
            "K2 the same with [2 | k] (AB as minimiser)": not res2["neg"],
            "K3 D >= x^4/3 for all non-cubic words": k3}
cf = sum(1 for v in controls.values() if not v)
detail = {"autocorrelation classes": len(CL), "classes of the ABC cycle (equality)": res["equal"], "certified negative": res["neg"][:5],
          "not certified positive": res["undecided"][:5],
          "least lower bound of D among the other classes (x, value, word)": [[str(x), float(v[0]), "".join("ABC"[c] for c in v[1])] for x, v in res["minlo"].items()],
          "K2: first words below AB": [("".join("ABC"[c] for c in w), x) for w, x in res2["neg"][:3]],
          "controls (True = perturbed statement still holds)": controls}
emit("H132", ok, "words of length <= 10 over 3 letters, x = j/20", len(CL) * len(XS), cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
