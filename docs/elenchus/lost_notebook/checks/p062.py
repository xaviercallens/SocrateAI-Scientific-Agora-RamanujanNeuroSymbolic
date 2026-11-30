"""Exact checks for lost notebook page 62 (image lost_nb_p-098.jpg). See pages/p062.md and ledger/p062.json.

The page gives only the first coefficients of each expansion: both sides are cut at the last written power.
"""
from qcheck import PS, q, qpoch, agree  # noqa: F401


def qp(e):
    return PS([0] * e + [1]) if 0 <= e < PS.N else PS([0])


def S(f, lo=0):
    s, k = PS([0]), lo
    while True:
        t = PS._lift(f(k))
        if t.order() >= PS.N and k > lo:
            return s
        s, k = s + t, k + 1


def trunc(s, d):
    return PS(PS._lift(s).c[: d + 1])


def X1():
    """q/(1-q) + q^3/((1-q^2)(1-q^3)) + q^5/((1-q^3)(1-q^4)(1-q^5)) + ..."""
    return S(lambda n: qp(2 * n + 1) / qpoch(qp(n + 1), n + 1))


def f0():
    """1 + q/(1+q) + q^4/((1+q)(1+q^2)) + ..."""
    return S(lambda n: qp(n * n) / qpoch(-q, n))


CHECKS = {
    "p062-01": lambda: (trunc(2 * (-1 + X1()) + 3 * f0(), 5), PS([1, 5, -1, 7, 2, 6])),
    "p062-03": lambda: (trunc(1 - X1() + 3 * f0(), 3), PS([4, 2, -4, -5])),
    "p062-03-corr": lambda: (trunc(1 - X1() + 3 * f0(), 3), PS([4, 2, -4, 1])),
}
