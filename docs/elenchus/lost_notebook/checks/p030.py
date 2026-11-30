"""Exact checks for lost notebook page 30 (image lost_nb_p-066.jpg). See pages/p030.md and ledger/p030.json."""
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
def c01(a, b, c):
    a, b, c = F(a), F(b), F(c)
    D = lambda n: pr(n + 1, lambda k: a + c * qp(k + 1))
    L = (1 + a) * S(lambda n: (-b) ** n * qp(n * (n + 1) // 2) * qpoch(c * q, n) / (D(n) * qpoch(-b * q, n)))
    R = (S(lambda n: qp(n) * qpoch(c * q, n) / (qpoch(-a * q, n) * qpoch(-b * q, n)))
         + qpoch(c * q) / (qpoch(-a * q) * qpoch(-b * q)) * S(lambda n: (-b) ** n * qp(n * (n + 1) // 2) / D(n)))
    return L, R


def c02(a, b):
    a, b = F(a), F(b)
    L = (1 + 1 / a) * S(lambda n: (-b / a) ** n * qp(n * (n + 1) // 2) / qpoch(-b * q, n))
    R1 = (1 / a) * S(lambda n: (-b / a) ** n * qp(n * (n + 1) // 2) / (qpoch(-a * q, n) * qpoch(-b * q, 2 * n + 1)))
    R = R1 + S(lambda n: (-b / a) ** n * qp(n * (n + 3) // 2) / (qpoch(-a * q, n) * qpoch(-b * q, 2 * n)))
    return L, R


def Fs(a, b, m):
    a, b = F(a), F(b)
    return qpoch(-a * q) * S(lambda n: b ** n * qp(n * (n + 1) // 2) / (qpoch(q, n) * qpoch(-a * q, m * n)))


def c04(a, c):
    a, c = F(a), F(c)
    L = S(lambda n: qp(n * (n + 1) // 2) * pr(n, lambda k: a - c * qp(k)) / (qpoch(q, n) * qpoch(a * q, n)))
    R = qpoch(c * q, None, q2) / qpoch(a * q) * S(
        lambda n: (-1) ** n * qp(n * (n + 1)) * pr(n, lambda k: c - a * a * qp(2 * k + 1)) / (qpoch(q2, n, q2) * qpoch(c * q, n, q2)))
    return L, R


def c05(a):
    a = F(a)
    L = a * q / (1 + a) * S(lambda n: (-a) ** n * qp(n * (n + 1) // 2) / qpoch(-a * q, n)) * qpoch(-a * q, None, q2)
    R = S(lambda n: a ** (n + 1) * qp((n + 1) ** 2) / (qpoch(q2, n, q2) * (1 + a * qp(2 * n))))
    return L, R


CHECKS = {
    "p030-05": lambda: c05(2), "p030-05b": lambda: c05(F(-1, 3)),
    "p030-01": lambda: c01(2, 3, 5), "p030-01b": lambda: c01(F(1, 2), -3, F(2, 3)),
    "p030-02": lambda: c02(2, 3), "p030-02b": lambda: c02(F(1, 2), -3),
    "p030-03": lambda: (Fs(2, 3, 1), Fs(3, 2, 1)), "p030-03b": lambda: (Fs(2, 3, 2), Fs(3, 2, 2)),
    "p030-04": lambda: c04(2, 5), "p030-04b": lambda: c04(F(1, 2), -3),
}
