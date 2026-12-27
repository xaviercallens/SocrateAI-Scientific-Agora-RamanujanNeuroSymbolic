#!/usr/bin/env python3
"""H131 (round 10). Honeycomb layers of type t in {0, 1, 2}: the (m, k) in Z^2 (norm m^2 + mk + k^2) with m - k != t mod 3.
P_s(k, e) = (number of ordered pairs (atom of layer i, atom of layer i+k) at in-plane squared distance e, per cell, summed over i) / (2L).
Statement: P_s(k, e) = R_0(e) + R_1(e) + (1 - rho_k(s)) (R_1(e) - R_0(e))/2 for six words, all k < L, e <= 60, with R_0(e) = r_A(e/3),
R_1 = (r_A(e) - R_0(e))/2; and sum (R_0 - R_1) q^e = prod (1 - q^j)^3 / (1 - q^(3j)).
Pairs are counted from coordinates (classes of m - k mod 3 of the two atoms); r_A comes from a separate enumeration. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import ballA, ra_list, autocorr, Gauss

T0 = time.time()
EMAX = 60
cnt = [[0, 0, 0] for _ in range(EMAX + 1)]
for a, b, n in ballA(EMAX):
    cnt[n][(a - b) % 3] += 1
rA = ra_list(EMAX + 1)
R0 = [rA[e // 3] if e % 3 == 0 else 0 for e in range(EMAX + 1)]
R1 = [F(rA[e] - R0[e], 2) for e in range(EMAX + 1)]
WORDS = {"A": (0,), "AB": (0, 1), "ABC": (0, 1, 2), "ABAC": (0, 1, 0, 2), "ABCACB": (0, 1, 2, 0, 2, 1), "AAB": (0, 0, 1)}


def pairs(s: tuple, k: int, e: int, full: bool = False) -> F:
    n = len(s)
    tot = 0
    for i in range(n):
        t, u = s[i], s[(i + k) % n]
        for c in range(3):
            if c == t and not full:
                continue
            for cls in range(3):
                if (c + cls) % 3 == u and not full:
                    continue
                tot += cnt[e][cls]
    return F(tot, (3 if full else 2) * n)


def formula(s: tuple, k: int, e: int, swap: bool = False) -> F:
    rho = F(autocorr(s)[k], len(s))
    w = rho if swap else 1 - rho
    return R0[e] + R1[e] + w * (R1[e] - R0[e]) / 2


def holds(swap: bool = False, full: bool = False) -> bool:
    return all(pairs(s, k, e, full) == formula(s, k, e, swap) for s in WORDS.values() for k in range(len(s)) for e in range(EMAX + 1))


def product(e1: int) -> list:
    s = [1] + [0] * EMAX
    for j in range(1, EMAX + 1):
        for _ in range(e1):
            for i in range(EMAX, j - 1, -1):
                s[i] -= s[i - j]
    for j in range(3, EMAX + 1, 3):
        for i in range(j, EMAX + 1):
            s[i] += s[i - j]
    return s


bq = [R0[e] - R1[e] for e in range(EMAX + 1)]
ok_pairs = holds()
ok_prod = bq == product(3)
XS = [F(j, 20) for j in range(1, 20)]
order = True
for x in XS:
    g = Gauss(x)
    dA, dAB, dABC = (g.dsum(autocorr(WORDS[w]), 3) for w in ("A", "AB", "ABC"))
    order = order and dAB[0] > dABC[1] and dA[0] > dAB[1]
ok = ok_pairs and ok_prod
cases = sum(len(s) for s in WORDS.values()) * (EMAX + 1)
controls = {"K1 the formula with rho_k and 1 - rho_k exchanged": holds(swap=True),
            "K2 layers that are the full triangular lattice obey the same formula": holds(full=True),
            "K3 the product with (1 - q^j)^2": bq == product(2)}
cf = sum(1 for v in controls.values() if not v)
detail = {"R_0(0..12)": R0[:13], "R_1(0..12)": [str(v) for v in R1[:13]], "R_0 - R_1 (0..12)": [str(v) for v in bq[:13]],
          "pair formula": ok_pairs, "product": ok_prod,
          "consequence at x = j/20: D_AB > D_ABC and D_AA > D_AB (energy = const + (b(q)/2) * sum_k rho_k x^(k^2), b > 0)": order,
          "controls (True = perturbed statement still holds)": controls}
emit("H131", ok, "six words, all k < L, e <= 60", cases, cf, len(controls), T0, detail)
if not (order and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
