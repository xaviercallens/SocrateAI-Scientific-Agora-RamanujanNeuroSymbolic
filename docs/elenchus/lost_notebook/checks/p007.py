"""Exact checks for lost notebook page 7 (image lost_nb_p-043.jpg). See pages/p007.md and ledger/p007.json."""
from fractions import Fraction as F

from qcheck import PS, q, qpoch, agree  # noqa: F401


# ---- helpers (exact; every series is truncated at q^(PS.N-1)) ----
def qp(e):
    """q^e (zero series if e >= PS.N)."""
    return PS([0] * e + [1]) if e < PS.N else PS([0])


def ssum(t0, num, den):
    """sum_{n>=0} t_n with t_{n+1} = t_n * num(n) / den(n).
    num(n) always has positive order, so the orders of the terms increase and the
    loop stops exactly when a term has order >= PS.N (it contributes nothing)."""
    s, t, n = PS([0]), PS._lift(t0), 0
    while t.order() < PS.N:
        s = s + t
        t = t * PS._lift(num(n)) / PS._lift(den(n))
        n += 1
    return s


def tsum(f, lo, hi):
    """sum_{n=lo..hi} c*q^e with (c, e) = f(n); terms with e outside [0, PS.N) are dropped."""
    c = [F(0)] * PS.N
    for n in range(lo, hi + 1):
        co, e = f(n)
        if 0 <= e < PS.N:
            c[e] += F(co)
    return PS(c)


def avg(t0, num, den, M=66):
    """Value of the alternating series sum (-1)^n t_n whose terms t_n tend q-adically to a
    non-zero limit: mean of two consecutive partial sums (Ramanujan's 'summable' sense).
    Here t_n - t_{n+1} = O(q^(n+1)), so the mean is exact mod q^PS.N once M > PS.N."""
    t, s, ps = PS._lift(t0), PS([0]), []
    for n in range(M):
        s = s + (-1) ** n * t
        ps.append(s)
        t = t * PS._lift(num(n)) / PS._lift(den(n))
    return (ps[-1] + ps[-2]) * F(1, 2)


def psi():   # 1 + q + q^3 + q^6 + ...
    return tsum(lambda n: (1, n * (n + 1) // 2), 0, 12)


def phi():   # 1 + 2q + 2q^4 + ...
    return tsum(lambda n: (1, n * n), -8, 8)


def phim():  # 1 - 2q + 2q^4 - ...
    return tsum(lambda n: ((-1) ** n, n * n), -8, 8)


# ---- page 7 ----
def c01():
    q2 = q * q
    lhs = ssum(q / (1 - q) ** 2, lambda n: q2 * (1 + qp(2 * n + 1)) * (1 + qp(2 * n + 2)), lambda n: (1 - qp(2 * n + 3)) ** 2)
    rhs = F(1, 2) * tsum(lambda n: ((-1) ** n, n * (n + 1) // 2), 0, 12) / qpoch(q, None, q2) ** 3 \
        - F(1, 2) * tsum(lambda n: ((-1) ** n, n * (n + 1)), 0, 9)
    return lhs, rhs


def c02(a, b, c):
    q2 = q * q
    s1 = ssum(1 / (1 - a * q), lambda n: q * (b - c * qp(2 * n + 1)), lambda n: 1 - a * qp(2 * n + 3))
    s2 = ssum(1 / (c - b * q), lambda n: q * (a - qp(2 * n + 1)), lambda n: c - b * qp(2 * n + 3))
    rhs = (1 - 1 / c) * qpoch(q2 / c, None, q2) * qpoch(a * b / c * q2, None, q2) \
        / (qpoch(a / c * q, None, q2) * qpoch(b / c * q, None, q2)) \
        * qpoch(q2, None, q2) * qpoch(c * q2, None, q2) / (qpoch(a * q, None, q2) * qpoch(b * q, None, q2))
    return s1 - s2, rhs


CHECKS = {
    "p007-01": c01,
    "p007-02": lambda: c02(F(2), F(3), F(5)), "p007-02b": lambda: c02(F(-3), F(1, 2), F(7)),
}
