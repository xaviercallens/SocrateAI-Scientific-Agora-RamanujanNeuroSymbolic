"""Exact checks for lost notebook page 59 (image lost_nb_p-095.jpg). See pages/p059.md and ledger/p059.json.

Entries 01-14: the factors listed for the crank coefficients lambda_13..lambda_26 (a_k = x^k + x^-k).
The check is exact divisibility of x^n lambda_n(x) by the listed product, as polynomials in x (the qcheck
variable q stands for x): rhs = product times the power-series quotient cut at the degree a polynomial
quotient would have, which equals lhs exactly when the division is exact.
Entries 16, 17: genuine q-series, at a rational value of the parameter.
"""
import importlib.util
import os
from fractions import Fraction as F

from qcheck import PS, q, qpoch, agree  # noqa: F401

_spec = importlib.util.spec_from_file_location("p058_shared", os.path.join(os.path.dirname(os.path.abspath(__file__)), "p058.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
lam, pal, prod = _m.lam, _m.pal, _m.prod
a1, a2, a1m, a2p, a3p, c5, b5, R7, R11 = _m.a1, _m.a2, _m.a1m, _m.a2p, _m.a3p, _m.c5, _m.b5, _m.R7, _m.R11

LIST = {
    13: [a1m, c5],
    14: [a2p, a3p, b5],
    15: [a1, a2, R11],
    16: [a3p, R7, R11],
    17: [a2p, a3p, R11],
    18: [b5, R7, R11],
    19: [a2, a1m, b5, R7],
    20: [a3p, c5, R11],
    21: [a1, a2, a3p, c5, R11],
    22: [a2, a3p, a1m],
    23: [a1m, b5],
    24: [a3p, b5, R7],
    25: [a2, a1m, R11],
    26: [a2, a3p, R7],
}


def trunc(s, d):
    return PS(PS._lift(s).c[: d + 1])


def divides(n):
    def f():
        L, D = lam(n), prod(LIST[n])
        degD = max(i for i, c in enumerate(D.c) if c)
        return L, D * trunc(L / D, 2 * n - degD)
    return f


def qp(e):
    return PS([0] * e + [1]) if 0 <= e < PS.N else PS([0])


def A(x, k):
    x = F(x)
    return x ** k + x ** (-k)


def lambert(a, a0):
    """(1+a) sum_{n in Z} (-1)^n q^{n(n+1)/2}/(1+a q^n)  against
    1 + sum_{m>=1} (-1)^m sum_{k>=1} (-1)^{k-1} q^{m(m+1)/2 + m(k-1)} (a_k + a_{k-1}),  a_k = a^k + a^-k,
    with a_0 replaced by a0 (the page writes a_1 + 1, i.e. a0 = 1; the expansion needs a0 = 2)."""
    a = F(a)
    lhs = PS([1]) / (1 + a)
    for n in range(1, 12):
        t = n * (n + 1) // 2
        lhs = lhs + (-1) ** n * (qp(t) / (1 + a * qp(n)) + qp(t) / (a + qp(n)))
    lhs = (1 + a) * lhs
    rhs = PS([1])
    for m in range(1, 12):
        for k in range(1, 62):
            e = m * (m + 1) // 2 + m * (k - 1)
            if e >= PS.N:
                break
            prev = A(a, k - 1) if k > 1 else F(a0)
            rhs = rhs + (-1) ** m * (-1) ** (k - 1) * (A(a, k) + prev) * qp(e)
    return lhs, rhs


def crank_formula(x):
    """{1 + sum_{m>=1} (-1)^{m-1} sum_{k>=1} q^{m(m+1)/2 + m(k-1)} (a_k - a_{k-1})}/(q;q)_inf, a_0 = 2,
    against prod (1-q^n)/((1-x q^n)(1-q^n/x))."""
    x = F(x)
    num = PS([1])
    for m in range(1, 12):
        for k in range(1, 62):
            e = m * (m + 1) // 2 + m * (k - 1)
            if e >= PS.N:
                break
            num = num + (-1) ** (m - 1) * (A(x, k) - A(x, k - 1)) * qp(e)
    return num / qpoch(q), qpoch(q) / (qpoch(x * q) * qpoch(q / x))


def last_line():
    """1 + q(a1-1) + a2 q^2 + (a3+1) q^3 + q^4 (a4+a2+1) + q^5 (a5+a3+a1+1) against the crank coefficients:
    the coefficient of q^n is placed at x^{9n} (blocks x^{9n}..x^{11n}, n <= 5, do not overlap)."""
    sh = lambda n: PS([0] * (9 * n) + [1])
    return (sum((sh(n) * lam(n) for n in range(6)), PS([0])),
            sum((sh(n) * prod(_m.W[n]) for n in range(6)), PS([0])))


CHECKS = {"p059-%02d" % (n - 12): divides(n) for n in range(13, 27)}
CHECKS.update({
    "p059-17": lambda: lambert(2, 1),
    "p059-17-corr": lambda: lambert(2, 2),
    "p059-17-corr-b": lambda: lambert(F(-1, 3), 2),
    "p059-18": lambda: crank_formula(2),
    "p059-18b": lambda: crank_formula(F(-3, 2)),
    "p059-19": last_line,
    # second reader: sideways scratch 'a_3 + a_2 + a_1 + 1' over 'a_5 - a_4 + a_2' = the two factors of the
    # last bracket of the q^11 line of page 58; checked as a_1 a_2 (a_3+a_2+a_1+1)(a_5-a_4+a_2) = x^11 lambda_11
    "p059-21": lambda: (lam(11), prod([a1, a2, R7, pal(5, {5: 1, 4: -1, 2: 1})])),
})
