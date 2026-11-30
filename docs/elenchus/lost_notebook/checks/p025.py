"""Exact checks for lost notebook page 25 (image lost_nb_p-061.jpg). See pages/p025.md and ledger/p025.json."""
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
def phim():   # 1 - 2q + 2q^4 - 2q^9 + ...
    return tsum(lambda n: ((-1) ** n, n * n), -8, 8)


def B():      # 1 - q/(1+q^2) - q^3/((1+q^2)(1+q^4)) + q^6/(...) + + - - ...
    return S(lambda n: (-1) ** (n * (n + 1) // 2) * qp(n * (n + 1) // 2) / qpoch(-q2, n, q2))


def C():      # q^2/((1+q)(1+q^3)) - q^8/((1+q)(1+q^3)(1+q^5)(1+q^7)) + ...
    return S(lambda n: (-1) ** (n + 1) * qp(2 * n * n) / qpoch(-q, 2 * n, q2), 1)


def c01():
    return (S(lambda n: qp(n) / qpoch(qp(n + 1), n)) + S(lambda n: (-1) ** n * qp(n * n) * qpoch(q, n, q2)),
            2 * S(lambda n: qp(2 * n * n) / qpoch(q, n, q2)))


def c02():
    return (S(lambda n: qp(2 * n - 1) / qpoch(qp(n), n), 1), S(lambda n: qp(n) / qpoch(qp(n + 1), n), 1))


def c03():
    return (S(lambda n: qp(n) / qpoch(qp(n + 1), n + 1)) + S(lambda n: (-1) ** n * qp(n * n + 2 * n) * qpoch(q, n, q2)),
            2 * S(lambda n: qp(2 * n * n + 2 * n) / qpoch(q, n + 1, q2)))


def c04():
    return (S(lambda n: (-1) ** n * qp(n * (n + 1) // 2) / qpoch(-q, n) ** 2), B() + 2 * C())


def c05():
    return (S(lambda n: qp(n) / (qpoch(q, n) * qpoch(q, n, q2))),
            S(lambda n: (-1) ** n * qp(n * n) * qpoch(q, n, q2)) / phim())


def c06():
    return (S(lambda n: qp(n) / (qpoch(q, n - 1) * qpoch(q, n, q2)), 1),
            S(lambda n: (-1) ** (n - 1) * qp(n * n) * qpoch(q, n - 1, q2), 1) / phim())


def c07():
    return (S(lambda n: qp(2 * n - 1) / (qpoch(q, n - 1) * qpoch(q, n, q2)), 1),
            S(lambda n: (-1) ** (n - 1) * qp(n * n) * qpoch(q, n, q2), 1) / phim())


def c08():
    return (phim() * S(lambda n: qp(n * (n + 1) // 2) / qpoch(q2, n, q2)), B() - 2 * C())


CHECKS = {"p025-01": c01, "p025-02": c02, "p025-03": c03, "p025-04": c04,
          "p025-05": c05, "p025-06": c06, "p025-07": c07, "p025-08": c08}
