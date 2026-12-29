#!/usr/bin/env python3
"""H165 (round 14, re-test of the correction of H134 on new data). W = cyclic words of length 12 over {A, B, C},
adjacent letters different (cyclically), each letter four times. Statement: the autocorrelation class of
ABABACACBCBC is the certified maximiser of D_s(x) = sum_k (rho_k - [3 | k]) x^(k^2) over W at each of the eight
points x = 1/10, 1/5, 1/4, 1/3, 2/3, 3/4, 4/5, 9/10 (H134 used 1/20, 1/2, 19/20). Same machinery as h134.py: exact
rationals with the tail bound of round10_lib; a maximiser is certified when its lower bound exceeds the upper bounds
of all other classes. One JSON line."""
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
TARGET = autocorr(tuple("ABC".index(c) for c in "ABABACACBCBC"))
CUBIC = autocorr(tuple("ABC".index(c) for c in "ABCABCABCABC"))
assert TARGET in classes and CUBIC in classes
XS = [F(1, 10), F(1, 5), F(1, 4), F(1, 3), F(2, 3), F(3, 4), F(4, 5), F(9, 10)]
name = lambda ac: "".join("ABC"[c] for c in classes[ac])
per_x, certified_all, target_all, cubic_tops = {}, True, True, False
for x in XS:
    g = Gauss(x, 60)
    d = {ac: g.dsum(ac, 3) for ac in classes}
    top = max(d, key=lambda a: d[a][0])
    cert = all(d[top][0] > d[a][1] for a in d if a != top)
    certified_all = certified_all and cert
    target_all = target_all and top == TARGET
    cubic_tops = cubic_tops or (top == CUBIC)
    per_x[str(x)] = {"maximiser": name(top), "certified": cert}
ok = certified_all and target_all
controls = {"K1 the class of ABCABCABCABC maximises at one of the eight points": cubic_tops,
            "K2 the maximiser at 1/10 has hexagonality below 8/12": hexagonality(classes[max(
                classes, key=lambda a: Gauss(F(1, 10), 60).dsum(a, 3)[0])]) < F(8, 12)}
cf = sum(1 for v in controls.values() if not v)
detail = {"words in W (first letter A)": total, "autocorrelation classes": len(classes), "per point": per_x,
          "every maximiser certified": certified_all, "ABABACACBCBC maximises at all eight": target_all,
          "controls (True = perturbed statement still holds)": controls}
emit("H165", ok, "balanced words of length 12, eight new scales", len(classes) * len(XS), cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
