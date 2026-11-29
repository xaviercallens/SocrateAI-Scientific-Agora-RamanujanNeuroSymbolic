"""Exact checks for lost notebook page 32 (image lost_nb_p-068.jpg). See pages/p032.md and ledger/p032.json."""
from fractions import Fraction as F

from qcheck import PS, q, qpoch, agree  # noqa: F401


# ---- helpers (exact; every series is truncated at q^(PS.N-1)) ----
def qp(e):
    """q^e (zero series if e >= PS.N)."""
    return PS([0] * e + [1]) if 0 <= e < PS.N else PS([0])


def S(f, lo=0):
    """sum_{n>=lo} f(n). The orders of the terms increase with n, so the loop stops
    exactly at the first term (after the first) of order >= PS.N (it contributes nothing)."""
    s, n = PS([0]), lo
    while True:
        t = PS._lift(f(n))
        if t.order() >= PS.N and n > lo:
            return s
        s, n = s + t, n + 1


def tsum(f, lo, hi):
    """sum_{n=lo..hi} c*q^e with (c, e) = f(n); terms with e outside [0, PS.N) are dropped."""
    c = [F(0)] * PS.N
    for n in range(lo, hi + 1):
        co, e = f(n)
        if 0 <= e < PS.N:
            c[e] += F(co)
    return PS(c)


def pr(n, f):
    """prod_{k=0..n-1} f(k)."""
    r = PS([1])
    for k in range(n):
        r = r * f(k)
    return r


q2 = q * q
q4, q8 = qp(4), qp(8)


def phim():
    return tsum(lambda n: ((-1) ** n, n * n), -8, 8)


def c01(a):
    a = F(a)
    L = 1 / (a + 1 / a) * S(lambda n: qp(8 * n * n) / (qpoch(-a * a * q8, n, q8) * qpoch(-q8 / (a * a), n, q8)))
    R1 = S(lambda n: qp(2 * n * n + 2 * n + 1) / (qpoch(-a * q, n + 1, q2) * qpoch(-q / a, n + 1, q2)))
    R2 = q * S(lambda n: qp(2 * (2 * n + 1) ** 2) / (qpoch(-a * a * q4, n + 1, q8) * qpoch(-q4 / (a * a), n + 1, q8)))
    th = tsum(lambda n: (a ** n, n * n), -8, 8)
    od = tsum(lambda n: (a ** (2 * n + 1) + a ** (-2 * n - 1), 2 * n * (n + 1)), 0, 6)
    R3 = phim().subs_pow(4) ** 2 / th * qpoch(q4, None, q4) / od
    return L, R1 + R2 + R3


def A(a):
    return S(lambda n: (-1) ** n * qp(n * n) / qpoch(-a * q2, n, q2))


def c02(a):
    a = F(a)
    return A(a), F(1, 2) * S(lambda n: a ** n * qp(n * n) / (qpoch(-q, n) * qpoch(-a * q, n))) + F(1, 2) * phim() / qpoch(-a * q)


def c03(a):
    a = F(a)
    return A(a), (1 + a) * S(lambda n: (-1) ** (n - 1) * qp(n * n) / qpoch(-a * q, n, q2), 1) + phim() / qpoch(-a * q)


def c04(a):
    a = F(a)
    return (S(lambda n: (-a) ** n * qp(n) / qpoch(a * q, n + 1, q2)),
            S(lambda n: (-1) ** n * a ** (2 * n) * qp(2 * n * (n + 1)) / qpoch(a * a * q2, n + 1, q4)))


def c05(a):
    a = F(a)
    L = S(lambda n: qp(n * (n + 1)) / qpoch(a * q, n + 1, q2))
    R = (S(lambda n: a ** (2 * n + 1) * qp((2 * n + 1) ** 2) / (qpoch(q2, n + 1, q4) * qpoch(a * a * q2, n + 1, q4)))
         + tsum(lambda n: (1, n * (n + 1)), 0, 8) / qpoch(a * a * q2, None, q4))
    return L, R


CHECKS = {"p032-01": lambda: c01(2), "p032-01b": lambda: c01(F(-1, 3)),
          "p032-02": lambda: c02(2), "p032-02b": lambda: c02(F(-1, 3)),
          "p032-03": lambda: c03(2), "p032-03b": lambda: c03(F(-1, 3)),
          "p032-04": lambda: c04(2), "p032-04b": lambda: c04(F(-1, 3)),
          "p032-05": lambda: c05(2), "p032-05b": lambda: c05(F(-1, 3))}
