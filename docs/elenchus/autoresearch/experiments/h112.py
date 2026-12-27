#!/usr/bin/env python3
"""H112 (round 10). Counts c_j(n) of v in Z^3, |v|^2 = n, with L.v = +-j mod 5, for L = (1,2,3) (pent) and L' = (1,1,2) (pent2):
c_0 = c'_0, c_1 = c'_2, c_2 = c'_1 for n <= 400. With cos(2 pi/5) = (sqrt5 - 1)/4, cos(4 pi/5) = -(sqrt5 + 1)/4:
a = c_0 - (c_1 + c_2)/4 + (c_1 - c_2) sqrt5/4. Exact integers. One JSON line."""
import sys
import time

from round5_lib import emit
from round10_lib import ball3

T0 = time.time()
N = 400


def counts(L: tuple) -> list:
    c = [[0, 0, 0] for _ in range(N + 1)]
    for x, y, z, n in ball3(N):
        j = (L[0] * x + L[1] * y + L[2] * z) % 5
        c[n][min(j, 5 - j)] += 1
    return c


P, P2, P111 = counts((1, 2, 3)), counts((1, 1, 2)), counts((1, 1, 1))
r3 = [sum(c) for c in P]


def conj(a: list, b: list) -> bool:
    return all(a[n][0] == b[n][0] and a[n][1] == b[n][2] and a[n][2] == b[n][1] for n in range(1, N + 1))


ok_conj = conj(P, P2)
# rational and irrational parts (a = rat + irr * sqrt5), times 4
rat = lambda c: 4 * c[0] - c[1] - c[2]
irr = lambda c: c[1] - c[2]
ok_sum = all(rat(P[n]) + rat(P2[n]) == 2 * (5 * P[n][0] - r3[n]) and irr(P[n]) + irr(P2[n]) == 0 for n in range(1, N + 1))
ok_diff = all(rat(P[n]) == rat(P2[n]) and irr(P[n]) - irr(P2[n]) == 2 * (P[n][1] - P[n][2]) for n in range(1, N + 1))
nonrat = [n for n in range(1, 11) if P[n][1] != P[n][2]]
ok = ok_conj and ok_sum and ok_diff and bool(nonrat)
controls = {"K1 c_1 = c'_1 for all n": all(P[n][1] == P2[n][1] for n in range(1, N + 1)),
            "K2 the three equalities with L' = (1, 1, 1)": conj(P, P111),
            "K3 a_pent + a_pent2 = (5 c_0 - r_3)/4": all(rat(P[n]) + rat(P2[n]) == (5 * P[n][0] - r3[n]) for n in range(1, N + 1))}
cf = sum(1 for v in controls.values() if not v)
detail = {"(c_0, c_1, c_2) for pent, n = 1..6": P[1:7], "for pent2": P2[1:7], "n <= 10 with c_1 != c_2": nonrat,
          "number of n <= 400 with c_1 != c_2": sum(1 for n in range(1, N + 1) if P[n][1] != P[n][2]),
          "controls (True = perturbed statement still holds)": controls}
emit("H112", ok, "1 <= n <= 400", N, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
