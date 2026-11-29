"""Exact checks for lost-notebook manuscript page 034 (image lost_nb_p-070.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p034.md, with
enough terms that truncation at x^60 is exact. Free parameters are set to rational values
(ids ending in "b" are the same identity at a second value). Ids ending in "x" are extra
computations quoted in the notes; they are not statements of the page.
A finite agreement is evidence for the reading, not a proof.
"""
from fractions import Fraction as F
from qcheck import PS, q, qpoch, agree

N = 60
x = q  # the manuscript writes x for the variable


def qp(e):
    """x^e (zero if e >= N)."""
    return PS([0] * e + [1]) if 0 <= e < N else PS([0])


def pl(a, m=1, K=62):
    """List of (a; x^m)_n for n = 0..K, built incrementally."""
    a, base = PS._lift(a), qp(m)
    out, p = [PS([1])], a
    for _ in range(K):
        out.append(out[-1] * (1 - p))
        p = p * base
    return out


def P(a, m=1):
    """Infinite product (a; x^m)_inf, exact below x^N."""
    return qpoch(a, None, qp(m))


def th(f, lo=-40, hi=40):
    """sum_{n=lo..hi} c*x^e where f(n) = (c, e)."""
    c = [F(0)] * N
    for n in range(lo, hi + 1):
        co, e = f(n)
        if 0 <= e < N:
            c[e] += F(co)
    return PS(c)


def S(term, hi, lo=0):
    """sum_{n=lo..hi-1} term(n); hi is chosen so that omitted terms have order >= N."""
    s = PS([0])
    for n in range(lo, hi):
        s = s + term(n)
    return s


def T(n):
    return n * (n + 1) // 2


def phi(s=1, m=1):
    """1 + 2s x^m + 2 x^(4m) + 2s x^(9m) + ... = sum_n s^n x^(m n^2)."""
    return th(lambda n: (s ** (n % 2), m * n * n))


def psi(s=1, m=1):
    """sum_{n>=0} s^n x^(m n(n+1)/2) = 1 + s x^m + x^(3m) + s x^(6m) + ..."""
    return th(lambda n: (s ** n, m * T(n)), 0, 20)


def f(u, v, s=1):
    """Ramanujan theta f(s x^u, s x^v) = sum_n s^n x^((u+v)n(n-1)/2 + u n) (u+v even or n(n-1)/2 integral)."""
    return th(lambda n: (s ** (n % 2), (u + v) * n * (n - 1) // 2 + u * n))


A_VALUES = (F(2), F(-2, 3))


def c01(a):
    def run():
        A, B, D = pl(-a * x, 1, 12), pl(-x / a, 1, 12), pl(x)
        lhs = S(lambda n: (-1) ** n * qp(T(n)) * A[n] * B[n] * D[n] / D[2 * n + 1], 11)
        rhs = th(lambda n: ((-1) ** n * (a ** (n + 1) + a ** (-n)) / (1 + a), n * (n + 1)), 0, 10)
        return lhs, rhs
    return run


def c02():
    c, D = pl(x ** 3, 3), pl(x)
    lhs = S(lambda n: (-1) ** n * qp(T(n)) * c[n] / D[2 * n + 1], 11)
    # exponents n(n+1) with n not = 1 mod 3; signs + - + - in that order: 1 - x^6 + x^12 - x^30 + x^42 - ...
    ns = [n for n in range(0, 12) if n % 3 != 1]
    c_ = [F(0)] * N
    for i, n in enumerate(ns):
        if n * (n + 1) < N:
            c_[n * (n + 1)] += (-1) ** i
    return lhs, PS(c_)


def c03():
    m1 = pl(-x)
    lhs = S(lambda n: (-1) ** n * qp(2 * n * (n + 1)) * qpoch(qp(4 * n + 6), n, qp(4)) / m1[4 * n + 2], 6)
    rhs = th(lambda n: (1, n * (4 * n + 3)), 0, 9) - th(lambda n: (1, n * (4 * n - 3)), 1, 9)
    return lhs, rhs


def c04():
    m1, D, xo = pl(-x), pl(x), pl(x, 2)
    return phi(-1, 3) / phi(-1), 1 + S(lambda n: 2 * qp(n * n) * m1[n - 1] / D[n] / xo[n], 8, 1)


def c05():
    m1, D = pl(-x), pl(x)
    return phi(-1, 2) / phi(-1), 1 + S(lambda n: 2 * qp(T(n)) * m1[n - 1] / D[n], 11, 1)


def c06():
    m2, D, xo = pl(-x * x, 2), pl(x), pl(x, 2)
    return phi(-1, 4) / phi(-1), 1 + S(lambda n: 2 * qp(T(n)) * m2[n - 1] / D[n] / xo[n], 11, 1)


def c07():
    m2, D = pl(-x * x, 2), pl(x)
    return phi(1, 3) / phi(-1, 2), 1 + S(lambda n: 2 * qp(2 * T(n)) * m2[n - 1] / D[2 * n], 8, 1)


def c08():
    m1, D, xo = pl(-x), pl(x), pl(x, 2)
    return phi(1) / phi(-1), 1 + S(lambda n: 4 * qp(T(n)) * m1[n - 1] ** 2 / D[n] / xo[n], 11, 1)


def c09():
    m1, D, xo = pl(-x), pl(x), pl(x, 2)
    return phi(-1, 3) / phi(-1), S(lambda n: qp(n * n) * m1[n] / D[n] / xo[n + 1], 8)


def c10():
    m1, D, xo = pl(-x), pl(x), pl(x, 2)
    return f(1, 5, -1) / phi(-1), S(lambda n: qp(2 * T(n)) * m1[n] / D[n] / xo[n + 1], 8)


CHECKS = {
    "p034-01": c01(F(2)), "p034-01b": c01(F(-3, 2)),
    "p034-02": c02, "p034-03": c03, "p034-04": c04, "p034-05": c05, "p034-06": c06,
    "p034-07": c07, "p034-08": c08, "p034-09": c09, "p034-10": c10,
}
