#!/usr/bin/env python3
"""H91 (round 9). The three page-21 identities, modulo q^601, psi(q) = sum_{m>=0} q^(m(m+1)/2):
 (i)   sum q^(n(n+1)/2) (-q;q)_n          = psi(q) sum q^(2n)   / ((-q;q^2)_n     (q^4;q^4)_n)
 (ii)  1 + sum q^((n+1)(n+2)/2) (-q;q)_n  = psi(q) sum q^(4n)   / ((-q;q^2)_n     (q^4;q^4)_n)
 (iii) sum q^((n+1)(n+2)/2) (-q;q)_n      = psi(q) sum q^(2n+1) / ((-q;q^2)_(n+1) (q^4;q^4)_n)
Exact integers. One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time

from round5_lib import emit
from round9_lib import add_to, div_binom, mul_binom, psi_tri, shift, sinv1, smul

T0 = time.time()
N = 601
PSI = psi_tri(N)


def mock(off: int) -> list:
    """sum_n q^((n+off)(n+off+1)/2) (-q;q)_n."""
    s = [0] * N
    prod = [0] * N
    prod[0] = 1
    n = 0
    while (n + off) * (n + off + 1) // 2 < N:
        add_to(s, shift(prod, (n + off) * (n + off + 1) // 2))
        n += 1
        mul_binom(prod, n, 1)
    return s


def right(step: int, start: int, extra: bool, sign: int = 1) -> list:
    """sum_n q^(step n + start) / ((-sign... ; q^2)_(n or n+1) (q^4;q^4)_n): odd factors are (1 + sign q^(2j-1))."""
    s = [0] * N
    term = [0] * N
    term[start] = 1
    if extra:
        div_binom(term, 1, sign)
    n = 0
    while True:
        add_to(s, term)
        n += 1
        if step * n + start >= N:
            return s
        term = shift(term, step)
        div_binom(term, 2 * n + 1 if extra else 2 * n - 1, sign)
        div_binom(term, 4 * n, -1)


def bad(lhs: list, rhs: list):
    p = smul(PSI, rhs, N)
    return next((i for i in range(N) if lhs[i] != p[i]), None)


PSI1, PSI0 = mock(0), mock(1)
ONE_PSI0 = list(PSI0); ONE_PSI0[0] += 1
b = {"(i)": bad(PSI1, right(2, 0, False)), "(ii)": bad(ONE_PSI0, right(4, 0, False)), "(iii)": bad(PSI0, right(2, 1, True))}
ok = all(v is None for v in b.values())
ctl_first = {
    "K1 exponents 2n and 4n exchanged": (bad(PSI1, right(4, 0, False)), bad(ONE_PSI0, right(2, 0, False))),
    "K2 (q;q^2)_n in (i)": bad(PSI1, right(2, 0, False, sign=-1)),
    "K3 (-q;q^2)_n in (iii)": bad(PSI0, right(2, 1, False)),
}
controls = {"K1 exponents 2n and 4n exchanged": ctl_first["K1 exponents 2n and 4n exchanged"] == (None, None),
            "K2 (q;q^2)_n in (i)": ctl_first["K2 (q;q^2)_n in (i)"] is None,
            "K3 (-q;q^2)_n in (iii)": ctl_first["K3 (-q;q^2)_n in (iii)"] is None}
cf = sum(1 for v in controls.values() if not v)
quot = smul(PSI1, sinv1(PSI, 40), 40)
LEDGER = [1, 0, 1, -1, 2, -2, 4, -5, 7, -8, 12, -15, 20, -24, 32, -40]
nonvac = quot[:16] == LEDGER
detail = {"first failing exponent (None = identity holds through q^600)": b,
          "first 16 coefficients of psi_1/psi": quot[:16], "equal to the ledger entry p021-05": nonvac,
          "first failing exponents of the controls": {k: str(v) for k, v in ctl_first.items()},
          "controls (True = perturbed statement still holds)": controls}
emit("H91", ok, "exponents 0..600, three identities", 3 * N, cf, len(controls), T0, detail)
if not (nonvac and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
