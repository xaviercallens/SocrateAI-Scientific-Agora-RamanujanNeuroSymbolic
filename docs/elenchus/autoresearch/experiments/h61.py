#!/usr/bin/env python3
"""H61 (round 5): involution law D(u) D(-u/D(u)) = 1 for the zeros of Ramanujan's entire
Rogers-Ramanujan function (lost notebook p. 57). Exact integer power series only.

D(u) = 1 - sum_{k>=1} y_k u^k solves  sum_{j,k} (-1)^(j+k) D^j u^k x^(e(j,k))/(x;x)_k = 0,
e(j,k) = j(j+1) + k(j+1) + k(k-1)/2  (q-binomial theorem applied to (u x^(j+1); x)_inf).
With D = 1 - w:  sum_{k,i} A[k][i] u^k w^i = 0,  A[k][i] = (-1)^(k+i) c[k][i]/(x;x)_k,
c[k][i] = sum_j (-1)^j binom(j,i) x^(e(j,k)).

One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE.
"""
from __future__ import annotations

import time
from math import factorial

from round5_lib import emit, kmul, sinv, jacobi_series

T0 = time.time()
X = 80   # precision in x
U = 8    # precision in u (orders u^0 .. u^8)


def gbinom(j: int, i: int) -> int:
    """Generalised binomial coefficient binom(j, i) for any integer j, i >= 0."""
    num = 1
    for t in range(i):
        num *= (j - t)
    return num // factorial(i)   # exact


def qpoch_inv(k: int, n: int) -> list[int]:
    """1/(x;x)_k modulo x^n."""
    p = [1] + [0] * (n - 1)
    for t in range(1, k + 1):
        for d in range(n - 1, t - 1, -1):
            p[d] -= p[d - t]
    return sinv(p, n)


ZERO = [0] * X
ONE = [1] + [0] * (X - 1)


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def bmul(p, q):
    """Product of two series in u (lists of U+1 series in x), modulo (u^(U+1), x^X)."""
    r = [ZERO[:] for _ in range(U + 1)]
    for a in range(U + 1):
        if not any(p[a]):
            continue
        for b in range(U + 1 - a):
            if any(q[b]):
                r[a + b] = add(r[a + b], kmul(p[a], q[b], X))
    return r


# ---- coefficients A[k][i] ------------------------------------------------------------------
A = [[None] * (U + 1) for _ in range(U + 1)]
for k in range(U + 1):
    inv = qpoch_inv(k, X)
    for i in range(U + 1):
        c = [0] * X
        for j in range(-60, 61):
            e = j * (j + 1) + k * (j + 1) + k * (k - 1) // 2
            assert e >= 0
            if e < X:
                c[e] += (-1) ** (j % 2) * gbinom(j, i)
        s = (-1) ** ((k + i) % 2)
        A[k][i] = kmul([s * v for v in c], inv, X)

J3 = [0] * X                      # (x^2;x^2)_inf^3
for m, v in enumerate(jacobi_series(X)):
    if 2 * m < X:
        J3[2 * m] = v
pre_ok = (A[0][0] == ZERO) and (A[0][1] == [-v for v in J3])
J3inv = sinv(J3, X)

# ---- solve for w = sum y_k u^k by fixed-point iteration ----------------------------------------
w = [ZERO[:] for _ in range(U + 1)]
for _ in range(U + 1):
    pw = [[ONE[:]] + [ZERO[:] for _ in range(U)]]
    for i in range(1, U + 1):
        pw.append(bmul(pw[-1], w))
    rest = [ZERO[:] for _ in range(U + 1)]
    for k in range(U + 1):
        for i in range(U + 1):
            if (k, i) == (0, 1):
                continue
            for d in range(k, U + 1):
                t = pw[i][d - k]
                if any(t):
                    rest[d] = add(rest[d], kmul(A[k][i], t, X))
    w = [ZERO[:]] + [kmul(rest[d], J3inv, X) for d in range(1, U + 1)]
y = w                               # y[k] = y_k, k = 1..U
resid = [ZERO[:] for _ in range(U + 1)]
pw = [[ONE[:]] + [ZERO[:] for _ in range(U)]]
for i in range(1, U + 1):
    pw.append(bmul(pw[-1], w))
for k in range(U + 1):
    for i in range(U + 1):
        for d in range(k, U + 1):
            t = pw[i][d - k]
            if any(t):
                resid[d] = add(resid[d], kmul(A[k][i], t, X))
solved = all(r == ZERO for r in resid)

