#!/usr/bin/env python3
"""H111 (round 10). (i) a_tri3(n) = sum_{|v|^2 = n} cos(2 pi (x+y+z)/3) = -r_3(n)/2, r_3(n)/4, (9 r_3(n/9) - r_3(n))/8 for n = 1, 2, 0 mod 3.
(ii) theta(q)^3 + 2 ((3 theta(q^9) - theta(q))/2)^3 = 3 a(q^2) theta(q^3) modulo q^2001.
a_tri3 is computed exactly as c_0 - (c_1 + c_2)/2 from the counts of x+y+z mod 3. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import ball3, theta3, dil, mul, ra_list, r_list

T0 = time.time()
N, Q = 400, 2001
cnt = [[0, 0, 0] for _ in range(N + 1)]
for x, y, z, n in ball3(N):
    cnt[n][(x + y + z) % 3] += 1
r3 = [sum(c) for c in cnt]
tri = [F(2 * c[0] - c[1] - c[2], 2) for c in cnt]


def formula(n: int, half: F = F(1, 4), nine: int = 9) -> F:
    if n % 3 == 1:
        return F(-r3[n], 2)
    if n % 3 == 2:
        return r3[n] * half
    return F(nine * (r3[n // 9] if n % 9 == 0 else 0) - r3[n], 8)


ok1 = all(tri[n] == formula(n) for n in range(1, N + 1))
th = theta3(Q)
a2 = ra_list(Q)
u2 = [3 * x - y for x, y in zip(dil(th, 9, Q), th)]            # 2 u, integers
assert all(v % 2 == 0 for v in u2)
u = [v // 2 for v in u2]
u3 = mul(mul(u, u, Q), u, Q)
th3 = mul(mul(th, th, Q), th, Q)


def identity(a_series: list, c: int = 3) -> bool:
    uu = u if c == 3 else [(c * x - y) for x, y in zip(dil(th, 9, Q), th)]
    cube = u3 if c == 3 else None
    if cube is None:
        # 2 ((c theta(q^9) - theta)/2)^3 = (c theta(q^9) - theta)^3 / 4
        w = mul(mul(uu, uu, Q), uu, Q)
        lhs4 = [4 * x + y for x, y in zip(th3, w)]
        rhs4 = [4 * v for v in mul([3 * t for t in a_series], dil(th, 3, Q), Q)]
        return lhs4 == rhs4
    lhs = [x + 2 * y for x, y in zip(th3, cube)]
    return lhs == mul([3 * t for t in a_series], dil(th, 3, Q), Q)


ok2 = identity(dil(a2, 2, Q))
pos = all(u3[n] == tri[n] * 1 for n in range(1, N + 1)) if False else None
# positive control: the Dirichlet coefficients of tri3 are those of ((3 theta(q^9) - theta(q))/2) restricted to one variable cubed?
# no: tri3 is NOT u^3. The correct link is (theta^3 + 2 u^3)/3 = sum over v with x+y+z = 0 mod 3, so a_tri3(n) = c_0 - (r_3 - c_0)/2:
c0_series = [x + 2 * y for x, y in zip(th3, u3)]
link = all(c0_series[n] == 3 * cnt[n][0] for n in range(N + 1))
controls = {"K1 r_3(n)/2 for n = 2 mod 3": all(tri[n] == formula(n, F(1, 2)) for n in range(1, N + 1)),
            "K2 the constant 3 replaced by 2 in front of theta(q^9)": identity(dil(a2, 2, Q), 2),
            "K3 a(q) in place of a(q^2)": identity(a2)}
cf = sum(1 for v in controls.values() if not v)
detail = {"a_tri3(1..12)": [str(v) for v in tri[1:13]], "r_3(1..12)": r3[1:13],
          "(i) holds for n <= 400": ok1, "(ii) holds modulo q^2001": ok2,
          "link: theta^3 + 2 u^3 = 3 * (series of the v with x+y+z = 0 mod 3), n <= 400": link,
          "note": "The plan's positive control ('u^3 has the coefficients a_tri3') was badly worded: the tested link is the line above, "
                  "which is what (ii) means; a_tri3 = c_0 - (r_3 - c_0)/2.",
          "sign of a_tri3(n) for 9 | n, n <= 400": sorted({(tri[n] > 0) - (tri[n] < 0) for n in range(9, N + 1, 9)}),
          "controls (True = perturbed statement still holds)": controls}
ok = ok1 and ok2
emit("H111", ok, "n <= 400 (i); modulo q^2001 (ii)", N + Q, cf, len(controls), T0, detail)
if not (link and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
