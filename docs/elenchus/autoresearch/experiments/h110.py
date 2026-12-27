#!/usr/bin/env python3
"""H110 (round 10). For v in Z^3 with |v|^2 = n the number of odd coordinates is n mod 4; statement:
sum_{|v|^2 = n} (-1)^(v_1 + ... + v_k) = r_3(n) * kappa_k(n mod 4) for n <= 400, k = 0..3 (kappa = Krawtchouk values).
Brute force over the ball, exact fractions. One JSON line; "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F
from itertools import product

from round5_lib import emit
from round10_lib import ball3

T0 = time.time()
N = 400
KAPPA = {0: (1, 1, 1, 1), 1: (1, F(1, 3), F(-1, 3), -1), 2: (1, F(-1, 3), F(-1, 3), 1), 3: (1, -1, 1, -1)}
r3 = [0] * (N + 1)
S = {k: [0] * (N + 1) for k in range(4)}
for x, y, z, n in ball3(N):
    r3[n] += 1
    v = (x, y, z)
    for k in range(4):
        S[k][n] += -1 if sum(v[:k]) % 2 else 1


def holds(kappa: dict, mod: int = 4) -> bool:
    return all(S[k][n] == r3[n] * kappa[k][n % mod] for k in kappa for n in range(1, N + 1))


ok = holds(KAPPA)
seen = sorted({n % 4 for n in range(1, N + 1) if r3[n]})
# K2: Z^4, k = 1: is the signed sum r_4(n) times a function of n mod 4?
M4 = 60
r4 = [0] * (M4 + 1)
s4 = [0] * (M4 + 1)
R = 7
for v in product(range(-R, R + 1), repeat=4):
    n = sum(c * c for c in v)
    if n <= M4:
        r4[n] += 1
        s4[n] += -1 if v[0] % 2 else 1
ratios = {}
for n in range(1, M4 + 1):
    if r4[n]:
        ratios.setdefault(n % 4, set()).add(F(s4[n], r4[n]))
k2_holds = all(len(v) == 1 for v in ratios.values())
controls = {"K1 kappa_1 and kappa_2 exchanged": holds({1: KAPPA[2], 2: KAPPA[1]}),
            "K2 in Z^4, k = 1: the signed sum is r_4(n) times a function of n mod 4 (n <= 60)": k2_holds,
            "K3 k = 2 with a function of n mod 2 (values 1, -1/3)": holds({2: (1, F(-1, 3))}, 2)}
cf = sum(1 for v in controls.values() if not v)
detail = {"first signed sums, k = 1, n = 1..8": S[1][1:9], "k = 2": S[2][1:9], "k = 3": S[3][1:9], "r_3(1..8)": r3[1:9],
          "residues n mod 4 with r_3(n) > 0 (non-vacuity)": seen,
          "Z^4, k = 1: distinct ratios by n mod 4": {str(k): sorted(str(x) for x in v) for k, v in ratios.items()},
          "controls (True = perturbed statement still holds)": controls}
emit("H110", ok, "1 <= n <= 400, k = 0..3", 4 * N, cf, len(controls), T0, detail)
if not (seen == [0, 1, 2, 3] and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
