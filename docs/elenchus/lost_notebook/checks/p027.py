"""Exact checks for lost notebook page 27 (image lost_nb_p-063.jpg). See pages/p027.md and ledger/p027.json."""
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
ZERO, ONE = PS([0]), PS([1])


# arithmetic in Q(w)[[q]], w^2 + w + 1 = 0; an element is a pair (A, B) meaning A + w B
def omul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0] - u[1] * v[1])


def oinv(u):
    d = 1 / (u[0] * u[0] - u[0] * u[1] + u[1] * u[1])
    return ((u[0] - u[1]) * d, (0 - u[1]) * d)


def wcf(c):
    """1/(1- w/(a_1 - w^2/(1- w/(a_2 - w^2/(1- ...))))) with a_n = c(n) q^{-n}, as a pair (A, B).
    Level n contributes a factor q^n, so 61 levels are exact mod q^60."""
    t = (ONE, ZERO)
    for n in range(61, 0, -1):
        m = omul((-qp(n), -qp(n)), oinv(t))              # w^2 q^n / t
        inner = (c(n) - m[0], ZERO - m[1])               # c_n - w^2 q^n / t
        m = omul((ZERO, qp(n)), oinv(inner))             # w q^n / inner
        t = (ONE - m[0], ZERO - m[1])
    return oinv(t)


def gcf(c):
    """1/(1 + a_1 - 1/(1 + a_2 - 1/(1 + a_3 - ...))) with a_n = c(n) q^{-n}."""
    r = PS([0])
    for n in range(61, 0, -1):
        r = qp(n) / (qp(n) + c(n) - qp(n) * r)
    return r


def P3():   # (q;q^3)_inf / (q^2;q^3)_inf
    return qpoch(q, None, qp(3)) / qpoch(q2, None, qp(3))


def c02(a):
    a = F(a)
    L = qpoch(a * q) * S(lambda n: a ** n * qp(n * n) / (qpoch(q, n) * qpoch(a * q2, n, q2)))
    R = S(lambda n: (-1) ** n * a ** (3 * n) * qp(7 * n * n) * qpoch(a * q, n, q2) / qpoch(q2, n, q2) * (1 - a * a * qp(8 * n + 2)))
    return L, R


def c06(c):
    t = PS([1])
    for n in range(61, 0, -1):
        t = 1 - qp(n) / (c(n) + qp(n) / t)       # 1 - 1/(a_n + 1/t)
    r = PS([0])
    for n in range(61, 0, -1):
        r = qp(n) / (c(n) + qp(n) * r)           # 1/(a_n + r)
    return 1 / t, 1 + r


def c08(a, b):
    a, b = F(a), F(b)
    L = S(lambda n: (a * b) ** n * qp(n * n) / (qpoch(-a * q, n) * qpoch(-b * q, n)))
    R = (S(lambda n: (-1) ** n * a ** (2 * n) * b ** n * qp(2 * n * n) / (qpoch(-a * q, n) * qpoch(-b * q, 2 * n)))
         + S(lambda n: (-1) ** n * a ** (2 * n + 1) * b ** (n + 1) * qp((n + 1) * (2 * n + 1)) / (qpoch(-a * q, n) * qpoch(-b * q, 2 * n + 1))))
    return L, R


def theta(a):
    return tsum(lambda n: (a ** n, n * n), -8, 8)


def c09(a, b):
    a, b = F(a), F(b)
    P1 = S(lambda n: (a * b) ** n * qp(n * n) / qpoch(q4, n, q4))
    P2 = S(lambda n: a ** (-2 * n) * qp(4 * n * n) / qpoch(b * q4, n, q4))
    P3_ = S(lambda n: (a * b) ** n * qp((n + 1) ** 2) / qpoch(q4, n, q4))
    P4 = S(lambda n: a ** (-2 * n - 1) * qp(4 * n * (n + 1)) / qpoch(b * q4, n, q4))
    cb, inner = PS([0]), PS([0])
    for n in range(1, 8):                        # a^n x^{n^2/4} {1 + b/(1-x) + ... + b^{n-1}/(x;x)_{n-1}}, n^2 < 60
        inner = inner + b ** (n - 1) / qpoch(q4, n - 1, q4)
        cb = cb + a ** n * qp(n * n) * inner
    return P1 * P2 + P3_ * P4, theta(a) / qpoch(b * q4, None, q4) - (1 - b) * cb


def c10(a, b):
    a, b = F(a), F(b)
    Pm = S(lambda n: (-a * b) ** n * qp(n * n) / qpoch(q4, n, q4))
    odd = qpoch(b * q4, None, q4) * (
        S(lambda n: a ** (-2 * n - 1) * qp((2 * n + 1) ** 2) / qpoch(b * q4, n, q4))
        + a * (1 - b) * q * S(lambda n: (-1) ** n * a ** (2 * n) * qp(2 * n * (n + 1)) * pr(n, lambda k: b - qp(4 * k + 4))))
    even = qpoch(b * q2, None, q4) * (
        S(lambda n: a ** (-2 * n) * qp(4 * n * n) / qpoch(b * q2, n, q4), 1)
        + S(lambda n: (-1) ** n * a ** (2 * n) * qp(2 * n * n) * pr(n, lambda k: b - qp(4 * k + 2))))
    return theta(a) * Pm, odd + even


CHECKS = {
    "p027-02": lambda: c02(2), "p027-02b": lambda: c02(F(-1, 3)),
    "p027-03": lambda: (wcf(lambda n: 1)[1], 1 - P3()),
    "p027-03b": lambda: (wcf(lambda n: 1)[0] * P3(), P3()),
    "p027-04": lambda: (gcf(lambda n: 1), 1 - P3()),
    "p027-06": lambda: c06(lambda n: 1), "p027-06b": lambda: c06(lambda n: n + 1),
    "p027-07": lambda: (wcf(lambda n: n + 1)[1], gcf(lambda n: n + 1)),
    "p027-07b": lambda: (wcf(lambda n: n + 1)[0] * P3(), P3()),
    "p027-08": lambda: c08(2, 3), "p027-08b": lambda: c08(F(1, 2), -3),
    "p027-09": lambda: c09(2, 3), "p027-09b": lambda: c09(F(1, 2), -3),
    "p027-10": lambda: c10(2, 3), "p027-10b": lambda: c10(F(1, 2), -3),
}
