"""Exact checks for lost notebook page 5 (image lost_nb_p-041.jpg). See pages/p005.md and ledger/p005.json."""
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


# ---- page 5 ----
def _s(a):  # sum q^(n+1) (-q;q)_{2n} / ((aq;q^2)_{n+1} (q/a;q^2)_{n+1})
    return ssum(q / ((1 - a * q) * (1 - q / a)), lambda n: q * (1 + qp(2 * n + 1)) * (1 + qp(2 * n + 2)),
                lambda n: (1 - a * qp(2 * n + 3)) * (1 - qp(2 * n + 3) / a))


def c01(a):
    lhs = (1 + a) * ssum(q / (1 - q), lambda n: q * q * (1 + a * qp(2 * n + 1)) * (1 + a * qp(2 * n + 2)),
                         lambda n: 1 - qp(2 * n + 3)) + tsum(lambda n: ((-a) ** n, n * (n + 1) // 2), 0, 12)
    rhs = qpoch(-a * q) / qpoch(q, None, q * q) * ssum(1, lambda n: -a * qp(n + 1), lambda n: 1 + a * qp(n + 1))
    return lhs, rhs


def c02(a):
    lhs = ssum(1, lambda n: q * (1 - a * qp(2 * n + 1)), lambda n: 1 + qp(n + 1))
    rhs = 2 * tsum(lambda n: ((-a) ** n, n * (n + 1)), 0, 9) - qpoch(q, None, q * q) * qpoch(a * q, None, q * q) \
        * ssum(1 / (1 - a * q), lambda n: -a * qp(2 * n + 2), lambda n: 1 - a * qp(2 * n + 3))
    return lhs, rhs


def c03(a, b):
    lhs = ssum(1 / (1 + b * q), lambda n: q * (1 - qp(2 * n + 1)) * (a - b * b * qp(2 * n + 1)),
               lambda n: (1 + b * qp(2 * n + 2)) * (1 + b * qp(2 * n + 3)))
    rhs = ssum(1 / (1 - a * q), lambda n: -qp(n + 1) * (b + a * qp(n + 1)), lambda n: 1 - a * qp(2 * n + 3))
    return lhs, rhs


def c05(a):
    q2 = q * q
    q4 = q2 * q2
    s1 = ssum(1, lambda n: -qp(4 * n + 2) * (1 - qp(4 * n + 2)),
              lambda n: (1 + a * qp(4 * n + 4)) * (1 + qp(4 * n + 4) / a))
    rhs = psi() / qpoch(q, None, q2) * qpoch(-a * q2, None, q4) * qpoch(-q2 / a, None, q4) \
        / (qpoch(-a * q4, None, q4) * qpoch(-q4 / a, None, q4)) / (qpoch(a * q, None, q2) * qpoch(q / a, None, q2))
    return s1 + (1 + a) * (1 + 1 / a) * _s(a), rhs


def c06(a):
    lhs = qpoch(-a * q) * qpoch(-q / a) * qpoch(q) * ssum(
        1, lambda n: -qp(2 * n + 1) * (1 - qp(2 * n + 1)), lambda n: (1 + a * qp(2 * n + 2)) * (1 + qp(2 * n + 2) / a))
    r = PS([1])
    for n in range(1, 12):
        r = r + (a ** n + (1 / a) ** n + 2 * (-1) ** n) * qp(n * (n + 1) // 2) / (1 + qp(n))
    return lhs, r


def c07(a):
    num = PS([0])
    for n in range(1, 9):
        num = num - (-1) ** n * qp(n * n) * (1 / (1 - a * qp(2 * n - 1)) + 1 / (a - qp(2 * n - 1)))
    return (1 + 1 / a) * _s(a), num / phim()


def c08(a):
    num = PS([0])
    for n in range(1, 9):
        num = num - (-1) ** n * (a ** (n - 1) + (1 / a) ** n) * qp(n * n) / (1 - qp(2 * n - 1))
    den = PS([1]) + tsum(lambda n: ((-1) ** n * (a ** n + (1 / a) ** n), n * n), 1, 8)
    return (1 + 1 / a) * _s(a), num / den


def c04s(a, beta, m):
    """Second reader. Entry 04 ('??') on the slice b = beta*q^m (m >= 1). There both sides are
    formal power series in q: the n-th term of the left series has order >= n*m >= n, because
    each factor (b + a q^j) then has positive order. This tests the identity as a formal
    identity in (b, q) on that slice only; it says nothing about numerical b."""
    b = beta * qp(m)
    lhs = ssum(1 / (1 - a * q), lambda n: -(1 + qp(n + 1)) * (b + a * qp(n + 1)), lambda n: 1 - a * qp(2 * n + 3))
    rhs = ssum(1 / (1 + b), lambda n: -qp(n + 1) * (b + a * qp(n + 1)), lambda n: 1 + b * qp(n + 1))
    return lhs, rhs


A1, A2 = F(2), F(-3)
CHECKS = {
    "p005-01": lambda: c01(A1), "p005-01b": lambda: c01(A2),
    "p005-02": lambda: c02(A1), "p005-02b": lambda: c02(A2),
    "p005-03": lambda: c03(F(2), F(5)), "p005-03b": lambda: c03(F(-3), F(-1, 2)),
    "p005-04": lambda: c04s(F(2), F(5), 1), "p005-04b": lambda: c04s(F(-3), F(1, 2), 2),
    "p005-05": lambda: c05(A1), "p005-05b": lambda: c05(A2),
    "p005-06": lambda: c06(A1), "p005-06b": lambda: c06(A2),
    "p005-07": lambda: c07(A1), "p005-07b": lambda: c07(A2),
    "p005-08": lambda: c08(A1), "p005-08b": lambda: c08(A2),
}
