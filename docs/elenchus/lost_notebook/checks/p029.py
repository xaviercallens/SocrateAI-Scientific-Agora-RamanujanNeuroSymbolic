"""Exact checks for lost notebook page 29 (image lost_nb_p-065.jpg). See pages/p029.md and ledger/p029.json."""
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
q4, q6, q8, q3 = qp(4), qp(6), qp(8), qp(3)


def G(a=1):    # 1 - a x + a^3 x^5 - a^4 x^8 + ... ; at a = -1: 1 + x - x^5 - x^8 + x^16 + x^21 - ...
    a = F(a)
    return tsum(lambda n: (a ** (3 * n), 3 * n * n + 2 * n), 0, 6) - tsum(lambda n: (a ** (3 * n + 1), 3 * n * n + 4 * n + 1), 0, 6)


def T(a=1):    # 1 - a x + a^2 x^3 - a^3 x^6 + ...
    return tsum(lambda n: ((-F(a)) ** n, n * (n + 1) // 2), 0, 11)


def pent(k):   # k-th generalised pentagonal number 0, 1, 2, 5, 7, 12, 15, ...
    m = (k + 1) // 2
    return m * (3 * m - 1) // 2 if k % 2 else m * (3 * m + 1) // 2


def psi():
    return tsum(lambda n: (1, n * (n + 1) // 2), 0, 11)


def phi(s=1):
    return tsum(lambda n: (s ** n, n * n), -8, 8)


def c01(a):
    a = F(a)
    return S(lambda n: (-a) ** n * qp(n) * qpoch(-a * q, n, q2) / qpoch(-a * q2, n, q2)), T(a)


def c02():
    return (S(lambda n: qp(n) * qpoch(q, n, q2) / qpoch(-q, 2 * n)),
            tsum(lambda k: ((-1) ** (k // 2), pent(k)), 0, 14))


def c03():
    return S(lambda n: qp(n) * qpoch(q, n, q2)), G(-1)


def c04(a):
    a = F(a)
    L = S(lambda n: qp(2 * n) * qpoch(q, n, q2) / (qpoch(-a * q2, n, q2) * qpoch(-q2 / a, n, q2)))
    R = (1 + a) * T(a) - a * qpoch(q, None, q2) / (qpoch(-a * q2, None, q2) * qpoch(-q2 / a, None, q2)) * G(a)
    return L, R


def c05():
    L = S(lambda n: qp(2 * n) * qpoch(-q, n, q2) / qpoch(-q4, n, q4))
    return L, T() + q * psi() * G(-1).subs_pow(4) / qpoch(q8, None, q8)


def c06():
    L = S(lambda n: qp(n * n) * qpoch(-q, n, q2) / qpoch(-q4, n, q4))
    R = F(1, 2) * S(lambda n: (-1) ** n * qp(n * n) * qpoch(q, n, q2) / qpoch(-q2, n, q2) ** 2) + F(1, 2) * phi() * phi() / psi()
    return L, R


def c07():
    L = S(lambda n: qp(2 * n) * qpoch(q, 2 * n) / qpoch(q6, n, q6))
    R = F(3, 2) * tsum(lambda k: ((-1) ** k, 3 * pent(k)), 0, 10) - F(1, 2) * qpoch(q) / qpoch(q6, None, q6) * G(-1)
    return L, R


def c08():
    L = S(lambda n: (-1) ** n * qp(n * n) * qpoch(q, 2 * n) / qpoch(q6, n, q6))
    R = F(3, 4) * S(lambda n: qp(3 * n * n) / qpoch(-q3, n, q3) ** 2) + F(1, 4) * phi(-1) * phi(-1) / qpoch(q3, None, q3)
    return L, R


def c09():
    L = S(lambda n: qp(2 * n) * qpoch(q, n, q2) * qpoch(-q2, n, q2) / qpoch(-q6, n, q6))
    E = qpoch(q, None, q2) * qpoch(-q2, None, q2) / qpoch(-q6, None, q6)
    R = F(3, 2) * tsum(lambda k: ((-1) ** (k // 2), 3 * pent(k)), 0, 10) - T() + F(1, 2) * E * G(1)
    return L, R


CHECKS = {"p029-01": lambda: c01(2), "p029-01b": lambda: c01(F(-1, 3)), "p029-02": c02, "p029-03": c03,
          "p029-04": lambda: c04(2), "p029-04b": lambda: c04(F(-1, 3)), "p029-05": c05, "p029-06": c06,
          "p029-07": c07, "p029-08": c08, "p029-09": c09}
