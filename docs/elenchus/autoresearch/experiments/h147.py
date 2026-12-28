#!/usr/bin/env python3
"""H147 (round 11). The ten 5-dissection formulas of page 50 for u = (q,q^4;q^5)/(q^2,q^3;q^5) and v = 1/u, for
0 <= m <= 400. Exact integers. One JSON line."""
import sys
import time

from round5_lib import emit
from round11_lib import inverse, poch
from r11_page50 import FORMULAS, right_side, uv

T0 = time.time()
M = 401
u, v = uv(5 * M)
fdiv = inverse(poch(1, 1, M), M)
src = {"u": u, "v": v}
res = {}
for (s, k), form in FORMULAS.items():
    comp = [src[s][5 * m + k] for m in range(M)]
    res[f"{s}_(5m+{k})"] = comp == right_side(form, M, fdiv)
ok = all(res.values())


def check(key, form):
    s, k = key
    return [src[s][5 * m + k] for m in range(M)] == right_side(form, M, fdiv)


f = FORMULAS
k1 = check(("u", 0), (f[("u", 0)][0], f[("u", 0)][1], f[("u", 0)][2], 2, f[("u", 0)][4], f[("u", 0)][5]))
k2 = check(("v", 2), (f[("v", 2)][0], f[("v", 2)][1], f[("v", 2)][2], f[("v", 2)][3], 1, f[("v", 2)][5]))
k3 = check(("u", 0), (f[("u", 0)][0], f[("u", 0)][1], (33, 42), f[("u", 0)][3], f[("u", 0)][4], f[("u", 0)][5]))
controls = {"K1 u_(5m) with x^2 for x^3": k1, "K2 v_(5m+2) with + for -": k2, "K3 u_(5m) with f(-x^33,-x^42)": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"formulas (True = agrees for m <= 400)": res, "u_0..u_14": u[:15], "v_0..v_14": v[:15],
          "controls (True = perturbed statement still holds)": controls}
emit("H147", ok, "0 <= m <= 400 (u, v to x^2004)", 10 * M, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
