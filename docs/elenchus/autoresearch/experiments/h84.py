#!/usr/bin/env python3
"""H84 (round 7): a(p^2) + a(p^6) - 2 a(p^3) > 0 for every real p in (0, 1),
a(x) = sum over integers m, n of x^(m^2 + mn + n^2) (honeycomb against triangular lattice, Gaussian energy).
Rational interval arithmetic only. One process, one JSON line. "controls_failed" counts the perturbed
statements that are FALSE. The method, its analytic inputs and the three ranges are in the docstring of
round7_lib.gauss_compare. Here:
  range (i)   (0, 2/5]:   D/p^2 >= 6 - 12 p/(1 - p^3)^2, decreasing, positive at 2/5;
  range (ii)  [3/10, 1):  Poisson side (taken as known), y = exp(-2 pi^2/(9t)) <= 1/5, B(y)/y >= 1 - 4y/(1 - y^2)^2 > 0;
  range (iii) [1/4, 3/4]: cells with monotone enclosures. Since 3/10 < 2/5, (i) and (ii) already cover (0, 1);
              (iii) is a second, independent certificate on [1/4, 3/4] that does not use the Poisson formula.
Controls: "D(p) > p^2 on (0, 1)" and "a(p^7) in place of a(p^6)" (refuted at p = 9/10).
"""
from __future__ import annotations

import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round7_lib import gauss_compare

T0 = time.time()
ok, cases, controls, detail, extra_ok = gauss_compare(
    "H84", [(1, 2), (1, 6), (-2, 3)], p0=F(2, 5), p1=F(3, 10), y1=F(1, 5), mid=(F(1, 4), F(3, 4)), width0=F(1, 64),
    ctl_power=(1, 2), ctl_swap=(6, 7), ctl_point=F(9, 10), cross_points=[F(3, 10), F(7, 20), F(2, 5), F(1, 2), F(3, 4)])
cf = sum(1 for v in controls.values() if not v)
emit("H84", ok, "p in (0, 1): (0, 2/5] series bound, [3/10, 1) Poisson side, [1/4, 3/4] cells", cases, cf, len(controls), T0, detail)
if not (extra_ok and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
