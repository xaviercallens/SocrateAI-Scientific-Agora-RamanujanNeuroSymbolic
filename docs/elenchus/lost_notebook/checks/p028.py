"""Exact checks for lost notebook page 28 (image lost_nb_p-064.jpg). See pages/p028.md and ledger/p028.json."""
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
def c02(n, a, b):
    """Homogeneous component of total degree n in (a, b) of phi(a,x) phi(b,1/x) = sum ..., both sides
    multiplied by x^{n(3n-1)/2} to clear the negative powers of x (the identity is a Laurent identity)."""
    a, b = F(a), F(b)
    sh = n * (3 * n - 1) // 2
    L = PS([0])
    for j in range(n + 1):
        i = n - j
        L = L + a ** i * b ** j * (-1) ** j * qp(i * i - j * (j - 1) // 2 + sh) / (qpoch(q, i) * qpoch(q, j))
    R = qp(n * n) / qpoch(q, n) * pr(n, lambda k: a * qp(n + k) - b)
    return L, R


def c03(r, s, a, b):   # x = q^r, y = q^s
    a, b = F(a), F(b)
    xy = qp(r + s)
    f1 = S(lambda n: a ** n * qp(r * n * (n + 1) // 2) / qpoch(xy, n, xy))
    f2 = S(lambda n: b ** n * qp(s * n * (n + 1) // 2) / qpoch(xy, n, xy))
    R = S(lambda n: pr(n, lambda k: a * qp(r * (k + 1)) + b * qp(s * (n - k))) / qpoch(xy, n, xy))
    return f1 * f2, R


def c04(a):
    a = F(a)
    return (S(lambda n: (-1) ** n * a ** (2 * n) * qp(n * (n + 1)) / qpoch(-a * q, 2 * n + 1)),
            S(lambda n: a ** (3 * n) * qp((5 * n * n + 3 * n) // 2) * qpoch(-q, n) / qpoch(-a * q, n) * (1 - a * qp(2 * n + 1))))


def c05(a):
    a = F(a)
    return (S(lambda n: (-1) ** n * a ** (2 * n) * qp(n * (n + 1)) / qpoch(-a * q, 2 * n)),
            S(lambda n: a ** (3 * n) * qp((5 * n * n + n) // 2) * qpoch(-q, n) / qpoch(-a * q, n) * (1 - a * a * qp(4 * n + 2))))


def c07(a):
    a = F(a)
    return (tsum(lambda n: (a ** n, n * n), 0, 8),
            1 + S(lambda n: a ** n * qp(n * (n + 1) // 2) * qpoch(-q, n - 1) / qpoch(-a * q2, n, q2), 1))


def c08(a, b):
    a, b = F(a), F(b)
    L = S(lambda n: a ** n * qp(n * (n + 1) // 2) / qpoch(-a * q2, n, q2) * qpoch(-b * q, n, q2) / qpoch(-b * q, n))
    R = S(lambda n: (-1) ** n * a ** (2 * n) * qp(4 * n * n + n) * pr(n, lambda k: b - a * qp(2 * k + 1)) * qpoch(q, n, q2)
          / (qpoch(-a * q2, n, q2) * qpoch(-b * q2, n, q2)) * (1 + a * qp(4 * n + 1)))
    return L, R


def c09(a, b):
    a, b = F(a), F(b)
    num = lambda n: pr(n, lambda k: b - a * qp(k + 1))
    L = qpoch(-a * q) / qpoch(-b * q) * S(lambda n: qp(n * (n + 1) // 2) * num(n) / qpoch(q, n))
    R = S(lambda n: a ** n * qp(2 * n * n + n) * num(n) / qpoch(q, n) * qpoch(-a * q, n) / qpoch(-b * q, n) * (1 + a * qp(2 * n + 1)))
    return L, R


def c10(l, a):
    l, a = F(l), F(a)
    L = qpoch(l * q) * S(lambda n: l ** n * qp(n * n) / (qpoch(q, n) * qpoch(a * q, n)))
    R = 1 + S(lambda n: l ** n * qp(2 * n * n) * pr(n, lambda k: a - l * qp(k)) / qpoch(q, n)
              * qpoch(l * q, n - 1) * (1 - l * qp(2 * n)) / qpoch(a * q, n), 1)
    return L, R


def c11(a):
    a = F(a)
    return (tsum(lambda n: ((-a) ** n, n * (n + 1) // 2), 0, 11),
            S(lambda n: (-1) ** n * a ** (2 * n) * qp(n * (n + 1)) * qpoch(q, n, q2) / qpoch(-a * q, 2 * n + 1)))


def c12(a, b):
    a, b = F(a), F(b)
    num = lambda n: pr(n, lambda k: b - a * a * qp(2 * k + 2))
    L = S(lambda n: (-1) ** n * qp(n * (n + 1)) * num(n) / (qpoch(q2, n, q2) * qpoch(-a * q, 2 * n + 1)))
    R = qpoch(b * q2, None, q2) / qpoch(a * a * q2, None, q2) * S(
        lambda n: a ** n * qp((5 * n * n + 3 * n) // 2) * qpoch(a * q, n) / qpoch(q, n) * num(n) / qpoch(b * q2, n, q2) * (1 - a * qp(2 * n + 1)))
    return L, R


CHECKS = {
    "p028-02": lambda: c02(2, 2, 3), "p028-02b": lambda: c02(3, 2, 3), "p028-02c": lambda: c02(4, F(1, 2), -3),
    "p028-03": lambda: c03(1, 2, 2, 3), "p028-03b": lambda: c03(2, 1, 2, F(-1, 2)),
    "p028-04": lambda: c04(2), "p028-04b": lambda: c04(F(-1, 3)),
    "p028-05": lambda: c05(2), "p028-05b": lambda: c05(F(-1, 3)),
    "p028-07": lambda: c07(2), "p028-07b": lambda: c07(F(-1, 3)),
    "p028-08": lambda: c08(2, 3), "p028-08b": lambda: c08(F(1, 2), -3),
    "p028-09": lambda: c09(2, 3), "p028-09b": lambda: c09(F(1, 2), -3),
    "p028-10": lambda: c10(2, 3), "p028-10b": lambda: c10(F(1, 2), -3),
    "p028-11": lambda: c11(2), "p028-11b": lambda: c11(F(-1, 3)),
    "p028-12": lambda: c12(2, 3), "p028-12b": lambda: c12(F(1, 2), -3),
}
