#!/usr/bin/env python3
"""H89 (round 9). Tail of the asymptotic formula of psi_0, the sister of H88.
G_0(t) = sum_{n>=0} q^((n+1)(n+2)/2) (-q;q)_n at q = e^(-t); M_0(t) = (2/(5+sqrt5))^(1/2) (pi/t)^(1/2) exp(pi^2/(60t) - t/60);
c'_k from g'_k + 2 sum_j C(2k,2j) 100^j g'_(k-j) = 81^k and the shift -1/60. For t_j = 1/(10*2^j), j = 6..10,
R_j = (M_0 - G_0 - sum_{k<=5} c'_k t^k)/t^6 must satisfy (a) |R_j - c'_6| <= 2|c'_7| t_j, (b) |R_j - c'_6 - c'_7 t_j| <= 2|c'_8| t_j^2.
Integer interval arithmetic at 2^-PP (class Ctx of h88.py through round9_lib). One JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round9_lib import Ctx9, mordell_coefficients, precision

T0 = time.time()
JS = [6, 7, 8, 9, 10]
TS = {j: F(1, 10 * 2 ** j) for j in JS}
C, G = mordell_coefficients(9, F(-1, 60))

ENC = {}
for j in JS:
    cx = Ctx9(precision(j))
    g0, n0 = cx.G0_iv(TS[j])
    ENC[j] = {"cx": cx, "g0": g0, "n": n0,
              "m_stmt": cx.M_gen(TS[j], F(-1, 60), True),
              "m_shift": cx.M_gen(TS[j], F(11, 60), True),
              "m_const": cx.M_gen(TS[j], F(-1, 60), False)}


def R(j, c, m, g):
    one = ENC[j]["cx"].ONE
    t = TS[j]
    T = sum(c[k] * t ** k for k in range(6))
    return (F(m[0] - g[1], one) - T) / t ** 6, (F(m[1] - g[0], one) - T) / t ** 6


def holds(j, r, c):
    t = TS[j]
    a = max(abs(r[0] - c[6]), abs(r[1] - c[6])) <= 2 * abs(c[7]) * t
    p = c[6] + c[7] * t
    b = max(abs(r[0] - p), abs(r[1] - p)) <= 2 * abs(c[8]) * t * t
    return a and b


def stmt(c, mkey="m_stmt"):
    return all(holds(j, R(j, c, ENC[j][mkey], ENC[j]["g0"]), c) for j in JS)


RS = {j: R(j, C, ENC[j]["m_stmt"], ENC[j]["g0"]) for j in JS}
ok = stmt(C)
c6 = list(C); c6[6] = C[6] * F(1001, 1000)
controls = {
    "K1 integrand cosh(3y) (9^k)": stmt(mordell_coefficients(3, F(-1, 60))[0]),
    "K2 integrand 1 (1^k)": stmt(mordell_coefficients(1, F(-1, 60))[0]),
    "K3 shift +11/60 in M_0 and c'": stmt(mordell_coefficients(9, F(11, 60))[0], "m_shift"),
    "K4 constant 2/(5 - sqrt5)": stmt(C, "m_const"),
    "K5 c'_6 * 1001/1000": stmt(c6),
}
cf = sum(1 for v in controls.values() if not v)

# positive control: the psi_1 data of H88 at j = 6 with this code path (Ctx.G_iv, M_gen with 5 - sqrt5, +11/60)
cx = ENC[6]["cx"]
C1 = mordell_coefficients(3, F(11, 60))[0]
g1, _ = cx.G_iv(TS[6])
pos = holds(6, R(6, C1, cx.M_gen(TS[6], F(11, 60), False), g1), C1)
hand = C[0] == 1 and C[1] == -2 and C[2] == 18 and G[1] == -119 and G[2] == 129361
nonvac = RS[10][1] - RS[10][0] < abs(C[6]) / 10 and 2 * abs(C[7]) * TS[10] < abs(C[6]) / 10


def fl(x):
    return float(x)


detail = {
    "c'_0..c'_8": [str(c) for c in C], "g'_0..g'_4": G[:5], "hand values c'_0..2 = 1, -2, 18 and g'_1, g'_2 reproduced": hand,
    "R_j enclosures (display only)": {j: [fl(RS[j][0]), fl(RS[j][1])] for j in JS},
    "c'_6 + c'_7 t_j (display only)": {j: fl(C[6] + C[7] * TS[j]) for j in JS},
    "width of R_j (display only)": {j: fl(RS[j][1] - RS[j][0]) for j in JS},
    "terms summed": {j: ENC[j]["n"] for j in JS}, "bits": {j: ENC[j]["cx"].PP for j in JS},
    "controls (True = perturbed statement still holds)": controls,
    "positive control psi_1 (H88) at j = 6": pos, "non-vacuity": nonvac,
}
emit("H89", ok, "t = 1/(10 * 2^j), j = 6..10", len(JS), cf, len(controls), T0, detail)
if not (pos and nonvac and hand and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
