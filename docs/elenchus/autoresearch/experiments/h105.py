#!/usr/bin/env python3
"""H105 (round 9). D_s(x) = sum_{k>=1} rho_k(s) x^(k^2). Statement: D_9R(1/2) > D_dhcp(1/2) and D_9R(99/100) < D_dhcp(99/100),
9R = ABCBCACAB, dhcp = ABAC. Exact rationals, partial sums to K = 150, tail of each sum at most x^(151^2)/(1-x); an inequality is
accepted only when the gap of the partial sums exceeds twice the tail bound. Reported, not part of the statement: a bracket of a
sign change on the grid j/1000. One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round9_lib import autocorr, rho_sum, tail_bound

T0 = time.time()
K = 150
R9 = (0, 1, 2, 1, 2, 0, 2, 0, 1)
DH = (0, 1, 0, 2)


def sign(x: F):
    """+1 if D_9R(x) > D_dhcp(x) certainly, -1 if < certainly, 0 if undecided."""
    c = {}
    g = rho_sum(R9, x, K, c) - rho_sum(DH, x, K, c)
    t = 2 * tail_bound(x, K)
    return 1 if g > t else (-1 if g < -t else 0)


s_lo, s_hi = sign(F(1, 2)), sign(F(99, 100))
ok = s_lo == 1 and s_hi == -1
controls = {"K1 D_9R > D_dhcp at both points": s_lo == 1 and s_hi == 1, "K2 D_9R < D_dhcp at both points": s_lo == -1 and s_hi == -1}
cf = sum(1 for v in controls.values() if not v)
lo, hi = 500, 990
while hi - lo > 1:
    mid = (lo + hi) // 2
    sg = sign(F(mid, 1000))
    if sg == 1:
        lo = mid
    elif sg == -1:
        hi = mid
    else:
        break
hex9 = F(autocorr(R9)[2], 9)
hexd = F(autocorr(DH)[2], 4)
nonvac = hex9 == F(2, 3) and hexd == F(1, 2) and autocorr(R9)[1] == 0 and autocorr(DH)[1] == 0 and sorted(R9.count(t) for t in range(3)) == [3, 3, 3]
detail = {"sign of D_9R - D_dhcp at 1/2 and at 99/100": [s_lo, s_hi],
          "reported: a sign change lies between (grid j/1000)": [str(F(lo, 1000)), str(F(hi, 1000))],
          "hexagonality rho_2 of 9R and dhcp": [str(hex9), str(hexd)], "non-vacuity (hand values of the hypothesis file)": nonvac,
          "controls (True = perturbed statement still holds)": controls}
emit("H105", ok, "x = 1/2 and x = 99/100", 2, cf, len(controls), T0, detail)
if not (nonvac and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
