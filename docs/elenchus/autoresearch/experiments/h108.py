#!/usr/bin/env python3
"""H108 (round 9). T_2 = {(a^2 + 2 b^2)^2}; g(n) = least number of elements of the set with sum n.
Statement: every 1 <= n <= 10^7 has g(n) <= 5, and g(71 * 4^a) = 5 for every a with 71 * 4^a <= 10^7.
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
FORM, TOP = (1, 0, 2), 5
T = norm_squares(FORM, N)
g = min_terms(T, N)
mx = int(g[1:].max())
second = [int(v) for v in g[:20001]] == min_terms_plain(T, 20000)
A71 = [71 * 4 ** a for a in range(0, 9)]
assert A71[-1] <= N < 71 * 4 ** 9
ok = mx <= 5 and all(int(g[n]) == 5 for n in A71)
g3 = min_terms(norm_squares((1, 0, 3), 10 ** 5), 10 ** 5)
controls = {"K1 four always suffice": mx <= 4, "K2 five suffice for the squares of the norms a^2 + 3 b^2 (n <= 10^5)": int(g3[1:].max()) <= 5}
cf = sum(1 for v in controls.values() if not v)
pos = int(g[71]) == 5 and T[:8] == [1, 4, 9, 16, 36, 64, 81, 121] and [int(g[n]) for n in (7, 15, 23, 28)] == [4, 4, 4, 4]
five = np.nonzero(g == 5)[0]
prim = five[five % 4 != 0]
detail = {"elements of the set": len(T), "maximum of g": mx, "g(71 * 4^a), a = 0..8": [int(g[n]) for n in A71],
          "n needing five and not divisible by 4: how many, first 40, largest": [int(prim.size), [int(v) for v in prim[:40]], int(prim[-1]) if prim.size else None],
          "every n needing five is 4^a times one of those": bool(all(int(g[int(v) // 4]) == 5 for v in five[five % 4 == 0])),
          "hand values reproduced": pos, "second method equal for n <= 20000": second,
          "controls (True = perturbed statement still holds)": controls}
detail.update(waring_report(g, mx))
emit("H108", ok, "1 <= n <= 10^7", N, cf, len(controls), T0, detail)
if not (second and pos and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
