#!/usr/bin/env python3
"""H134 (round 10). W = cyclic words of length 12 over {A, B, C}, adjacent letters different (cyclically), each letter four times.
Statement: no word of W maximises D_s(x) = sum_k (rho_k - [3 | k]) x^(k^2) over W at all three points x = 1/20, 1/2, 19/20.
Exact rationals with the tail bound (T4); a maximiser is 'certified' when its lower bound exceeds the upper bounds of all other
autocorrelation classes. One JSON line."""
import sys
import time
from fractions import Fraction as F
from itertools import product

from round5_lib import emit
from round10_lib import autocorr, hexagonality, Gauss

T0 = time.time()
L = 12
classes = {}
total = 0
for w in product(range(3), repeat=L - 1):
    s = (0,) + w
    if any(s[i] == s[(i + 1) % L] for i in range(L)) or any(s.count(c) != 4 for c in range(3)):
        continue
    total += 1
    classes.setdefault(autocorr(s), s)
XS = [F(1, 20), F(1, 2), F(19, 20)]
best, worst, certified = {}, {}, True
for x in XS:
    g = Gauss(x, 60)
    d = {ac: g.dsum(ac, 3) for ac in classes}
    top = max(d, key=lambda a: d[a][0])
    bot = min(d, key=lambda a: d[a][1])
    certified = certified and all(d[top][0] > d[a][1] for a in d if a != top) and all(d[bot][1] < d[a][0] for a in d if a != bot)
    best[x], worst[x] = top, bot
same_max = len(set(best.values())) == 1
ok = certified and not same_max
name = lambda ac: "".join("ABC"[c] for c in classes[ac])
controls = {"K1 the minimiser over W changes between the three points": len(set(worst.values())) > 1,
            "K2 the maximiser at 1/20 has hexagonality below 8/12": hexagonality(classes[best[XS[0]]]) < F(8, 12)}
cf = sum(1 for v in controls.values() if not v)
detail = {"words in W (first letter A)": total, "autocorrelation classes": len(classes), "maximisers certified": certified,
          "maximiser at 1/20, 1/2, 19/20": [name(best[x]) for x in XS],
          "their hexagonality": [str(hexagonality(classes[best[x]])) for x in XS],
          "minimiser at the three points": [name(worst[x]) for x in XS],
          "the same class maximises at the three points": same_max,
          "controls (True = perturbed statement still holds)": controls}
emit("H134", ok, "balanced words of length 12, three scales", len(classes) * 3, cf, len(controls), T0, detail)
if not (certified and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
