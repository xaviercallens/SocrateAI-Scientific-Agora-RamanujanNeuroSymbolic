#!/usr/bin/env python3
"""H122 (round 10). CuO2 plane (Lieb lattice): sites (x, y) in Z^2 not both odd; charge 2 at (even, even), -1 elsewhere.
b_x(n) = sum of q_x q_y over the sites y at squared distance n from x. Statement for n <= 2000:
from (0,0): 4 r_2(n/4) - 2 [n odd] r_2(n); from (1,0): sum_{u^2+v^2 = n} (-1)^(u+v). One JSON line."""
import sys
import time

from round5_lib import emit
from round10_lib import ball2

T0 = time.time()
N = 2000
PTS = list(ball2(N))


def charge(x: int, y: int, cu: int, ox: int) -> int:
    if x % 2 and y % 2:
        return 0
    return cu if (x % 2 == 0 and y % 2 == 0) else ox


def site(x0: tuple, cu: int = 2, ox: int = -1) -> list:
    b = [0] * (N + 1)
    q0 = charge(*x0, cu, ox)
    for dx, dy, n in PTS:
        if n:
            b[n] += q0 * charge(x0[0] + dx, x0[1] + dy, cu, ox)
    return b


r2 = [0] * (N + 1)
cb = [0] * (N + 1)
for x, y, n in PTS:
    r2[n] += 1
    cb[n] += -1 if (x + y) % 2 else 1
R = range(1, N + 1)
bCu, bO, bO2 = site((0, 0)), site((1, 0)), site((0, 1))
cu_formula = lambda n, c=2: 4 * (r2[n // 4] if n % 4 == 0 else 0) - (c * r2[n] if n % 2 else 0)
ok_cu = all(bCu[n] == cu_formula(n) for n in R)
ok_o = all(bO[n] == cb[n] for n in R) and bO == bO2
e = [v // 4 for v in r2]
dir_ok = all(bCu[n] == -8 * e[n] + (8 * e[n // 2] if n % 2 == 0 else 0) + (16 * e[n // 4] if n % 4 == 0 else 0) for n in R)
ok = ok_cu and ok_o
controls = {"K1 from Cu: 4 r_2(n/4) - [n odd] r_2(n)": all(bCu[n] == cu_formula(n, 1) for n in R),
            "K2 from O with charges (2, -2)": all(site((1, 0), 2, -2)[n] == cb[n] for n in R),
            "K3 from O: the checkerboard coefficient with the opposite sign": all(bO[n] == -cb[n] for n in R)}
cf = sum(1 for v in controls.values() if not v)
detail = {"b_Cu(1..10)": bCu[1:11], "b_O(1..10)": bO[1:11], "from Cu": ok_cu, "from O (both oxygen sites)": ok_o,
          "b_Cu(n) = -8 e(n) + 8 e(n/2) + 16 e(n/4), e = r_2/4 (the series 8 (2X - 1)(X + 1) zeta(s) L(s, chi_-4))": dir_ok,
          "controls (True = perturbed statement still holds)": controls}
emit("H122", ok and dir_ok, "1 <= n <= 2000, three sites", 3 * N, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not (ok and dir_ok):
    sys.exit(2)
