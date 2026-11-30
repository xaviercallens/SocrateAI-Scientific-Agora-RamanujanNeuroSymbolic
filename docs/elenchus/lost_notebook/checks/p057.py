"""Exact checks for lost notebook page 57 (image lost_nb_p-093.jpg). See pages/p057.md and ledger/p057.json.

The page writes x for the series variable; here x is the qcheck variable q.
"""
from fractions import Fraction as F

from qcheck import PS, q, qpoch, agree  # noqa: F401


def qp(e):
    """q^e (zero series if e >= PS.N)."""
    return PS([0] * e + [1]) if 0 <= e < PS.N else PS([0])


def S(f, lo=0):
    """sum_{k>=lo} f(k); stops at the first term (after the first) of order >= PS.N."""
    s, k = PS([0]), lo
    while True:
        t = PS._lift(f(k))
        if t.order() >= PS.N and k > lo:
            return s
        s, k = s + t, k + 1


def trunc(s, d):
    """Keep the coefficients of q^0..q^d."""
    return PS(PS._lift(s).c[: d + 1])


# ---- phi(a) = sum_k a^k x^{m k^2 + n k}/(x;x)_k ; the argument a x^j is passed as (a, j) ----
def phi(a, j, m, n):
    a = F(a)
    return S(lambda k: a ** k * qp(int(m * k * k + n * k) + j * k) / qpoch(q, k))


def c02(m, n, a):
    two_m = int(2 * m)
    return phi(a, 0, m, n), phi(a, 1, m, n) + F(a) * qp(int(m + n)) * phi(a, two_m, m, n)


def c03(m, n, a):
    two_m = int(2 * m)
    psi = lambda j: phi(a, j + 1, m, n) / phi(a, j, m, n)
    prod = PS([1])
    for j in range(two_m):
        prod = prod * psi(j)
    # written as 1 = psi(a) + a x^{m+n} prod; returned as psi(a) = 1 - a x^{m+n} prod (lhs must not be a constant)
    return psi(0), 1 - F(a) * qp(int(m + n)) * prod


