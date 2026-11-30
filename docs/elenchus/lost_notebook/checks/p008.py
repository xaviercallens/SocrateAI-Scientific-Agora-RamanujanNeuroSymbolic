"""Exact checks for lost notebook page 8 (image lost_nb_p-044.jpg). See pages/p008.md and ledger/p008.json."""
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


# ---- page 8 ----
def c01():
    q2 = q * q
    s1 = ssum(1, lambda n: qp(4 * n + 2) * (1 + qp(4 * n + 2)), lambda n: (1 + qp(4 * n + 4)) ** 2)
    s2 = ssum(q / (1 + q2), lambda n: q * (1 + qp(2 * n + 1)) * (1 + qp(2 * n + 2)), lambda n: 1 + qp(4 * n + 6))
    return s1 + 4 * s2, phi() ** 2 / tsum(lambda n: ((-1) ** ((n + 1) // 2), n * (n + 1)), 0, 9)


def _a():  # sum q^(n+1) (-q^2;q^2)_n / (q;q^2)_{n+1}
    return ssum(q / (1 - q), lambda n: q * (1 + qp(2 * n + 2)), lambda n: 1 - qp(2 * n + 3))


def c02():
    rhs = ssum(q / (1 - q) ** 2, lambda n: qp(2 * n + 3) * (1 + qp(2 * n + 1)), lambda n: (1 - qp(2 * n + 3)) ** 2)
    return _a(), rhs


def c03():
    num = PS([0])
    for n in range(1, 7):
        num = num - (-1) ** n * qp(n * (2 * n - 1)) / (1 - qp(2 * n - 1))
    return _a(), num / tsum(lambda n: ((-1) ** ((n + 1) // 2), n * (n + 1) // 2), 0, 12)


def c04(a):
    q2 = q * q
    lhs = (1 + 1 / a) * ssum(q / ((1 + a * q) * (1 + q / a)), lambda n: q2 * (1 - qp(2 * n + 1)),
                             lambda n: (1 + a * qp(2 * n + 3)) * (1 + qp(2 * n + 3) / a))
    th = tsum(lambda n: ((-a) ** n, n * (n + 1) // 2), 0, 12)
    num = tsum(lambda n: ((1 if n % 3 == 0 else -1) * a ** n if n % 3 != 1 else 0, n * (n + 1) // 3 if n % 3 != 1 else 0), 0, 14)
    den = PS([1]) + tsum(lambda n: (a ** n + (1 / a) ** n, n * n), 1, 8)
    return lhs, th - num / den * qpoch(q)


def c05(a):
    s1 = ssum(1, lambda n: -qp(2 * n + 1) * (1 - qp(2 * n + 1)), lambda n: (1 + a * qp(2 * n + 2)) * (1 + qp(2 * n + 2) / a))
    s2 = ssum(q / ((1 + a * q) * (1 + q / a)), lambda n: -qp(2 * n + 3) * (1 - qp(2 * n + 1)),
              lambda n: (1 + a * qp(2 * n + 3)) * (1 + qp(2 * n + 3) / a))
    return s1 - (1 + a) * (1 + 1 / a) * s2, phim() * qpoch(q, None, q * q) / (qpoch(-a * q) * qpoch(-q / a))


CHECKS = {
    "p008-01": c01, "p008-02": c02, "p008-03": c03,
    "p008-04": lambda: c04(F(2)), "p008-04b": lambda: c04(F(-3)),
    "p008-05": lambda: c05(F(2)), "p008-05b": lambda: c05(F(-3)),
}
