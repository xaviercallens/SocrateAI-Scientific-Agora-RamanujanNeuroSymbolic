"""Exact checks for lost notebook page 31 (image lost_nb_p-067.jpg). See pages/p031.md and ledger/p031.json."""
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
q4 = qp(4)


def c01(al, be, r, s):   # x = q^r, y = q^s; al, be series of positive order
    f = lambda u, v: S(lambda n: v ** n / pr(n + 1, lambda k: 1 - u * qp(r * (n - k) + s * k)))
    return f(al, be), f(be, al)


def A():      # 1 - q/(1+q^2) + q^4/((1+q^2)(1+q^4)) - ...
    return S(lambda n: (-1) ** n * qp(n * n) / qpoch(-q2, n, q2))


def Pr():     # {(1-q)(1-q^3)...}^3 (1-q^2)(1-q^4)...
    return qpoch(q, None, q2) ** 3 * qpoch(q2, None, q2)


def c02():
    return A(), F(1, 2) * S(lambda n: qp(n * n) / qpoch(-q, n) ** 2) + F(1, 2) * Pr()


def c03():
    return A() - 2 * S(lambda n: (-1) ** (n - 1) * qp(n * n) / qpoch(-q, n, q2), 1), Pr()


def ft(s, a, b, c):   # sum_{n>=0} x^{12n^2+an} + s sum_{n>=0} x^{12n^2+bn+c}
    return tsum(lambda n: (1, 12 * n * n + a * n), 0, 3) + s * tsum(lambda n: (1, 12 * n * n + b * n + c), 0, 3)


def phim():
    return tsum(lambda n: ((-1) ** n, n * n), -8, 8)


def c04():
    return ft(-1, 1, 23, 11) + q * ft(-1, 7, 17, 5), S(lambda n: qp(n) / qpoch(-q, 2 * n))


def c05():
    return ft(-1, 5, 19, 7) + q2 * ft(-1, 11, 13, 1), S(lambda n: qp(n) / qpoch(-q, 2 * n + 1))


def c06():
    return (ft(1, 1, 23, 11) - q * ft(1, 7, 17, 5)) / phim(), S(lambda n: qp(n) / qpoch(q, 2 * n))


def c07():
    return (ft(1, 5, 19, 7) - q2 * ft(1, 11, 13, 1)) / phim(), S(lambda n: qp(n) / qpoch(q, 2 * n + 1))


def c08():
    return S(lambda n: qp(n) / qpoch(q, 2 * n)), tsum(lambda n: (1, 4 * n * n - n), -4, 4) / qpoch(q)


def c09():
    return S(lambda n: qp(n) / qpoch(q, 2 * n + 1)), tsum(lambda n: (1, 4 * n * n - 3 * n), -4, 4) / qpoch(q)


def c10():
    L = S(lambda n: qp(n * (n + 1)) / qpoch(q, n + 1, q2))
    R = S(lambda n: qp((2 * n + 1) ** 2) / qpoch(q2, n + 1, q4) ** 2) + tsum(lambda n: (1, n * (n + 1)), 0, 8) / qpoch(q2, None, q4)
    return L, R


CHECKS = {"p031-01": lambda: c01(2 * q, 3 * q2, 1, 2), "p031-01b": lambda: c01(F(-1, 2) * q2, 3 * q, 2, 1),
          "p031-02": c02, "p031-03": c03, "p031-04": c04, "p031-05": c05, "p031-06": c06, "p031-07": c07,
          "p031-08": c08, "p031-09": c09, "p031-10": c10}