# ---- phi(a) phi(b) with phi(a) = sum a^n x^{n(n+1)/2}/(x^2;x^2)_n ----
def c11(a, b):
    a, b = F(a), F(b)
    q2 = q * q
    ph = lambda t: S(lambda n: t ** n * qp(n * (n + 1) // 2) / qpoch(q2, n, q2))

    def term(n):
        # x^{n(n+1)/2} prod_{k=0}^{n-1} (a + b x^{n-1-2k}); negative powers are absorbed in the prefactor
        neg = sum(-(n - 1 - 2 * k) for k in range(n) if n - 1 - 2 * k < 0)
        r = qp(n * (n + 1) // 2 - neg)
        for k in range(n):
            e = n - 1 - 2 * k
            r = r * ((a + b * qp(e)) if e >= 0 else (a * qp(-e) + b))
        return r / qpoch(q2, n, q2)

    return ph(a) * ph(b), S(term)


# ---- P_n(a) = sum_k a^k x^{k^2} [n+1-k choose k]_x ; argument a x^j passed as (a, j) ----
def gb(m, k):
    r = PS([1])
    for i in range(1, k + 1):
        r = r * (1 - qp(m - k + i)) / (1 - qp(i))
    return r


def P(n, a, j=0):
    a = F(a)
    if n < 0:
        return PS([1])
    s = PS([0])
    k = 0
    while n + 1 - k >= k:
        s = s + a ** k * qp(k * k + j * k) * gb(n + 1 - k, k)
        k += 1
    return s


def Pinf(a, j=0):
    a = F(a)
    return S(lambda k: a ** k * qp(k * k + j * k) / qpoch(q, k))


def c13(n, a):
    return P(n - 1, a) * P(n - 1, a, 1), P(n, a) * P(n - 2, a, 1) + (-F(a)) ** n * qp(n * (n + 1) // 2)


def c14(n, a):
    return P(n, a), P(n - 1, a, 1) + F(a) * q * P(n - 2, a, 2)


def c15(n, a, j):
    """P_n(a) = P_{n-1}(a) + a x^n P_{n-2}(a x^j): j = 1 is what the page writes, j = 0 is the true recurrence."""
    return P(n, a), P(n - 1, a) + F(a) * qp(n) * P(n - 2, a, j)


def cf(n, a, tail):
    """1/(1 + a x/(1 + a x^2/(1 + ... + a x^n/tail)))."""
    v = PS._lift(tail)
    for k in range(n, 0, -1):
        v = 1 + F(a) * qp(k) / v
    return 1 / v


def c16(n, a, eps):
    eps = F(eps)
    return (P(n - 1, a, 1) + eps * P(n - 2, a, 1)) / (P(n, a) + eps * P(n - 1, a)), cf(n, a, 1 + eps)


def c17(n, a, lam):
    """z = the root, small at x = 0, of lam z^2 + z {P_n(a) + lam P_{n-2}(ax)} = (-a)^n x^{n(n+1)/2}
    (fixed-point iteration, exact after a few steps); then eps = (P_{n-2}(ax) + z)/P_{n-1}(a)
    must satisfy eps = 1/(1 + ax/(1 + ... + a x^n/(1 + lam eps)))."""
    lam = F(lam)
    rhs = (-F(a)) ** n * qp(n * (n + 1) // 2)
    B = P(n, a) + lam * P(n - 2, a, 1)
    z = PS([0])
    for _ in range(12):
        z = (rhs - lam * z * z) / B
    eps = (P(n - 2, a, 1) + z) / P(n - 1, a)
    return eps, cf(n, a, 1 + lam * eps)


def c19(n, a):
    """n prime: P_{n-1}(a) + a P_{n-3}(ax) - 1 is divisible by 1 + x + ... + x^{n-1}.
    rhs = cyclotomic factor times the power-series quotient cut at the degree a polynomial quotient
    would have; it equals lhs exactly when the division is exact."""
    lhs = P(n - 1, a) + F(a) * P(n - 3, a, 1) - 1
    deg = max(i for i, c in enumerate(lhs.c) if c)
    cyc = PS([1] * n)
    return lhs, cyc * trunc(lhs / cyc, deg - (n - 1))


def c20(n, a):
    return (P(n - 2, a) * Pinf(a, 1),
            P(n - 3, a, 1) * Pinf(a) + (-F(a)) ** (n - 1) * qp(n * (n - 1) // 2) * Pinf(a, n))


CHECKS = {
    "p057-02": lambda: c02(1, 0, 2),
    "p057-02b": lambda: c02(2, 1, F(-3, 2)),
    "p057-02c": lambda: c02(F(1, 2), F(1, 2), 3),
    "p057-03": lambda: c03(1, 0, 2),
    "p057-03b": lambda: c03(2, 1, F(-3, 2)),
    "p057-11": lambda: c11(2, 3),
    "p057-11b": lambda: c11(F(1, 2), -3),
    "p057-13": lambda: c13(7, 2),
    "p057-13b": lambda: c13(5, F(-3, 2)),
    "p057-14": lambda: c14(8, 2),
    "p057-14b": lambda: c14(5, F(-3, 2)),
    "p057-15": lambda: c15(8, 2, 1),
    "p057-15-corr": lambda: c15(8, 2, 0),
    "p057-15-corr-b": lambda: c15(5, F(-3, 2), 0),
    "p057-16": lambda: c16(6, 2, F(1, 3)),
    "p057-16b": lambda: c16(5, F(-1, 2), 3),
    "p057-17": lambda: c17(4, 2, 3),
    "p057-17b": lambda: c17(3, F(-1, 2), F(2, 5)),
    "p057-19": lambda: c19(7, 2),
    "p057-19b": lambda: c19(5, F(-3, 2)),
    "p057-20": lambda: c20(5, 2),
    "p057-20b": lambda: c20(4, F(-1, 3)),
}
