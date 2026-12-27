#!/usr/bin/env python3
"""After-run note of H143 (round 10), not part of the frozen experiment. The search returned two products that the hypothesis file had
predicted not to exist. This script checks them, and the reason why control K2 did not fail, on 2001 coefficients with exact integers:
  (A) kagome q = 0:   (4 a(q^4) - a(q))/3 = theta_4(q) theta_4(q^3)      (a = theta series of A2, by enumeration);
  (B) CuO2 from Cu:   4 theta_3(q^4)^2 - 2 (theta_3(q)^2 - theta_3(-q)^2)/2 = 4 eta(q)^2 eta(q^8)^5 / (eta(q^2) eta(q^4)^2 eta(q^16)^2);
  (C) K2: what the search returns for the sqrt5 order when the period is limited to 12.
One JSON line."""
import os
import sys
import time

sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "scripts")))
import rama_search as rs                                              # noqa: E402

from round5_lib import emit, euler_series, spow, sinv                 # noqa: E402
from round10_lib import ra_list, theta3, theta4, dil, mul, ball2      # noqa: E402

T0 = time.time()
Q = 2001
a = ra_list(Q)
lhs_a = [4 * x - y for x, y in zip(dil(a, 4, Q), a)]
rhs_a = [3 * v for v in mul(theta4(Q), dil(theta4(Q), 3, Q), Q)]
ok_a = lhs_a == rhs_a
t3 = theta3(Q)
sq = mul(t3, t3, Q)
cu = [4 * x - (2 * y if n % 2 else 0) for n, (x, y) in enumerate(zip(mul(dil(t3, 4, Q), dil(t3, 4, Q), Q), sq))]
e = euler_series(Q)


def eta(k: int, p: int) -> list:
    s = spow(dil(e, k, Q), abs(p), Q)
    return s if p > 0 else sinv(s, Q)


prod = [4] + [0] * (Q - 1)
for k, p in ((1, 2), (8, 5), (2, -1), (4, -2), (16, -2)):
    prod = mul(prod, eta(k, p), Q)
ok_b = cu == prod
c5 = [[0, 0, 0] for _ in range(160)]
for x, y, n in ball2(159):
    j = (x + 2 * y) % 5
    c5[n][min(j, 5 - j)] += 1
five = [v[0] - v[1] // 2 for v in c5]
cand12, _ = rs.search(five, 12)
cand24, _ = rs.search(five, 24)
detail = {"(A) 4 a(q^4) - a(q) = 3 theta_4(q) theta_4(q^3) modulo q^2001": ok_a,
          "(B) the CuO2 series from Cu equals the product modulo q^2001": ok_b,
          "(C) sqrt5 order with maximal period 12": None if cand12 is None else {"expression": cand12.expression, "twist": cand12.twist, "period length": len(cand12.period)},
          "(C) with maximal period 24": {"expression": cand24.expression, "twist": cand24.twist, "period length": len(cand24.period)}}
emit("H143-after", ok_a and ok_b, "modulo q^2001", 2 * Q, 0, 0, T0, detail)
