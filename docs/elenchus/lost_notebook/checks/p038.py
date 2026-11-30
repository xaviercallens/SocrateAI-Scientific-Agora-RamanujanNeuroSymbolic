"""Exact checks for lost-notebook manuscript page 038 (image lost_nb_p-074.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p038.md, with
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


def psi_a(a, m=1):
    """psi(x^m) of the page with parameter a: sum_{n>=0} a^n x^(m n(n+1)/2)."""
    return th(lambda n: (a ** n, m * T(n)), 0, 12)


def pent3(a):
    """1 - a^2 x^3 + a^3 x^6 - a^5 x^15 + a^6 x^21 - ..."""
    return (th(lambda n: (a ** (3 * n), 3 * n * (3 * n + 1) // 2), 0, 6)
            - th(lambda n: (a ** (3 * n - 1), 3 * n * (3 * n - 1) // 2), 1, 6))


def bracket(a):
    """psi(x) - 3 a x psi(x^9), the second psi taken with a^3 in place of a."""
    return psi_a(a) - 3 * a * x * psi_a(a ** 3, 9)


def c03(a):
    def run():
        # psi(x) + w^2 psi(xw) + w psi(xw^2) = 3 * (terms of psi whose exponent is = 1 mod 3)
        p = psi_a(a)
        lhs = PS([3 * c if i % 3 == 1 else 0 for i, c in enumerate(p.c)])
        return lhs, 3 * a * x * psi_a(a ** 3, 9)
    return run


def c04(a):
    def run():
        b = pl(-a * x, 3)
        lhs = S(lambda n: (-1) ** n * a ** (2 * n) * qp(n * (3 * n + 1) // 2) / b[n + 1], 8)
        return lhs, (pent3(a) + bracket(a)) * F(1, 2)
    return run


def c05(a):
    def run():
        b = pl(-a * x * x, 3)
        lhs = S(lambda n: (-1) ** (n - 1) * a ** (2 * n - 1) * qp(n * (3 * n - 1) // 2) / b[n], 8, 1)
        return lhs, (pent3(a) - bracket(a)) * F(1, 2)
    return run


def c06(a):
    def run():
        A1, B5, B1, A5 = pl(-a * x, 6, 6), pl(-x ** 5 / a, 6, 6), pl(-x / a, 6, 6), pl(-a * x ** 5, 6, 6)
        A3, B3 = pl(-a * x ** 3, 6, 6), pl(-x ** 3 / a, 6, 6)
        e = lambda n: 6 * n * (n - 1) + 1
        lhs = (1 - a * S(lambda n: qp(e(n)) / A1[n] / B5[n], 5, 1)
               - S(lambda n: qp(e(n)) / B1[n] / A5[n], 5, 1) / a
               - S(lambda n: qp(e(n) + 1) / A3[n] / B3[n], 5, 1))
        rhs = P(x * x, 2) ** 3 / P(x ** 6, 6) / th(lambda n: (a ** n, n * n))
        return lhs, rhs
    return run


def c07(a):
    def run():
        A1, A2 = pl(-a * x), pl(-a * x * x, 2)
        return (S(lambda n: (-a) ** n * qp(n) / A2[n], N),
                S(lambda n: (-a) ** n * qp(T(n)) / A1[n], 11))
    return run


def c08(a):
    def run():
        A, D = pl(-a * x), pl(x * x, 2)
        lhs = S(lambda n: a ** n * qp(2 * T(n)) / D[n] / (1 + a * qp(2 * n + 1)), 8)
        return lhs, P(-a * x * x, 2) * S(lambda n: (-a) ** n * qp(T(n)) / A[n], 11)
    return run


def ser(e):
    D = pl(x ** 4, 4)
    return S(lambda n: qp(n * n + e * n) / D[n], 8)


def c09():
    return f(1, 9) / f(4, 16, -1), ser(0)


def c09b():
    return ser(0), f(2, 3, -1) / f(1, 3, -1)


def c10():
    return ser(2), f(1, 4, -1) / f(1, 3, -1)


def c10x():
    """Not written on the page (the left quotient is unfinished): f(x^3,x^7)/f(-x^8,-x^12)."""
    return f(3, 7) / f(8, 12, -1), ser(2)


CHECKS = {
    "p038-03": c03(A_VALUES[0]), "p038-03b": c03(A_VALUES[1]),
    "p038-04": c04(A_VALUES[0]), "p038-04b": c04(A_VALUES[1]),
    "p038-05": c05(A_VALUES[0]), "p038-05b": c05(A_VALUES[1]),
    "p038-06": c06(A_VALUES[0]), "p038-06b": c06(A_VALUES[1]),
    "p038-07": c07(A_VALUES[0]), "p038-07b": c07(A_VALUES[1]),
    "p038-08": c08(A_VALUES[0]), "p038-08b": c08(A_VALUES[1]),
    "p038-09": c09, "p038-09b": c09b, "p038-10": c10, "p038-10x": c10x,
}
