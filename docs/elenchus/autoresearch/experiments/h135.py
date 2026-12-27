#!/usr/bin/env python3
"""H135 (round 10). Four equivalent registries: for every cyclic word of length <= 10 over four letters and x = j/20,
sum_{k >= 1} (rho_k - [4 | k]) x^(k^2) >= 0, with equality exactly for the repetitions of a word of length 4 with four different letters.
Exact rationals with the tail bound (T4). One JSON line; "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import autocorr_classes, stack_scan, Gauss, cycle_ac

T0 = time.time()
M_REG, LMAX = 4, 10
XS = [F(j, 20) for j in range(1, 20)]
CL = autocorr_classes(M_REG, LMAX)
res = stack_scan(M_REG, CL, XS)
ok = not res["neg"] and not res["undecided"] and res["equal"] == 2            # lengths 4 and 8
# positive control: the same code with three letters, length <= 8, gives the ABC cycle
pc = stack_scan(3, autocorr_classes(3, 8), XS)
pos = not pc["neg"] and not pc["undecided"] and pc["equal"] == 2
# K1: Jensen bound (1/4) G + (3/4) sum_k x^(k^2) T_k(-1/3) attained at x = 1/2 by some word
x = F(1, 2)
g = Gauss(x, 60)
tk = [F(1), F(-1, 3)]
for k in range(2, g.K + 1):
    tk.append(2 * F(-1, 3) * tk[-1] - tk[-2])
bound_hi = sum(x ** (k * k) * (F(1, 4) + F(3, 4) * tk[k]) for k in range(1, g.K + 1)) + g.tail
least = min(g.rsum(ac)[0] for ac in CL)
k1 = least <= bound_hi
res2 = stack_scan(M_REG, CL, XS, mod=2)
k3 = True
for xx in XS:
    gg = Gauss(xx)
    if any(ac != cycle_ac(M_REG, len(ac)) and gg.dsum(ac, M_REG)[1] < xx ** 9 / 10 for ac in CL):
        k3 = False
        break
controls = {"K1 the Jensen bound is attained by a word at x = 1/2": k1, "K2 the same statement with [2 | k]": not res2["neg"],
            "K3 D >= x^9/10 for the other words": k3}
cf = sum(1 for v in controls.values() if not v)
detail = {"autocorrelation classes": len(CL), "classes of the 4-cycle (equality)": res["equal"], "certified negative": res["neg"][:5],
          "not certified positive": res["undecided"][:5],
          "least lower bound of D among the other classes (x, value, word)": [[str(xx), float(v[0]), "".join("ABCD"[c] for c in v[1])] for xx, v in res["minlo"].items()],
          "positive control (three letters, length <= 8: ABC)": pos,
          "Jensen bound at 1/2 (display) and least sum_k rho_k x^(k^2) over the words": [float(bound_hi), float(least)],
          "controls (True = perturbed statement still holds)": controls}
emit("H135", ok, "words of length <= 10 over 4 letters, x = j/20", len(CL) * len(XS), cf, len(controls), T0, detail)
if not (pos and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