# ---- Ramanujan's closed forms ------------------------------------------------------------------
psi = [0] * X
m = 0
while m * (m + 1) // 2 < X:
    psi[m * (m + 1) // 2] = 1
    m += 1
psi2 = kmul(psi, psi, X)
psi6 = kmul(kmul(psi2, psi2, X), psi2, X)


def geom_inv(ts):
    p = [1] + [0] * (X - 1)
    for t in ts:
        for d in range(X - 1, t - 1, -1):
            p[d] -= p[d - t]
    return sinv(p, X)


y1_cf = kmul(geom_inv([1]), sinv(psi2, X), X)
odd_lambert = [0] * X
for mm in range(1, X, 2):
    for d in range(mm, X, mm):
        odd_lambert[d] += mm
num = [0] * X
num[1] += 1
num[3] += 1
t1 = kmul(kmul(num, geom_inv([1, 2, 3]), X), sinv(psi2, X), X)
t2 = kmul(kmul(odd_lambert, geom_inv([1, 1, 1]), X), sinv(psi6, X), X)
y3_cf = [a - b for a, b in zip(t1, t2)]

y1y3 = kmul(y[1], y[3], X)
y1y5 = kmul(y[1], y[5], X)
y3sq = kmul(y[3], y[3], X)
y1c_y3 = kmul(kmul(kmul(y[1], y[1], X), y[1], X), y[3], X)

tests = {
    "y1 = 1/((1-x) psi^2)": y[1] == y1_cf,
    "y3 = Ramanujan's closed form": y[3] == y3_cf,
    "y2 = 0": y[2] == ZERO,
    "y4 = y1 y3": y[4] == y1y3,
    "y6 = 2 y1 y5 + y3^2 - y1^3 y3": y[6] == [2 * a + b - c for a, b, c in zip(y1y5, y3sq, y1c_y3)],
}

# ---- the involution ----------------------------------------------------------------------------
D = [ONE[:]] + [[-v for v in y[k]] for k in range(1, U + 1)]


def binv(p):
    """Inverse in u of a series with p[0] = 1."""
    r = [ONE[:]] + [ZERO[:] for _ in range(U)]
    for d in range(1, U + 1):
        s = ZERO[:]
        for a in range(1, d + 1):
            if any(p[a]):
                s = add(s, kmul(p[a], r[d - a], X))
        r[d] = [-v for v in s]
    return r


Dinv = binv(D)


def compose(sign: int):
    """D(sign * u / D(u)) modulo u^(U+1)."""
    v = [ZERO[:]] + [[sign * c for c in Dinv[d - 1]] for d in range(1, U + 1)]
    out = [ONE[:]] + [ZERO[:] for _ in range(U)]
    vp = [ONE[:]] + [ZERO[:] for _ in range(U)]
    for k in range(1, U + 1):
        vp = bmul(vp, v)
        for d in range(U + 1):
            if any(vp[d]):
                out[d] = add(out[d], [-c for c in kmul(y[k], vp[d], X)])
    return out


UNIT = [ONE[:]] + [ZERO[:] for _ in range(U)]
inv_minus = bmul(D, compose(-1)) == UNIT
inv_plus = bmul(D, compose(+1)) == UNIT
tests["D(u) D(-u/D(u)) = 1 mod u^9"] = inv_minus

# ---- independent computation: the n-th zero from the one-variable equation -----------------------


def zero_series(n: int, T: int) -> list[int]:
    ks = [k for k in range(0, n + 40) if (k - n) * (k - n + 1) < T]
    invs = {}
    for k in ks:
        p = [1] + [0] * (T - 1)
        for t in range(1, k + 1):
            for d in range(T - 1, t - 1, -1):
                p[d] -= p[d - t]
        iv = sinv(p, T)
        e = (k - n) * (k - n + 1)
        invs[k] = [0] * e + iv[:T - e]
    Dn = [1] + [0] * (T - 1)
    for _ in range(9):
        f = [0] * T
        fp = [0] * T
        pk = [1] + [0] * (T - 1)          # (-D)^(k-1), starting at k = 0 with (-D)^(-1) unused
        negD = [-v for v in Dn]
        pows = [[1] + [0] * (T - 1)]
        for k in range(1, max(ks) + 1):
            pows.append(kmul(pows[-1], negD, T))
        for k in ks:
            f = [a + b for a, b in zip(f, kmul(pows[k], invs[k], T))]
            if k >= 1:
                fp = [a - k * b for a, b in zip(fp, kmul(pows[k - 1], invs[k], T))]
        s = fp[0]
        assert s in (1, -1)
        fpinv = [s * v for v in sinv([s * v for v in fp], T)]
        corr = kmul(f, fpinv, T)
        Dn = [a - b for a, b in zip(Dn, corr)]
    return Dn


indep = {}
for n in (10, 11):
    T = min(X + n, (U + 1) * n)
    Dn = zero_series(n, T)
    pred = [1] + [0] * (T - 1)
    for k in range(1, U + 1):
        for d in range(X):
            if k * n + d < T:
                pred[k * n + d] -= y[k][d]
    indep[str(n)] = {"T": T, "agree": Dn == pred}
tests["D(x^n) is the n-th zero, n = 10, 11 (independent Newton iteration)"] = all(v["agree"] for v in indep.values())

controls = {
    "y6 = 2 y1 y5 + y3^2": y[6] == [2 * a + b for a, b in zip(y1y5, y3sq)],
    "y6 = y1 y5 + y3^2 - y1^3 y3": y[6] == [a + b - c for a, b, c in zip(y1y5, y3sq, y1c_y3)],
    "y4 = 2 y1 y3": y[4] == [2 * a for a in y1y3],
    "D(u) D(+u/D(u)) = 1": inv_plus,
}
cf = sum(1 for v in controls.values() if not v)
ok = pre_ok and solved and all(tests.values())
detail = {
    "precision": {"u": U, "x": X},
    "A00_is_zero_and_A01_is_minus_Jacobi": pre_ok,
    "residual_zero_mod_u9_x80": solved,
    "tests": tests,
    "independent": indep,
    "controls_hold(should be false)": controls,
    "y_k first 8 coefficients": {str(k): y[k][:8] for k in range(1, U + 1)},
    "y8 = 0 ?": y[8] == ZERO,
    "y_k x-order": {str(k): next((i for i, v in enumerate(y[k]) if v), None) for k in range(1, U + 1)},
    "statements_tried": len(tests) + len(controls),
}
emit("H61", ok, "u^0..u^8, x^0..x^79; zeros n = 10, 11 to x^90, x^91", (U + 1) * X * len(tests),
     cf, len(controls), T0, detail)
