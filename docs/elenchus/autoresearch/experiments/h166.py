#!/usr/bin/env python3
"""H166 (round 14, re-test of the correction of H108 on new data). T_2 = {(a^2 + 2 b^2)^2}; g(n) = least number of
elements of T_2 with sum n. Statement: for 1 <= n <= 4 * 10^7, g(n) <= 5, and g(n) = 5 exactly for the 27 numbers
not divisible by 4 found by H108 (largest 1559) and for the numbers 4^a m with a >= 1 and m in {59, 286, 466}.
New data: 10^7 < n <= 4 * 10^7 (H108 stopped at 10^7). Same machinery as h108.py (round9_lib.min_terms, numpy
boolean level sets) with the plain dynamic programme as a second method for n <= 20000. One JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time

import numpy as np

from round5_lib import emit
from round9_lib import min_terms, min_terms_plain, norm_squares

T0 = time.time()
N = 4 * 10 ** 7
OLDN = 10 ** 7
ODD = [51, 59, 71, 79, 111, 151, 183, 191, 223, 231, 263, 271, 286, 331, 391, 403, 431, 439, 466, 471, 543, 551, 571,
       611, 683, 799, 1559]
FAM = [m * 4 ** a for m in (59, 286, 466) for a in range(1, 20) if m * 4 ** a <= N]
PREDICTED = sorted(set(ODD) | set(FAM))
T = norm_squares((1, 0, 2), N)
g = min_terms(T, N)
mx = int(g[1:].max())
five = [int(v) for v in np.nonzero(g == 5)[0]]
second = [int(v) for v in g[:20001]] == min_terms_plain(T, 20000)
ok = mx <= 5 and five == PREDICTED
new_five = [v for v in five if v > OLDN]
controls = {"K1 four always suffice (n <= 4 * 10^7)": mx <= 4,
            "K2 71 * 4^a needs five for every a >= 1 (n <= 4 * 10^7)": all(int(g[71 * 4 ** a]) == 5
                                                                             for a in range(1, 20) if 71 * 4 ** a <= N)}
cf = sum(1 for v in controls.values() if not v)
detail = {"elements of the set": len(T), "maximum of g": mx, "how many need five": len(five),
          "predicted list equal": five == PREDICTED, "needing five above 10^7": new_five,
          "predicted above 10^7": [v for v in PREDICTED if v > OLDN],
          "missing from the prediction": sorted(set(five) - set(PREDICTED))[:40],
          "predicted but not needing five": sorted(set(PREDICTED) - set(five))[:40],
          "second method equal for n <= 20000": second,
          "controls (True = perturbed statement still holds)": controls}
emit("H166", ok, "1 <= n <= 4*10^7 (new: 10^7 < n)", N, cf, len(controls), T0, detail)
if not (second and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
