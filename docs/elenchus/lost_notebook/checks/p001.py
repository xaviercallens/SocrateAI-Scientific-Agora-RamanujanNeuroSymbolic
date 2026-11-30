"""Exact checks for lost notebook page 1 (image lost_nb_p-037.jpg). See pages/p001.md and ledger/p001.json."""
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


# ---- page 1 ----
def _s1(a):  # sum q^n (-q;q)_{2n} / ((aq;q^2)_{n+1} (q/a;q^2)_{n+1})
    return ssum(1 / ((1 - a * q) * (1 - q / a)),
                lambda n: q * (1 + qp(2 * n + 1)) * (1 + qp(2 * n + 2)),
                lambda n: (1 - a * qp(2 * n + 3)) * (1 - qp(2 * n + 3) / a))


def c01(a):
    s2 = ssum(1 / (1 - a * q), lambda n: q * (1 + qp(n + 1)), lambda n: 1 - a * qp(2 * n + 3))
    lhs = (1 + 1 / a) * _s1(a) - s2
    br = ssum(1 / ((a - q) * (1 - q)), lambda n: qp(4 * n + 4),
              lambda n: (a - qp(2 * n + 3)) * (1 - qp(2 * n + 3)))
    rhs = qpoch(-q) / qpoch(a * q, None, q * q) * br
    return lhs, rhs


def c02(a):
    rhs = ssum(1 / ((1 - q) * (1 - q / a)),
               lambda n: a * q * (1 + qp(2 * n + 1) / a) * (1 + qp(2 * n + 2) / a),
               lambda n: (1 - qp(2 * n + 3)) * (1 - qp(2 * n + 3) / a))
    return _s1(a), rhs


def c03(a, b, c):
    lhs = ssum(q, lambda n: q * (1 + a * qp(n + 1)) * (1 + b * qp(n + 1)), lambda n: 1 + c * qp(n + 1))
    s1 = ssum(q * (c + 1) / ((c / a - q) * (c / b - q)), lambda n: qp(n + 2) * (c + qp(n + 1)),
              lambda n: (c / a - qp(n + 2)) * (c / b - qp(n + 2)))
    s2 = ssum(q / ((c / a - q) * (c / b - q)), lambda n: qp(2 * n + 3),
              lambda n: (c / a - qp(n + 2)) * (c / b - qp(n + 2)))
    rhs = c / (a * b) * s1 - c / (a * b) * qpoch(-a * q) * qpoch(-b * q) / qpoch(-c * q) * s2
    return lhs, rhs


def c04(a, b, c):
    s1 = ssum(1, lambda n: qp(n) * (c + qp(n + 1)), lambda n: (a + qp(n + 1)) * (b + qp(n + 1)))
    s2 = ssum(q / ((c / a - q) * (c / b - q)), lambda n: qp(n + 2) * (c + qp(n + 1)),
              lambda n: (c / a - qp(n + 2)) * (c / b - qp(n + 2)))
    lhs = s1 + c * (1 + 1 / a) * (1 + 1 / b) * s2
    x = a * b / c
    th = tsum(lambda n: (x ** n + (1 / x) ** (n + 1), n * (n + 1) // 2), 0, 12)
    rhs = qpoch(-q / c) * th / (qpoch(a * q / c) * qpoch(b * q / c) * qpoch(-q / a) * qpoch(-q / b))
    return lhs, rhs


def c05(a):
    lhs = PS([1]) / (1 + a)
    for n in range(1, 12):
        lhs = lhs + (-1) ** n * qp(n * (n + 1) // 2) * (1 / (1 + a * qp(n)) + 1 / (a + qp(n)))
    num = tsum(lambda n: ((-1) ** n * (2 * n + 1), n * (n + 1) // 2), 0, 12)
    den = tsum(lambda n: (a ** (n + 1) + (1 / a) ** n, n * (n + 1) // 2), 0, 12)
    return lhs, num / den


def c06(a):
    s = PS([1]) / (1 + a)
    for n in range(1, 7):
        s = s + qp(n * (2 * n + 1)) * (1 / (1 + a * qp(2 * n)) + 1 / (a + qp(2 * n)))
    rhs = psi() * ssum(1, lambda n: -qp(2 * n + 1) * (1 - qp(2 * n + 1)),
                       lambda n: (1 + a * qp(2 * n + 2)) * (1 + qp(2 * n + 2) / a))
    return (1 + a) * s, rhs


A1, A2 = F(2), F(-3)
T1, T2 = (F(2), F(3), F(5)), (F(1, 2), F(-3), F(7))
CHECKS = {
    "p001-01": lambda: c01(A1), "p001-01b": lambda: c01(A2),
    "p001-02": lambda: c02(A1), "p001-02b": lambda: c02(A2),
    "p001-03": lambda: c03(*T1), "p001-03b": lambda: c03(*T2),
    "p001-04": lambda: c04(*T1), "p001-04b": lambda: c04(*T2),
    "p001-05": lambda: c05(A1), "p001-05b": lambda: c05(A2),
    "p001-06": lambda: c06(A1), "p001-06b": lambda: c06(A2),
}
