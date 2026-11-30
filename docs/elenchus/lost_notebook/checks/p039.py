"""Exact checks for lost-notebook manuscript page 039 (image lost_nb_p-075.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p039.md, with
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


def pent(a, m=1):
    return (th(lambda n: (a ** (3 * n), m * n * (3 * n + 1) // 2), 0, 9)
            - th(lambda n: (a ** (3 * n - 1), m * n * (3 * n - 1) // 2), 1, 9))


def c01():
    m3, u, v = pl(-x ** 3, 3), pl(-x, 3), pl(-x * x, 3)
    lhs = S(lambda n: qp(3 * n * n) / m3[n] ** 2, 5)
    rhs = 4 * S(lambda n: qp(3 * n * n - 3 * n + 1) / u[n] / v[n], 6, 1) + phi(-1) ** 2 / P(x ** 3, 3)
    return lhs, rhs


def c02(a):
    def run():
        b1, b2 = pl(-a * x, 3), pl(-a * x * x, 3)
        lhs = (S(lambda n: (-1) ** n * a ** (2 * n) * qp(n * (3 * n + 1) // 2) / b1[n + 1], 8)
               + S(lambda n: (-1) ** (n - 1) * a ** (2 * n - 1) * qp(n * (3 * n - 1) // 2) / b2[n], 8, 1))
        return lhs, pent(a, 3)
    return run


def c03(a):
    def run():
        A3, B3 = pl(-a * x ** 3, 3), pl(-x ** 3 / a, 3)
        A1, B2, B1, A2 = pl(-a * x, 3), pl(-x * x / a, 3), pl(-x / a, 3), pl(-a * x * x, 3)
        e = lambda n: 3 * n * n - 3 * n + 1
        lhs = (S(lambda n: qp(3 * n * n) / A3[n] / B3[n], 5)
               - (1 + a) * S(lambda n: qp(e(n)) / A1[n] / B2[n], 6, 1)
               - (1 + 1 / a) * S(lambda n: qp(e(n)) / B1[n] / A2[n], 6, 1))
        return lhs, P(x) ** 2 / P(x ** 3, 3) / P(-a * x) / P(-x / a)
    return run


def c04(a):
    def run():
        t2 = (th(lambda n: ((-1) ** n * a ** (3 * n), n * (3 * n + 1) // 2), 0, 9)
              + th(lambda n: ((-1) ** n * a ** (3 * n - 1), n * (3 * n - 1) // 2), 1, 9))
        c = pl(-a * a * x ** 3, 4)
        rhs = S(lambda n: (-1) ** n * a ** (4 * n + 3) * qp(2 * (n + 1) ** 2) / c[n + 1], 6)
        return (pent(a) - t2) * F(1, 2), rhs
    return run


def c05(a):
    def run():
        A, B, Am, Bm = pl(-a * x), pl(-x / a), pl(a * x), pl(x / a)
        lhs = (S(lambda n: qp(n * n) / A[n] / B[n], 8) / (2 * (a + 1))
               + S(lambda n: qp(n * n) / Am[n] / Bm[n], 8) / (2 * (a - 1)))
        C, D = pl(-a * a * x, 4, 20), pl(-x ** 3 / (a * a), 4, 20)
        den = th(lambda n: ((-1) ** n * (a ** (2 * n + 1) - a ** (-2 * n - 1)), 2 * T(n)), 0, 8)
        rhs = (a * S(lambda n: qp((2 * n - 1) ** 2) / C[n] / D[n], 5, 1)
               + P(x ** 4, 4) / C[20] / D[20] * phi(1) / den)
        return lhs, rhs
    return run


def c06x(a):
    """Not a statement of the page (entry 06 is struck out and blotted): the half-SUM companion of
    entry 04 that fits the legible fragments '(1/2)(1 - a^2x + a^3x^2 - ...' and '= 1/(1+a^2[x]) - a^4x^2/((1+a^2x)(1+...'."""
    def run():
        t2 = (th(lambda n: ((-1) ** n * a ** (3 * n), n * (3 * n + 1) // 2), 0, 9)
              + th(lambda n: ((-1) ** n * a ** (3 * n - 1), n * (3 * n - 1) // 2), 1, 9))
        c = pl(-a * a * x, 4)
        rhs = S(lambda n: (-1) ** n * a ** (4 * n) * qp(2 * n * n) / c[n + 1], 6)
        return (pent(a) + t2) * F(1, 2), rhs
    return run


CHECKS = {
    "p039-06x": c06x(A_VALUES[0]),
    "p039-01": c01,
    "p039-02": c02(A_VALUES[0]), "p039-02b": c02(A_VALUES[1]),
    "p039-03": c03(A_VALUES[0]), "p039-03b": c03(A_VALUES[1]),
    "p039-04": c04(A_VALUES[0]), "p039-04b": c04(A_VALUES[1]),
    "p039-05": c05(A_VALUES[0]), "p039-05b": c05(A_VALUES[1]),
}
