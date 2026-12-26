#!/usr/bin/env python3
"""H85 (round 7): 2 a(p^3) + a(p^12) - 3 a(p^4) > 0 for every real p in (0, 1),
a(x) = sum over integers m, n of x^(m^2 + mn + n^2) (kagome against triangular lattice, Gaussian energy).
Rational interval arithmetic only. One process, one JSON line. "controls_failed" counts the perturbed
statements that are FALSE. The method, its analytic inputs and the three ranges are in the docstring of
round7_lib.gauss_compare. Here:
  range (i)   (0, 1/2]:    D/p^3 >= 12 - 18 p/(1 - p^4)^2, decreasing, positive at 1/2;
  range (ii)  [9/20, 1):   Poisson side (taken as known), y = exp(-pi^2/(9t)) <= 3/10, B(y)/y >= 1/2 - (9/2) y^2/(1 - y^3)^2 > 0;
  range (iii) [2/5, 17/20]: cells with monotone enclosures. Since 9/20 < 1/2, (i) and (ii) already cover (0, 1);
              (iii) is a second, independent certificate on [2/5, 17/20] that does not use the Poisson formula.
Controls: "D(p) > 2 p^3 on (0, 1)" and "a(p^13) in place of a(p^12)" (refuted at p = 9/10).
"""
from __future__ import annotations

import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round7_lib import gauss_compare

T0 = time.time()
ok, cases, controls, detail, extra_ok = gauss_compare(
    "H85", [(2, 3), (1, 12), (-3, 4)], p0=F(1, 2), p1=F(9, 20), y1=F(3, 10), mid=(F(2, 5), F(17, 20)), width0=F(1, 64),
    ctl_power=(2, 3), ctl_swap=(12, 13), ctl_point=F(9, 10), cross_points=[F(9, 20), F(1, 2), F(3, 5), F(3, 4), F(17, 20)])
cf = sum(1 for v in controls.values() if not v)
emit("H85", ok, "p in (0, 1): (0, 1/2] series bound, [9/20, 1) Poisson side, [2/5, 17/20] cells", cases, cf, len(controls), T0, detail)
if not (extra_ok and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
