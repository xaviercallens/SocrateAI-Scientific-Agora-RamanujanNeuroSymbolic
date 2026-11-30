"""Exact checks for lost notebook page 6 (image lost_nb_p-042.jpg). See pages/p006.md and ledger/p006.json."""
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


# ---- page 6 ----
def c01():
    s6 = ssum(1, lambda n: -qp(2 * n + 1) * (1 - qp(2 * n + 1)), lambda n: (1 + qp(2 * n + 1)) * (1 + qp(2 * n + 2)))
    s2 = ssum(q * (1 + q) / (1 - q), lambda n: q * (1 + qp(2 * n + 2)) * (1 + qp(2 * n + 3)), lambda n: 1 - qp(2 * n + 3))
    br = PS([1])
    for n in range(1, PS.N // 2 + 1):
        if n % 3:
            br = br + 6 * (1 if n % 3 == 1 else -1) * qp(2 * n) / (1 - qp(2 * n))
    return s6 + 2 * s2, qpoch(-q, None, q * q) / phim().subs_pow(2) * br


def c02(a):
    s1 = ssum(1, lambda n: a * qp(2 * n + 1) * (1 + a * qp(2 * n + 1)), lambda n: (1 - a * qp(2 * n + 1)) * (1 - a * qp(2 * n + 2)))
    t = ssum(q * (1 - q / a) / (1 + q / a), lambda n: q * (1 - qp(2 * n + 2) / a) * (1 - qp(2 * n + 3) / a),
             lambda n: 1 + qp(2 * n + 3) / a)
    num = tsum(lambda n: ((a ** (n + 1) + (1 / a) ** n) if n % 3 != 1 else 0, n * (n + 1) // 3 if n % 3 != 1 else 0), 0, 14)
    den = tsum(lambda n: (a ** (n + 1) + (1 / a) ** n, n * (n + 1)), 0, 8)
    return s1 + (1 - 1 / a) * t, psi() / (qpoch(a * q) * qpoch(-q / a, None, q * q)) * num / den


def _l03():  # sum q^n (-q^(n+1);q)_n / (q;q)_n = sum q^n (-q;q)_{2n} / (q^2;q^2)_n
    return ssum(1, lambda n: q * (1 + qp(2 * n + 1)) * (1 + qp(2 * n + 2)), lambda n: 1 - qp(2 * n + 2))


def c03():
    return _l03(), psi() * tsum(lambda n: ((-1) ** n, n * (3 * n + 2)), -5, 5) / phim()


def c03v():
    return _l03(), tsum(lambda n: ((-1) ** n, n * (3 * n + 2)), -5, 5) / phim()


def c03d():
    """Second reader. Entry 02 specialised to a = -1/q (not written on the page): its first series
    collapses to 1 (the factor (-aq;q^2)_n = (1;q^2)_n vanishes for n >= 1) and its second series
    becomes the left side of the 'e.g.' minus 1. On the right, (aq;q)_inf (-q/a;q^2)_inf becomes
    2 (-q;q)_inf (q^2;q^2)_inf, and numerator and denominator are multiplied by q to clear q^(-1)."""
    def th(f, rng):
        c = [F(0)] * PS.N
        for n in rng:
            for co, e in f(n):
                if 0 <= e < PS.N:
                    c[e] += co
        return PS(c)
    qnum = th(lambda n: [((-1) ** n, n * (n + 1) // 3 + n + 1), (-(-1) ** n, n * (n + 1) // 3 - n)],
              [n for n in range(0, 40) if n % 3 != 1])
    qden = th(lambda n: [((-1) ** n, n * (n + 1) + n + 1), (-(-1) ** n, n * (n + 1) - n)], range(0, 40))
    rhs = psi() / (2 * qpoch(-q) * qpoch(q * q, None, q * q)) * qnum / qden
    return _l03(), rhs


def c03e():
    """Second reader. The product dropped in the 'e.g.': psi(q) = (-q;q)_inf (q^2;q^2)_inf."""
    return psi(), qpoch(-q) * qpoch(q * q, None, q * q)


def c04():
    rhs = ssum(1, lambda n: qp(2 * n + 1) * (1 + qp(2 * n + 1)), lambda n: (1 - qp(2 * n + 1)) * (1 - qp(2 * n + 2)))
    return tsum(lambda n: ((-1) ** n, 6 * n * n), -4, 4) / qpoch(q), rhs


def c05():
    lhs = ssum(1 / (1 - q), lambda n: qp(2 * n + 2) * (1 + qp(2 * n + 2)), lambda n: (1 - qp(2 * n + 2)) * (1 - qp(2 * n + 3)))
    return lhs, tsum(lambda n: (1, n * (3 * n + 2)), -5, 5) / phim().subs_pow(2)


def c06():
    rhs = ssum(1, lambda n: q * (1 + qp(2 * n + 1)), lambda n: (1 - qp(2 * n + 1)) * (1 - qp(2 * n + 2)))
    num = tsum(lambda n: ((-1) ** (n * (n + 1) // 2), n * (3 * n - 1) // 2), -8, 8)
    return num / phim(), rhs


def c07():
    lhs = ssum(1 / (1 - q), lambda n: q * (1 + qp(2 * n + 2)), lambda n: (1 - qp(2 * n + 2)) * (1 - qp(2 * n + 3)))
    return lhs, tsum(lambda n: ((-1) ** n, 2 * n * (3 * n + 2)), -4, 4) / phim()


CHECKS = {
    "p006-01": c01,
    "p006-02": lambda: c02(F(2)), "p006-02b": lambda: c02(F(-3)),
    "p006-03": c03, "p006-03v": c03v, "p006-03d": c03d, "p006-03e": c03e,
    "p006-04": c04, "p006-05": c05, "p006-06": c06, "p006-07": c07,
}
