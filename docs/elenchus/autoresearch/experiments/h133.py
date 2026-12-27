#!/usr/bin/env python3
"""H133 (round 10). Polytypes 3C, 6H, 15R, 4H, 2H as words over three registries (steps + and -), D_s(x) = sum_k (rho_k - [3 | k]) x^(k^2).
Statement: 0 = D_3C < D_6H < D_15R < D_4H < D_2H at x = j/100, j = 1..99. Exact rationals with the tail bound (T4). One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import steps_word, autocorr, hexagonality, Gauss

T0 = time.time()
W = {"3C": steps_word("+++"), "6H": steps_word("+++---"), "15R": steps_word("+++--" * 3), "4H": steps_word("++--"), "2H": steps_word("+-"),
     "9R": steps_word("++-" * 3)}
AC = {k: autocorr(v) for k, v in W.items()}
hexa = {k: str(hexagonality(v)) for k, v in W.items()}
CHAIN = ["3C", "6H", "15R", "4H", "2H"]
XS = [F(j, 100) for j in range(1, 100)]
ok, k1, k2, k3 = True, True, True, True
zero = AC["3C"] == (3, 0, 0)
first_bad = {}
disp = {}
for x in XS:
    g = Gauss(x)
    d = {k: g.dsum(AC[k], 3) for k in W}
    d["3C"] = (F(0), F(0))                                   # rho_k = [3 | k] exactly
    for a, b in zip(CHAIN, CHAIN[1:]):
        if not d[a][1] < d[b][0]:
            ok = False
            first_bad.setdefault("chain", str(x))
    c1 = ["3C", "6H", "15R", "4H", "9R", "2H"]
    if not all(d[a][1] < d[b][0] for a, b in zip(c1, c1[1:])):
        k1 = False
        first_bad.setdefault("K1", str(x))
    if not d["15R"][1] < d["6H"][0]:
        k2 = False
    if not d["4H"][0] - d["15R"][1] > x ** 4 / 9:
        k3 = False
    if x.numerator % 10 == 0 or x.numerator in (1, 99):
        disp[str(x)] = {k: float(d[k][0]) for k in CHAIN + ["9R"]}
controls = {"K1 the chain with 9R between 4H and 2H at all 99 points": k1, "K2 D_15R < D_6H at all points": k2,
            "K3 D_4H - D_15R > x^4/9 at all points": k3}
cf = sum(1 for v in controls.values() if not v)
detail = {"hexagonality": hexa, "words": {k: "".join("ABC"[c] for c in v) for k, v in W.items()}, "D at some x (display)": disp,
          "first x where a chain fails": first_bad, "controls (True = perturbed statement still holds)": controls}
hex_ok = [hexa[k] for k in CHAIN] == ["0", "1/3", "2/5", "1/2", "1"]
emit("H133", ok, "five polytypes, x = j/100, j = 1..99", 4 * len(XS), cf, len(controls), T0, detail)
if not (zero and hex_ok and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
