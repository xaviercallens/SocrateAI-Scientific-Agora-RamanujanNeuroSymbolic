"""Exact checks for lost notebook page 26 (image lost_nb_p-062.jpg). See pages/p026.md and ledger/p026.json."""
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


def theta(a, s=1):   # sum_{n in Z} (s a)^n q^{n^2}   (x^{1/4} -> q)
    return tsum(lambda n: ((s * a) ** n, n * n), -8, 8)


def c01(a):
    a = F(a)
    P1 = S(lambda n: a ** n * qp(n * n) / qpoch(q4, n, q4))
    P2 = S(lambda n: a ** (-2 * n) * qp(4 * n * n) / qpoch(q4, n, q4))
    P3 = S(lambda n: a ** n * qp((n + 1) ** 2) / qpoch(q4, n, q4))
    P4 = S(lambda n: a ** (-2 * n - 1) * qp(4 * n * (n + 1)) / qpoch(q4, n, q4))
    return P1 * P2 + P3 * P4, theta(a) / qpoch(q4, None, q4)


def c03():
    return (qpoch(q, None, q2) * S(lambda n: qp(2 * n * n + n) / qpoch(q2, n, q2)),
            S(lambda n: (-1) ** n * qp(n * (n + 1) // 2) / qpoch(q2, n, q2)))


def c04():
    return (qpoch(q, None, q2) * S(lambda n: qp(2 * n * n - n) / qpoch(q2, n, q2)),
            S(lambda n: (-1) ** n * qp(n * (n + 3) // 2) / qpoch(q2, n, q2)))


def rrcf(m):   # 1/(1+ q^m/(1+ q^{2m}/(1+ ...
    t = PS([1])
    for k in range(PS.N // m + 2, 0, -1):
        t = 1 + qp(k * m) / t
    return 1 / t


def c06():
    v = q * rrcf(4) * rrcf(1)
    phi = tsum(lambda n: (1, n * n), -8, 8)
    return (1 - v) / (1 + v), phi.subs_pow(5) / phi


def c07(a):
    a = F(a)
    Pm = S(lambda n: (-a) ** n * qp(n * n) / qpoch(q4, n, q4))
    Pp = S(lambda n: a ** n * qp(n * n) / qpoch(q4, n, q4))
    R = 2 * S(lambda n: a ** (-2 * n - 1) * qp((2 * n + 1) ** 2) / qpoch(q4, n, q4)) * qpoch(q4, None, q4)
    return theta(a) * Pm - theta(a, -1) * Pp, R


def c10(a, b, c):
    a, b, c = F(a), F(b), F(c)
    M = 11                       # c_n is needed only while n(n+1)/2 < 60
    A = [a ** i * qp(i * (i - 1) // 2) / qpoch(q, i) for i in range(M)]
    Bq = [b ** i / qpoch(q, i) for i in range(M)]
    Cq = [c ** i / qpoch(q, i) for i in range(M)]
    L = PS([0])
    for n in range(M):
        cn = PS([0])
        for i in range(n + 1):
            for j in range(n + 1 - i):
                cn = cn + A[i] * Bq[j] * Cq[n - i - j]
        L = L + cn * qp(n * (n + 1) // 2)
    R = qpoch(-c * q) * S(lambda n: qp(n * (n + 1) // 2) * pr(n, lambda k: b + a * qp(k)) / (qpoch(q, n) * qpoch(-c * q, n)))
    return L, R


def c11(a, b):
    a, b = F(a), F(b)
    num = lambda n: pr(n, lambda k: b + a * qp(k + 1))
    L = S(lambda n: qp(n * (n + 1) // 2) * num(n) / (qpoch(q, n) * qpoch(a * q2, n, q2)))
    R = qpoch(-b * q) / qpoch(a * q) * S(lambda n: (-1) ** n * a ** n * qp(5 * n * n + n) * qpoch(a * q, n, q2) / qpoch(q2, n, q2)
                                         * num(2 * n) / qpoch(-b * q, 2 * n) * (1 - a * qp(4 * n + 1)))
    return L, R


def c12(a, b):
    a, b = F(a), F(b)
    num = lambda n: pr(n, lambda k: b - a * a * qp(2 * k + 2))
    L = S(lambda n: (-1) ** n * qp(n * (n + 1)) * num(n) / (qpoch(q2, n, q2) * qpoch(-a * q, 2 * n)))
    R = qpoch(b * q2, None, q2) / qpoch(a * a * q2, None, q2) * S(
        lambda n: a ** n * qp((5 * n * n + n) // 2) * qpoch(a * q, n) / qpoch(q, n) * num(n) / qpoch(b * q2, n, q2) * (1 - a * a * qp(4 * n + 2)))
    return L, R


CHECKS = {
    "p026-01": lambda: c01(2), "p026-01b": lambda: c01(F(-1, 3)),
    "p026-03": c03, "p026-04": c04, "p026-06": c06,
    "p026-07": lambda: c07(2), "p026-07b": lambda: c07(F(-1, 3)),
    "p026-10": lambda: c10(2, 3, 5), "p026-10b": lambda: c10(F(1, 2), -3, F(2, 3)),
    "p026-11": lambda: c11(2, 3), "p026-11b": lambda: c11(F(1, 2), -3),
    "p026-12": lambda: c12(2, 3), "p026-12b": lambda: c12(F(1, 2), -3),
}
