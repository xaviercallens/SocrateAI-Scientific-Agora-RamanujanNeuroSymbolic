#!/usr/bin/env python3
"""H104 (round 9). Same words as H103. Statement: for every word and every x in (0, 1),
U_s(x) = sum_{k>=1} (rho_k(s) - [2 | k]) x^(k^2) <= 0, with equality exactly for the repetitions of a two-letter word.
Tested at x = j/20, j = 1..19, exact rationals, partial sums to K = 60 with the tail bound x^(61^2)/(1-x); 'U < 0' is accepted only
when the partial sum is below minus the tail bound. For the repetitions of AB the counts give rho_k = [2|k] exactly.
The statement for ALL x rests on the chord bound for the convex function Theta (hypothesis file). The assembly check of the energy
formula is in h103.py. One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round9_lib import all_words, autocorr, is_rep, rho_sum, tail_bound

T0 = time.time()
K = 60
XS = [F(j, 20) for j in range(1, 20)]
WORDS = all_words(12)
CACHE = {}
HCP = lambda s: is_rep(s, (0, 1))
T = {p: {x: sum(x ** (k * k) for k in range(p, K + 1, p)) for x in XS} for p in (2, 3, 4)}
TAIL = {x: tail_bound(x, K) for x in XS}
bad, undecided, cases = [], 0, 0
k1_holds = True      # 'ABC is the maximiser': sum (rho_k - [3|k]) x^(k^2) <= 0 for all words and x
k3_holds = True      # bound with [4|k]
closest = None
for s in WORDS:
    exact = HCP(s) and all(c == (len(s) if k % 2 == 0 else 0) for k, c in enumerate(autocorr(s)))
    for x in XS:
        cases += 1
        v = rho_sum(s, x, K, CACHE)
        u = v - T[2][x]
        if HCP(s):
            if not exact:
                bad.append((s, str(x)))
        elif u + TAIL[x] < 0:
            r = -(u + TAIL[x]) / x ** 4
            if closest is None or r < closest[0]:
                closest = (r, s, x)
        elif u - TAIL[x] > 0:
            bad.append((s, str(x)))
        else:
            undecided += 1
        if v - T[3][x] - TAIL[x] > 0:
            k1_holds = False
        if v - T[4][x] - TAIL[x] > 0:
            k3_holds = False
ok = not bad and undecided == 0
controls = {"K1 ABC is the maximiser": k1_holds,
            "K2 strict inequality for all words including AB": not any(HCP(s) for s in WORDS),
            "K3 bound with [4 | k] in place of [2 | k]": k3_holds}
cf = sum(1 for v in controls.values() if not v)
nonvac = len(WORDS) > 1000 and sum(1 for s in WORDS if HCP(s)) == 6
detail = {"words": len(WORDS), "two-letter repetitions among them": sum(1 for s in WORDS if HCP(s)),
          "violations": bad[:5], "undecided cases": undecided,
          "smallest certified -U_s(x)/x^4 over the other words: value (display), word, x": [float(closest[0]), "".join("ABC"[t] for t in closest[1]), str(closest[2])],
          "non-vacuity": nonvac, "controls (True = perturbed statement still holds)": controls}
emit("H104", ok, "words of length <= 12, x = j/20", cases, cf, len(controls), T0, detail)
if not (nonvac and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
