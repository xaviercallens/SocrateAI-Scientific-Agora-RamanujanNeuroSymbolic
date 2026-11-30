"""Exact checks for lost notebook page 81 (image lost_nb_p-117.jpg). See pages/p081.md and ledger/p081.json."""
from fractions import Fraction as F

from qcheck import PS, q, qpoch, agree  # noqa: F401


def qp(e):
    """q^e (zero series if e is outside [0, PS.N))."""
    return PS([0] * e + [1]) if 0 <= e < PS.N else PS([0])


def poly(terms):
    """sum c*q^e for (c, e) in terms; exponents >= PS.N are dropped."""
    c = [F(0)] * PS.N
    for co, e in terms:
        if 0 <= e < PS.N:
            c[e] += F(co)
    return PS(c)


def trunc(s, d):
    """Keep the coefficients of q^0..q^d only."""
    return PS(s.c[: d + 1])


def partitions(n):
    p = [1] + [0] * n
    for k in range(1, n + 1):
        for m in range(k, n + 1):
            p[m] += p[m - k]
    return p



def triple_series(a):
    """sum_{n>=0} (-1)^n q^{n(n+1)/2} (a^-n + ... + a^n), the reading of p081-03."""
    a = F(a)
    return poly(((-1) ** n * sum(a ** k for k in range(-n, n + 1)), n * (n + 1) // 2) for n in range(12))


def c03(a):
    a = F(a)
    return triple_series(a), qpoch(q) * qpoch(a * q) * qpoch(q / a)


def comp(n):
    """c_n = sum_{k=-n}^{n} a^k for a a primitive 5th root of unity, written x + y*s with s = a^2 + a^-2
    (uses 1 + a + a^-1 + a^2 + a^-2 = 0, i.e. a + a^-1 = -1 - s). Returns (x, y)."""
    r0 = sum(1 for k in range(-n, n + 1) if k % 5 == 0)
    m1 = sum(1 for k in range(-n, n + 1) if k % 5 == 1)   # same count for residue 4
    m2 = sum(1 for k in range(-n, n + 1) if k % 5 == 2)   # same count for residue 3
    return r0 - m1, m2 - m1


def c05_const():
    # p081-03 with q -> q^2 and a^5 = 1: part free of s  versus  1 - q^20 - q^30 + ... = sum_k (-1)^k q^{5k(5k+1)}
    lhs = poly(((-1) ** n * comp(n)[0], n * (n + 1)) for n in range(12))
    rhs = poly(((-1) ** k, 5 * k * (5 * k + 1)) for k in range(-3, 4))
    return lhs, rhs


def c05_s():
    # coefficient of s = a^2 + 1/a^2  versus  q^2 (1 - q^10 - q^40 + ...) = q^2 sum_k (-1)^k q^{5k(5k+3)}
    lhs = poly(((-1) ** n * comp(n)[1], n * (n + 1)) for n in range(12))
    rhs = poly(((-1) ** k, 2 + 5 * k * (5 * k + 3)) for k in range(-3, 4))
    return lhs, rhs


TRI_WRITTEN = [0, 1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78, 91, 105, 120, 136]


def c09():
    return poly((1, e) for e in TRI_WRITTEN), poly((1, n * (n + 1) // 2) for n in range(20))


def c13():
    # 10-dissection of sum q^{n(n+1)/20}, after q -> q^10; right side = the terms as written on the page
    written = ([10 * e for e in (0, 1, 12, 19, 21)]            # 1 + q + q^12 + q^19 + q^21
               + [1 + 10 * e for e in (0, 2, 9)]               # q^{1/10}(1 + q^2 + q^9 + ..)
               + [3 + 10 * e for e in (0, 15, 25)]             # q^{3/10}(1 + q^15 + q^25)
               + [6 + 10 * e for e in (0, 3, 6, 13)]           # q^{6/10}(1 + q^3 + q^6 + q^13 +)
               + [15 + 10 * e for e in (0, 3, 4)]              # q^{15/10}(1 + q^3 + q^4
               + [28 + 10 * e for e in (0, 5)])                # q^{28/10}(1 + q^5 +)
    return poly((1, n * (n + 1) // 2) for n in range(20)), poly((1, e) for e in written)


CHECKS = {
    "p081-03b": lambda: c03(2),
    "p081-03c": lambda: c03(F(1, 3)),
    "p081-05": c05_const,
    "p081-05b": c05_s,
    "p081-09": c09,
    "p081-13": c13,
}
