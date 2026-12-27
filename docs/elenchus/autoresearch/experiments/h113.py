#!/usr/bin/env python3
"""H113 (round 10). (i) Among the 124 non-zero L in (Z/5)^3, c_1^L(n) = c_2^L(n) for all n <= 200 exactly for the 24 vectors with
entries 0, +-1, +-2 in some order. (ii) (5 theta(q^5)^2 - theta(q)^2)/4 = prod (1 - q^n)(1 - q^(4n))(1 + q^(10n-5)) modulo q^2001,
and it is the generating function of sum_{x^2+y^2 = n} cos(2 pi (x + 2y)/5) (computed as c_0 - (c_1 + c_2)/4 after checking c_1 = c_2).
One JSON line."""
import sys
import time
from itertools import product

from round5_lib import emit
from round10_lib import ball3, ball2, theta3, dil, mul

T0 = time.time()
N, Q = 200, 2001
pts = list(ball3(N))
zero_set, other = [], []
for L in product(range(5), repeat=3):
    if L == (0, 0, 0):
        continue
    d = [0] * (N + 1)
    for x, y, z, n in pts:
        j = (L[0] * x + L[1] * y + L[2] * z) % 5
        if j in (1, 4):
            d[n] += 1
        elif j:
            d[n] -= 1
    (zero_set if not any(d[1:]) else other).append(L)


def typ(L: tuple) -> tuple:
    return tuple(sorted(min(c, 5 - c) for c in L))


ok1 = len(zero_set) == 24 and all(typ(L) == (0, 1, 2) for L in zero_set) and all(typ(L) != (0, 1, 2) for L in other)
th = theta3(Q)
lhs4 = [5 * x - y for x, y in zip(mul(dil(th, 5, Q), dil(th, 5, Q), Q), mul(th, th, Q))]


def prod(sign: int) -> list:
    s = [0] * Q
    s[0] = 1
    for step, start, sg in ((1, 1, -1), (4, 4, -1), (10, 5, sign)):
        k = start
        while k < Q:
            if sg < 0:
                for i in range(Q - 1, k - 1, -1):
                    s[i] -= s[i - k]
            else:
                for i in range(Q - 1, k - 1, -1):
                    s[i] += s[i - k]
            k += step
    return s


pr = prod(1)
ok2 = lhs4 == [4 * v for v in pr]
c = [[0, 0, 0] for _ in range(Q)]
for x, y, n in ball2(Q - 1):
    j = (x + 2 * y) % 5
    c[n][min(j, 5 - j)] += 1
ok3 = all(v[1] == v[2] for v in c) and all(4 * v[0] - v[1] - v[2] == 4 * pr[n] for n, v in enumerate(c))
ok = ok1 and ok2 and ok3
one_zero = [L for L in zero_set + other if sorted(min(x, 5 - x) for x in L).count(0) == 1]
lhs4_k3 = [4 * x - y for x, y in zip(mul(dil(th, 5, Q), dil(th, 5, Q), Q), mul(th, th, Q))]
controls = {"K1 (i) with 'exactly the vectors with one zero entry'": sorted(zero_set) == sorted(one_zero),
            "K2 the product with (1 - q^(10n-5))": lhs4 == [4 * v for v in prod(-1)],
            "K3 the constant 5 replaced by 4": lhs4_k3 == [4 * v for v in pr]}
cf = sum(1 for v in controls.values() if not v)
detail = {"number of L with c_1 = c_2 for all n <= 200": len(zero_set), "types of these L": sorted({typ(L) for L in zero_set}),
          "product coefficients 0..12": pr[:13], "(ii) product identity modulo q^2001": ok2,
          "(ii) generating function of the charged sums of Z^2, n <= 2000": ok3,
          "controls (True = perturbed statement still holds)": controls}
emit("H113", ok, "124 vectors L, n <= 200 (i); modulo q^2001 (ii)", 124 + 2 * Q, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
