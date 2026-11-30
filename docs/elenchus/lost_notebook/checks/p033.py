"""Exact checks for lost-notebook manuscript page 033 (image lost_nb_p-069.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p033.md, with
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
        A, B, D = pl(-a * x, 2, 10), pl(-x / a, 2, 10), pl(x * x, 2)
        lhs = S(lambda n: qp(2 * n * n) * A[n] * B[n] / D[2 * n], 6)
        rhs = th(lambda n: (a ** n, 3 * n * n)) / P(x * x, 2)
        return lhs, rhs
    return run


def c02():
    mo, D = pl(-x, 2), pl(x)
    lhs = S(lambda n: qp(n * n) * mo[n] / D[2 * n], 8)
    rhs = th(lambda n: (1, n * (3 * n + 1))) / f(1, 3, -1)
    return lhs, rhs


def c03():
    xo, D = pl(x, 2), pl(x * x, 2)
    lhs = S(lambda n: qp(2 * n * n) * xo[n] ** 2 / D[2 * n], 6)
    rhs = th(lambda n: (1, n * (3 * n + 1) // 2)) / f(1, 3)
    return lhs, rhs


def c04():
    c, xo, D = pl(x ** 3, 6), pl(x, 2), pl(x * x, 2)
    lhs = S(lambda n: qp(2 * n * n) * c[n] / xo[n] / D[2 * n], 6)
    rhs = f(1, 5, -1) / P(x) * P(x ** 9, 18)
    return lhs, rhs


def c05(a):
    def run():
        A, B, xo, D = pl(-a * x, 2, 10), pl(-x / a, 2, 10), pl(x, 2), pl(x ** 4, 4)
        lhs = S(lambda n: qp(n * n) * A[n] * B[n] / xo[n] / D[n], 8)
        rhs = th(lambda n: (a ** n, 2 * n * n)) / f(1, 3, -1)
        return lhs, rhs
    return run


def c06(s):
    def run():
        mo, D = pl(-x, 2), pl(x ** 4, 4)
        lhs = S(lambda n: s ** n * qp(n * n) * mo[n] / D[n], 8)
        rhs = th(lambda n: (s ** (n % 2), n * (3 * n + 1) // 2)) / P(x ** 4, 4)
        return lhs, rhs
    return run


def c07():
    mo, D = pl(-x, 2), pl(x ** 4, 4)
    lhs = S(lambda n: qp(n * n + 2 * n) * mo[n] / D[n], 8)
    rhs = psi(1, 3) / P(x ** 4, 4)
    return lhs, rhs


def c08(base=3):
    """base=3: numerator factors (1+x^3)(1+x^6)... as the ink has them (second reader);
    base=6: (1+x^3)(1+x^9)..., the factors that entry 05 gives (extra check p033-08x)."""
    def run():
        c, D = pl(-x ** 3, base), pl(x * x, 2)
        lhs = S(lambda n: qp(n * n) * c[n] / D[2 * n], 8)
        num = th(lambda n: ((-1) ** ((n + 1) // 2), n * (n + 1)), 0, 10)
        rhs = num / f(1, 3, -1) * P(-x ** 6, 12)
        return lhs, rhs
    return run


def c09(base=3):
    """base=3: numerator factors (1-x^3)(1-x^6)... as the ink has them (second reader);
    base=6: (1-x^3)(1-x^9)..., the factors that entry 05 gives (extra check p033-09x).
    The squared denominator factors are taken as (1-x)^2(1-x^3)^2 in both cases."""
    def run():
        c, xo, D = pl(x ** 3, base), pl(x, 2), pl(x ** 4, 4)
        lhs = S(lambda n: qp(n * n) * c[n] / xo[n] ** 2 / D[n], 8)
        rhs = psi(1, 2) / f(1, 3, -1) * P(x ** 6, 12)
        return lhs, rhs
    return run


def c10(a):
    """'Summable': every term has constant term 1, so the series is taken in the sense of the
    mean of two consecutive partial sums, coefficient by coefficient. For n >= 30 the n-th term
    is (-1)^n L below x^60 (L the limiting product), so S_M + t_M/2 does not depend on M >= 30:
    it is the (C,1) = Abel sum of each coefficient sequence. Added by the second reader."""
    def run():
        A, B, D = pl(-a * x, 2), pl(-x / a, 2), pl(x ** 4, 4)
        t = lambda n: (-1) ** n * A[n] * B[n] / D[n]
        M = 32
        lhs = S(t, M) + t(M) * F(1, 2)
        rhs = th(lambda n: ((-a) ** n, n * n)) / (2 * psi(1, 2))
        return lhs, rhs
    return run


CHECKS = {
    "p033-01": c01(F(2)), "p033-01b": c01(F(-3, 2)),
    "p033-02": c02, "p033-03": c03, "p033-04": c04,
    "p033-05": c05(F(2)), "p033-05b": c05(F(-3, 2)),
    "p033-06": c06(1), "p033-06b": c06(-1),
    "p033-07": c07, "p033-08": c08(3), "p033-09": c09(3),
    "p033-08x": c08(6), "p033-09x": c09(6),
    "p033-10": c10(F(2)), "p033-10b": c10(F(-3, 2)),
}
