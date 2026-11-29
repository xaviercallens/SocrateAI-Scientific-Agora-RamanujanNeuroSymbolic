"""Exact checks for lost notebook page 4 (image lost_nb_p-040.jpg). See pages/p004.md and ledger/p004.json."""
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


# ---- page 4 ----
def phi6():  # sum (-1)^n q^(n^2) (q;q^2)_n / (-q;q)_{2n}
    return ssum(1, lambda n: -qp(2 * n + 1) * (1 - qp(2 * n + 1)), lambda n: (1 + qp(2 * n + 1)) * (1 + qp(2 * n + 2)))


def psi6():  # sum (-1)^n q^((n+1)^2) (q;q^2)_n / (-q;q)_{2n+1}
    return ssum(q / (1 + q), lambda n: -qp(2 * n + 3) * (1 - qp(2 * n + 1)), lambda n: (1 + qp(2 * n + 2)) * (1 + qp(2 * n + 3)))


def c01():
    s1, s2 = PS([1]), PS([0])
    for n in range(1, 9):
        s1 = s1 + 4 * qp(n * (n + 1)) / (1 + qp(2 * n))
        s2 = s2 + qp(n * n) / (1 + qp(2 * n - 1))
    return phi() * s1 - 8 * psi().subs_pow(2) * s2, phim() ** 3


def c02(a):
    lhs = ssum(1, lambda n: -qp(2 * n + 1) * (1 - qp(2 * n + 1)),
               lambda n: (1 + a * qp(2 * n + 2)) * (1 + qp(2 * n + 2) / a))
    s = avg(1, lambda n: 1 - qp(2 * n + 1), lambda n: (1 + a * qp(n + 1)) * (1 + qp(n + 1) / a))
    return lhs, s + F(1, 2) * qpoch(q, None, q * q) * phim() / (qpoch(-a * q) * qpoch(-q / a))


def c03(a):
    s = avg(1 / (1 - q), lambda n: (1 + a * qp(n + 1)) * (1 + qp(n + 1) / a), lambda n: 1 - qp(2 * n + 3))
    rhs = tsum(lambda n: ((-1) ** n * (a ** n + (1 / a) ** (n + 1)), n * (n + 1) // 2), 0, 12) * F(1, 2)
    return (1 + 1 / a) * s, rhs


def c04(a):
    lhs = ssum(1, lambda n: q * (1 - qp(2 * n + 1)), lambda n: (1 + a * qp(n + 1)) * (1 + qp(n + 1) / a))
    rhs = (1 + a) * tsum(lambda n: ((-a) ** n, n * (n + 1) // 2), 0, 12) \
        - a * qpoch(q, None, q * q) / (qpoch(-a * q) * qpoch(-q / a)) * tsum(lambda n: ((-a * a) ** n, n * (n + 1)), 0, 9)
    return lhs, rhs


def c05():
    pent = tsum(lambda n: (1, n * (3 * n - 1) // 2), -8, 8)
    r = PS([1])
    for n in range(1, 8):
        r = r + 2 * qp(n * (3 * n + 1) // 2) * (1 + qp(2 * n)) / (1 + qp(3 * n))
    return pent * phi6(), r


def c06():
    r = PS([0])
    for n in range(0, 8):
        r = r + qp(3 * n * (n + 1) // 2) / (1 + qp(3 * n + 1))
        m = n + 1   # index -m: q^(3m(m-1)/2) / (1 + q^(1-3m)) = q^(3m(m-1)/2 + 3m - 1) / (1 + q^(3m-1))
        r = r + qp(3 * m * (m - 1) // 2 + 3 * m - 1) / (1 + qp(3 * m - 1))
    return psi().subs_pow(3) * phi6(), r


def c06lit():
    """Second reader. Entry 06 with the prefactor as the ink has it, 1 + q^3 + q^7 + ... (three
    written terms only; any continuation with higher exponents leaves the coefficient of q^7 wrong)."""
    _, r = c06()
    return tsum(lambda n: (1, (0, 3, 7)[n]), 0, 2) * phi6(), r


def c07():
    pent = tsum(lambda n: (1, n * (3 * n - 1) // 2), -8, 8)
    r = PS([0])
    for k in range(1, 8):
        r = r + qp(k * (3 * k - 1) // 2) / (1 + qp(3 * k - 2)) + qp(k * (3 * k + 1) // 2) / (1 + qp(3 * k - 1))
    return pent * psi6(), r


def c08():
    s = avg(1, lambda n: 1 - qp(6 * n + 3), lambda n: (1 + qp(3 * n + 3)) ** 2)
    return s - 2 * psi6(), F(1, 2) * phim() ** 2 / psi().subs_pow(3)


CHECKS = {
    "p004-01": c01,
    "p004-02": lambda: c02(F(2)), "p004-02b": lambda: c02(F(-3)),
    "p004-03": lambda: c03(F(2)), "p004-03b": lambda: c03(F(-3)),
    "p004-04": lambda: c04(F(2)), "p004-04b": lambda: c04(F(-3)),
    "p004-05": c05, "p004-06": c06lit, "p004-06v": c06, "p004-07": c07, "p004-08": c08,
}
