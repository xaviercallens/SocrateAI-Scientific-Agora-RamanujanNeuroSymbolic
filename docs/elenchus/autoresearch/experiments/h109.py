#!/usr/bin/env python3
"""H109 (round 9). T_7 = {(a^2 + ab + 2 b^2)^2}; g(n) = least number of elements of the set with sum n.
Statement: every 1 <= n <= 10^7 has g(n) <= 8, and n = 47 is the only one with g(n) = 8.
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
FORM, TOP = (1, 1, 2), 8
T = norm_squares(FORM, N)
g = min_terms(T, N)
mx = int(g[1:].max())
second = [int(v) for v in g[:20001]] == min_terms_plain(T, 20000)
eight = [int(v) for v in np.nonzero(g == 8)[0]]
ok = mx <= 8 and eight == [47]
controls = {"K1 seven always suffice": mx <= 7, "K2 47 is a sum of seven": int(g[47]) <= 7}
cf = sum(1 for v in controls.values() if not v)
pos = [int(g[n]) for n in (31, 47, 79, 95, 111)] == [7, 8, 7, 6, 6] and T[:6] == [1, 4, 16, 49, 64, 81]
detail = {"elements of the set": len(T), "maximum of g": mx, "n needing eight": eight[:20],
          "hand values g(31), g(47), g(79), g(95), g(111) reproduced": pos,
          "second method equal for n <= 20000": second, "controls (True = perturbed statement still holds)": controls}
detail.update(waring_report(g, mx))
emit("H109", ok, "1 <= n <= 10^7", N, cf, len(controls), T0, detail)
if not (second and pos and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
