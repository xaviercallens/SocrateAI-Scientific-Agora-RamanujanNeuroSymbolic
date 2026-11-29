"""Exact checks for lost notebook page 3 (image lost_nb_p-039.jpg). See pages/p003.md and ledger/p003.json."""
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


# ---- page 3 ----
def phi3():  # phi(q) of entry 01: sum q^(n+1) (-q;q)_{2n} / (q;q^2)_{n+1}^2
    return ssum(q / (1 - q) ** 2, lambda n: q * (1 + qp(2 * n + 1)) * (1 + qp(2 * n + 2)),
                lambda n: (1 - qp(2 * n + 3)) ** 2)


def c02():
    lhs = ssum(1 / (1 - q), lambda n: qp(n + 1) * (1 + qp(n + 1)), lambda n: 1 - qp(2 * n + 3))
    p = phi3()
    c = [F(0)] * PS.N          # q^(-1) phi(q^3): coefficient of q^(3k-1) is phi_k (exact shift)
    for k in range(1, PS.N):
        if 3 * k - 1 < PS.N:
            c[3 * k - 1] = p.c[k]
    rhs = 2 * PS(c) + psi() ** 2 / tsum(lambda n: ((-1) ** n, 3 * n * n), -5, 5)
    return lhs, rhs


def c03():
    lhs = ssum(1, lambda n: -qp(2 * n + 1) * (1 - qp(2 * n + 1)), lambda n: (1 - qp(2 * n + 2)) ** 2)
    return lhs, 1 / psi()


def c04(a):
    lhs = ssum(1, lambda n: -qp(2 * n + 1) * (1 - qp(2 * n + 1)),
               lambda n: (1 + a * qp(2 * n + 2)) * (1 + qp(2 * n + 2) / a))
    s = ssum(q / (1 + a * q), lambda n: q * q * (1 - qp(2 * n + 1)),
             lambda n: (1 + a * qp(2 * n + 2)) * (1 + a * qp(2 * n + 3)))
    s3 = ssum(1, lambda n: -qp(2 * n + 1), lambda n: 1 + qp(2 * n + 2) / a)
    return lhs, (1 + a) * s + qpoch(q, None, q * q) / qpoch(-a * q) * s3


def c05(a):
    lhs = ssum(1 / (1 + a * q), lambda n: a * q * (1 - qp(2 * n + 1)) * (1 - a * qp(2 * n + 1)),
               lambda n: (1 + a * qp(2 * n + 2)) * (1 + a * qp(2 * n + 3)))
    return lhs, tsum(lambda n: ((-a) ** n, n * (n + 1)), 0, 9)


def c06(a, b):
    s1 = ssum(1 / (1 - a * q), lambda n: q * (1 + qp(n + 1)) * (1 + b * qp(n + 1)), lambda n: 1 - a * qp(2 * n + 3))
    s2 = ssum(1 / (1 + b * q), lambda n: q * q * (1 - qp(2 * n + 1)) * (1 - a * qp(2 * n + 1)),
              lambda n: (1 + b * qp(2 * n + 2)) * (1 + b * qp(2 * n + 3)))
    return qpoch(q, None, q * q) * qpoch(a * q, None, q * q) * s1, qpoch(-b * q) * s2


def c07(a, b, c, k):
    q2 = q * q
    pre = qpoch(a * q) / qpoch(-b * q) * qpoch(c * q, None, q2) / qpoch(k * q2, None, q2)
    s1 = ssum(1 / (1 - c * q), lambda n: q * (1 - k * qp(2 * n + 2)) * (a + b * qp(n + 1)),
              lambda n: (1 - qp(n + 1)) * (1 - c * qp(2 * n + 3)))
    s2 = ssum(1 / (1 + b * q),
              lambda n: q2 * (k - c * qp(2 * n + 1)) * (1 - a * qp(2 * n + 1)) * (1 - a * qp(2 * n + 2)),
              lambda n: (1 - qp(2 * n + 2)) * (1 + b * qp(2 * n + 2)) * (1 + b * qp(2 * n + 3)))
    return pre * s1, s2


CHECKS = {
    "p003-02": c02, "p003-03": c03,
    "p003-04": lambda: c04(F(2)), "p003-04b": lambda: c04(F(-3)),
    "p003-05": lambda: c05(F(2)), "p003-05b": lambda: c05(F(-3)),
    "p003-06": lambda: c06(F(2), F(3)), "p003-06b": lambda: c06(F(-3), F(1, 2)),
    "p003-07": lambda: c07(F(2), F(3), F(5), F(7)), "p003-07b": lambda: c07(F(-3), F(1, 2), F(2), F(-1, 3)),
}
