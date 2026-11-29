"""Exact checks for lost notebook page 2 (image lost_nb_p-038.jpg). See pages/p002.md and ledger/p002.json."""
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


# ---- page 2 ----
def c01(a):
    lhs = (1 + 1 / a) * ssum(q / ((1 - a * q) * (1 - q / a)),
                             lambda n: q * q * (1 + qp(2 * n + 1)) * (1 + qp(2 * n + 2)),
                             lambda n: (1 - a * qp(2 * n + 3)) * (1 - qp(2 * n + 3) / a))
    num = tsum(lambda n: ((-a) ** n, n * (n + 1) // 2), 0, 12)
    den = PS([1]) + tsum(lambda n: ((-1) ** n * (a ** n + (1 / a) ** n), n * n), 1, 8)
    rhs = psi() * num / den - tsum(lambda n: ((-a) ** n, n * (n + 1)), 0, 9)
    return lhs, rhs


def c02():
    lhs = qpoch(q) * ssum(1, lambda n: -qp(2 * n + 1) * (1 - qp(2 * n + 1)),
                          lambda n: (1 + qp(2 * n + 1)) * (1 + qp(2 * n + 2)))
    s1, s2 = PS([0]), PS([0])
    for n in range(1, 12):
        if n % 3 == 1:
            s1 = s1 + qp(n * (2 * n + 1) // 3) / (1 + qp(n))
        elif n % 3 == 2:
            s1 = s1 + qp(2 * n * (n + 1) // 3) / (1 + qp(n))
    for k in range(1, 5):
        s2 = s2 + qp(6 * k * k + k) / (1 - qp(k) + qp(2 * k))
    return lhs, 1 - 2 * s1 + 2 * s2


def f(a, sgn=1):
    """f_a(sgn*q) = sum q^(n^2) / prod_{k<=n} (1 + a q^k + q^(2k)), q -> sgn*q."""
    xp = lambda e: sgn ** e * qp(e)
    return ssum(1, lambda n: xp(2 * n + 1), lambda n: 1 + a * xp(n + 1) + xp(2 * n + 2))


def c04(a, b):
    assert a * a + b * b == 4
    lhs = (b - a + 2) / 4 * f(a, -1) + (b + a + 2) / 4 * f(-a, -1) - b / 2 * f(b)
    k = a * a * b * b - 2
    pr = PS([1])
    for n in range(1, PS.N):
        pr = pr * (1 - b * qp(n) + qp(2 * n))
    for n in range(1, PS.N // 4 + 1):
        pr = pr / (1 + k * qp(4 * n) + qp(8 * n))
    return lhs, qpoch(q ** 4, None, q ** 4) / qpoch(-q, None, q * q) * pr


def c05(a, b):
    assert a * a + a * b + b * b == 3
    lhs = (a + 1) * f(-a) + (b + 1) * f(-b) - (a + b - 1) * f(a + b)
    k = a * b * (a + b)
    pr = PS([1])
    for n in range(1, PS.N // 3 + 1):
        pr = pr * (1 + k * qp(3 * n) + qp(6 * n))
    return lhs, 3 * qpoch(q ** 3, None, q ** 3) ** 2 / qpoch(q) / pr


CHECKS = {
    "p002-01": lambda: c01(F(2)), "p002-01b": lambda: c01(F(-3)),
    "p002-02": c02,
    "p002-04": lambda: c04(F(6, 5), F(8, 5)), "p002-04b": lambda: c04(F(-10, 13), F(24, 13)),
    "p002-05": lambda: c05(F(-2, 7), F(-11, 7)), "p002-05b": lambda: c05(F(1), F(-2)),
}
