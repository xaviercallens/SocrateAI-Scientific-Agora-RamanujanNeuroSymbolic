#!/usr/bin/env python3
"""H90 (round 9). Modulo q^601: sum_{n>=0} q^(n+1)/((q;q)_n (q;q^2)_(n+1)) = -phi_1(-q)/phi(-q),
phi_1(q) = sum_{n>=0} q^((n+1)^2) (-q;q^2)_n, phi(-q) = sum_{m in Z} (-1)^m q^(m^2).
Tested as L * phi(-q) + phi_1(-q) = 0, exact integers. One JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time

from round5_lib import emit
from round9_lib import add_to, div_binom, mul_binom, series_a, shift, smul, theta_signed

T0 = time.time()
N = 601
TH = theta_signed(N)


def lhs(last_extra: bool) -> list:
    """sum q^(n+1)/((q;q)_n (q;q^2)_(n+1)) if last_extra, else with (q;q^2)_n."""
    s = [0] * N
    term = [0] * N
    term[1] = 1
    if last_extra:
        div_binom(term, 1, -1)
    n = 0
    while True:
        add_to(s, term)
        n += 1
        if n + 1 >= N:
            return s
        term = shift(term, 1)
        div_binom(term, n, -1)
        div_binom(term, 2 * n + 1 if last_extra else 2 * n - 1, -1)


def phi_k(start: int, minus: bool) -> list:
    """sum_n q^((n+start)^2) (-q;q^2)_n, evaluated at -q when minus (start = 0: phi_0, start = 1: phi_1)."""
    s = [0] * N
    prod = [0] * N
    prod[0] = 1
    n = 0
    while (n + start) ** 2 < N:
        e = (n + start) ** 2
        sign = (-1) ** e if minus else 1
        add_to(s, shift(prod, e), sign)
        n += 1
        mul_binom(prod, 2 * n - 1, -1 if minus else 1)
    return s


def first_bad(a: list):
    return next((i for i, v in enumerate(a) if v), None)


L = lhs(True)
P1m = phi_k(1, True)
res = [x + y for x, y in zip(smul(L, TH, N), P1m)]
ok = first_bad(res) is None
c1 = [x + y for x, y in zip(smul(lhs(False), TH, N), P1m)]
c2 = [x - y for x, y in zip(smul(L, TH, N), P1m)]
c3 = [x + y for x, y in zip(smul(L, TH, N), phi_k(1, False))]
controls = {"K1 (q;q^2)_n": first_bad(c1) is None, "K2 + phi_1(-q)": first_bad(c2) is None,
            "K3 phi_1(q)": first_bad(c3) is None}
cf = sum(1 for v in controls.values() if not v)
A = series_a(N)
pos = first_bad([x - y for x, y in zip(smul(A, TH, N), phi_k(0, True))]) is None
nonvac = all(L[i] > 0 for i in range(1, N)) and L[1:6] == [1, 2, 4, 7, 13]
detail = {"first coefficients of the left side": L[:16], "coefficient of q^600": str(L[600]),
          "first failing exponent of each control": {"K1": first_bad(c1), "K2": first_bad(c2), "K3": first_bad(c3)},
          "controls (True = perturbed statement still holds)": controls,
          "positive control p025-05 modulo q^601": pos, "non-vacuity (all coefficients positive, hand values)": nonvac}
emit("H90", ok, "exponents 0..600", N, cf, len(controls), T0, detail)
if not (pos and nonvac and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
