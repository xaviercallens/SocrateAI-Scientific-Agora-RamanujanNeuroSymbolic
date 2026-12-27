#!/usr/bin/env python3
"""H62 (round 5): level-2 trace identities for Q/R and 1/phi (lost notebook pp. 106, 117, 118).
Exact integers and Fractions. One process, one JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from fractions import Fraction

from round5_lib import emit, kmul, sinv_newton, sigma_list, spow

T0 = time.time()
N = 200            # identities tested for 0 <= n <= N
M = 2 * N + 2      # series length

s3 = sigma_list(3, M)
s5 = sigma_list(5, M)
Q = [1] + [240 * s3[n] for n in range(1, M)]
R = [1] + [-504 * s5[n] for n in range(1, M)]
odd = [0] * M
for d in range(1, M, 2):
    for m in range(d, M, d):
        odd[m] += d
phi = [1] + [24 * odd[n] for n in range(1, M)]
s1 = sigma_list(1, M)
E2 = [1] + [-24 * s1[n] for n in range(1, M)]

Rinv = sinv_newton(R, M)
phinv = sinv_newton(phi, M)
QR = kmul(Q, Rinv, M)


def trace_series(pinv: list[int], k: int, sign_first: int, mult: int, shift: int = 0) -> list[int]:
    p = spow(pinv, k, M)
    return [sign_first * p[n] + mult * p[2 * n + shift] for n in range(N + 1)], p


# (i)
lhs_i = [3 * QR[n] + phinv[n] for n in range(N + 1)]
rhs_i = [4 * phinv[2 * n] for n in range(N + 1)]
ok_i = lhs_i == rhs_i
# (ii)
QR2 = kmul(QR, QR, M)
ph2 = kmul(phinv, phinv, M)
ok_ii = [9 * QR2[n] for n in range(N + 1)] == [ph2[n] + 8 * ph2[2 * n] for n in range(N + 1)]


def solve(rows: list[list[Fraction]], rhs: list[Fraction]):
    """Solve a square linear system over Q; None if singular."""
    n = len(rows)
    a = [r[:] + [b] for r, b in zip(rows, rhs)]
    for c in range(n):
        piv = next((i for i in range(c, n) if a[i][c] != 0), None)
        if piv is None:
            return None
        a[c], a[piv] = a[piv], a[c]
        a[c] = [v / a[c][c] for v in a[c]]
        for i in range(n):
            if i != c and a[i][c] != 0:
                f = a[i][c]
                a[i] = [v - f * w for v, w in zip(a[i], a[c])]
    return [a[i][n] for i in range(n)]


def fit(k: int, mult: int):
    """Is ((-1)^k [x^n] phi^-k + mult [x^2n] phi^-k) R^k in the span of Q^a R^b, 4a + 6b = 4k ?"""
    t, _ = trace_series(phinv, k, (-1) ** k, mult)
    tr = kmul(t, spow(R, k, N + 1), N + 1)
    monos = [(a, b) for b in range(0, k + 1) for a in range(0, k + 1) if 4 * a + 6 * b == 4 * k]
    basis = [kmul(spow(Q, a, N + 1), spow(R, b, N + 1), N + 1) for a, b in monos]
    d = len(monos)
    # choose d rows where the system is non-singular (first d indices, extended if needed)
    idx = list(range(d))
    sol = solve([[Fraction(basis[j][n]) for j in range(d)] for n in idx], [Fraction(tr[n]) for n in idx])
    if sol is None:
        return {"monomials": monos, "fit": None, "holds": False}
    holds = all(sum(sol[j] * basis[j][n] for j in range(d)) == tr[n] for n in range(N + 1))
    return {"monomials": [f"Q^{a} R^{b}" for a, b in monos], "coefficients": [str(c) for c in sol],
            "fitted_on_n": idx, "holds": holds, "verified_n": N + 1 - d}


iii = {str(k): fit(k, 2 ** (k + 1)) for k in (1, 2, 3, 4, 5, 6)}
ok_iii = all(iii[str(k)]["holds"] for k in (3, 4, 5, 6))
calib = iii["1"]["holds"] and iii["2"]["holds"] and iii["1"].get("coefficients") == ["3"] \
    and iii["2"].get("coefficients") == ["9"]

E2inv = sinv_newton(E2, M)
controls = {
    "(i) with 4 replaced by 2": lhs_i == [2 * phinv[2 * n] for n in range(N + 1)],
    "(i) with the sign of [x^n](1/phi) flipped": [3 * QR[n] - phinv[n] for n in range(N + 1)] == rhs_i,
    "(i) with [x^(2n+1)]": lhs_i == [4 * phinv[2 * n + 1] for n in range(N + 1)],
    "(i) with phi replaced by E2": [3 * QR[n] + E2inv[n] for n in range(N + 1)] == [4 * E2inv[2 * n] for n in range(N + 1)],
    "(iii) k = 3 with 2^k in place of 2^(k+1)": fit(3, 8)["holds"],
}
first_fail = {
    "(i) with 4 replaced by 2": next((n for n in range(N + 1) if lhs_i[n] != 2 * phinv[2 * n]), None),
    "(i) with [x^(2n+1)]": next((n for n in range(N + 1) if lhs_i[n] != 4 * phinv[2 * n + 1]), None),
}
cf = sum(1 for v in controls.values() if not v)
ok = ok_i and ok_ii and ok_iii and calib
detail = {
    "(i) holds for n <= N": ok_i, "(ii) holds for n <= N": ok_ii, "(iii)": iii,
    "calibration k = 1, 2 gives G_1 = 3 Q, G_2 = 9 Q^2": calib,
    "b_n = [x^n] 1/phi, n <= 6": phinv[:7], "[x^n] Q/R, n <= 4": QR[:5],
    "controls_hold(should be false)": controls, "first_failure_n": first_fail,
    "statements_tried": 2 + 4 + len(controls),
}
emit("H62", ok, f"0 <= n <= {N} (series to x^{M - 1}), k = 1..6", (N + 1) * 6, cf, len(controls), T0, detail)
