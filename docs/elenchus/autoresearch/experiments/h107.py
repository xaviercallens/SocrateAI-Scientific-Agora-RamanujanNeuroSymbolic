#!/usr/bin/env python3
"""H107 (round 9). T_1 = {(a^2 + b^2)^2}; g(n) = least number of elements of the set with sum n.
Statement: every 1 <= n <= 10^7 has g(n) <= 6, and no n with 10^5 < n <= 10^7 has g(n) = 6.
Exact: boolean level sets with numpy shifts (round9_lib.min_terms; compiled loops), 1 <= n <= 10^7.
Second method: plain dynamic programme for n <= 20000. One JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time

import numpy as np

from round5_lib import emit
from round9_lib import min_terms, min_terms_plain, norm_squares, waring_report

T0 = time.time()
N = 10 ** 7
FORM, TOP = (1, 0, 1), 6
T = norm_squares(FORM, N)
g = min_terms(T, N)
mx = int(g[1:].max())
second = [int(v) for v in g[:20001]] == min_terms_plain(T, 20000)
big6 = np.nonzero(g[100001:] == 6)[0]
ok = mx <= 6 and big6.size == 0
T_no1 = [t for t in T if t != 1]
g2 = min_terms(T_no1, 10 ** 5)
controls = {"K1 five always suffice": mx <= 5, "K2 six suffice for the set without the element 1 (n <= 10^5)": int(g2[1:].max()) <= 6}
cf = sum(1 for v in controls.values() if not v)
pos = [int(g[n]) for n in (15, 60, 63, 11, 14, 23, 47, 79)] == [6, 6, 6, 5, 5, 5, 5, 4] and T[:6] == [1, 4, 16, 25, 64, 81]
detail = {"elements of the set": len(T), "maximum of g": mx, "n in (10^5, 10^7] needing six": int(big6.size),
          "hand values g(15), g(60), g(63), g(11), g(14), g(23), g(47), g(79) reproduced": pos,
          "second method equal for n <= 20000": second, "controls (True = perturbed statement still holds)": controls}
detail.update(waring_report(g, mx))
emit("H107", ok, "1 <= n <= 10^7", N, cf, len(controls), T0, detail)
if not (second and pos and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
