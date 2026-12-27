#!/usr/bin/env python3
"""H71 (round 5): signs of the Niemeier zeta functions at s = 8, 9, 10, 11, by exact rational
enclosures. Z_h(s) = K zeta(s) zeta(s-11) + (24 h - K) L(Delta, s), K = 65520/691.

Analytic inputs, not computed here: zeta(-3) = 1/120, zeta(-2) = 0, zeta(-1) = -1/12,
zeta(0) = -1/2; |tau(n)| <= (6/5) n^6 (Hecke's bound, proved in Lean in the trust base:
FrustratedOptimality.Leech.norm_tau_le); 0 < sum_{n>N} n^-s < N^(1-s)/(s-1).
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from fractions import Fraction as F

from round5_lib import emit, tau_list

T0 = time.time()
K = F(65520, 691)
HS = [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 16, 18, 22, 25, 30, 46]
NZ = 200
NL = 3000
SC = 10 ** 60                      # fixed-point scale; every rounding is outward

tau = tau_list(NL)
hecke_ok = all(5 * abs(tau[n]) <= 6 * n ** 6 for n in range(1, NL + 1))


def zeta_enclosure(s: int):
    lo = hi = 0
    for n in range(1, NZ + 1):
        q = SC // n ** s
        lo += q
        hi += q + 1
    tail_hi = -(-SC // ((s - 1) * NZ ** (s - 1)))
    return F(lo, SC), F(hi + tail_hi, SC)


def L_enclosure(s: int):
    lo = hi = 0
    for n in range(1, NL + 1):
        q = (tau[n] * SC) // n ** s          # floor, also for negative values
        lo += q
        hi += q + 1
    t = -(-6 * SC // (5 * (s - 7) * NL ** (s - 7)))
    return F(lo - t, SC), F(hi + t, SC)


def imul(c: F, iv):
    a, b = c * iv[0], c * iv[1]
    return (min(a, b), max(a, b))


def iadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


ZETA_NEG = {8: F(1, 120), 9: F(0), 10: F(-1, 12), 11: F(-1, 2)}     # zeta(s - 11)
zeta = {s: zeta_enclosure(s) for s in (8, 10, 11)}
zeta[9] = (F(1), F(2))                                              # multiplied by 0
L = {s: L_enclosure(s) for s in (8, 9, 10, 11)}


def Z(h: int, s: int):
    first = imul(K * ZETA_NEG[s], zeta[s])
    return iadd(first, imul(24 * h - K, L[s]))


def sign(iv) -> int:
    if iv[1] < 0:
        return -1
    if iv[0] > 0:
        return 1
    return 0


S = {(h, s): sign(Z(h, s)) for h in HS for s in (8, 9, 10, 11)}
decided = all(v != 0 for v in S.values())
t10 = all((S[(h, 10)] == -1) == (h <= 4) for h in HS)
t11 = all((S[(h, 11)] == -1) == (h <= 5) for h in HS)
t9 = all(S[(h, 9)] == 1 for h in HS if h >= 4)
tneg = all(S[(h, s)] == -1 for h in (0, 2, 3) for s in (8, 9, 10, 11))
ok = hecke_ok and decided and t10 and t11 and t9 and tneg
interval = {}
for h in HS:
    if h >= 4:
        interval[str(h)] = "(9, 10)" if S[(h, 10)] == -1 else "(10, 11)" if S[(h, 11)] == -1 else "(11, 12)"
controls = {
    "Z_5(10) < 0": S[(5, 10)] == -1,
    "Z_6(11) < 0": S[(6, 11)] == -1,
    "Z_3(9) > 0": S[(3, 9)] == 1,
    "Z_4(11) > 0": S[(4, 11)] == 1,
}
cf = sum(1 for v in controls.values() if not v)
width = {str(s): float(L[s][1] - L[s][0]) for s in L}
detail = {
    "Hecke bound |tau(n)| <= (6/5) n^6 for n <= 3000": hecke_ok,
    "all 76 signs decided by the enclosures": decided,
    "Z_h(10) < 0 exactly for h <= 4": t10, "Z_h(11) < 0 exactly for h <= 5": t11,
    "Z_h(9) > 0 for h >= 4": t9, "Z_h(8), Z_h(9), Z_h(10), Z_h(11) < 0 for h = 0, 2, 3": tneg,
    "signs at s = 8, 9, 10, 11": {str(h): [S[(h, s)] for s in (8, 9, 10, 11)] for h in HS},
    "interval containing a real zero (sign change, or the pole at 12)": interval,
    "enclosure of L(Delta, s) (decimal, display only)": {str(s): [float(L[s][0]), float(L[s][1])] for s in L},
    "enclosure width": width,
    "closest values (display only)": {"Z_6(11)": [float(x) for x in Z(6, 11)], "Z_4(10)": [float(x) for x in Z(4, 10)],
                                      "Z_4(9)": [float(x) for x in Z(4, 9)], "Z_5(11)": [float(x) for x in Z(5, 11)]},
    "thresholds c_h = 24h - K at which the sign changes (display only)": {
        "s = 10": float(K / 12 * zeta[10][0] / L[10][0]), "s = 11": float(K / 2 * zeta[11][0] / L[11][0])},
    "controls_hold(should be false)": controls,
    "statements_tried": 4 + len(controls),
}
emit("H71", ok, "19 Coxeter numbers, s = 8, 9, 10, 11", 76, cf, len(controls), T0, detail)
