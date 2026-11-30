"""Exact checks for lost-notebook manuscript page 036 (image lost_nb_p-072.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p036.md, with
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


def rrcf():
    """1 + x/(1 + x^2/(1 + x^3/(1 + ...))), exact below x^N."""
    cf = PS([1])
    for k in range(N + 1, 0, -1):
        cf = 1 + qp(k) / cf
    return cf


def l_A():
    a2, a3 = pl(x ** 2, 5), pl(x ** 3, 5)
    return (S(lambda n: (-1) ** n * qp(n * (5 * n + 3) // 2) / a2[n + 1], 6),
            S(lambda n: (-1) ** (n - 1) * qp(n * (5 * n - 3) // 2) / a3[n], 6, 1))


def theta1(s):
    # s=+1: 1 + x^4 - x^11 - x^23 + x^37 + x^57 ... ; s=-1: 1 - x^4 + x^11 - x^23 + x^37 - x^57 ...
    es = [0]
    for n in range(1, 6):
        es += [n * (15 * n - 7) // 2, n * (15 * n + 7) // 2]
    c = [F(0)] * N
    for i, e in enumerate(es):
        if e < N:
            c[e] += ((-1) ** i) if s == -1 else ((-1) ** (i // 2))
    return PS(c)


def theta2(s):
    # s=+1: 1 + x - x^14 - x^17 + x^43 + x^48 ... ; s=-1: 1 - x + x^14 - x^17 + x^43 - x^48 ...
    es = [0]
    for n in range(1, 6):
        es += [n * (15 * n - 13) // 2, n * (15 * n + 13) // 2]
    c = [F(0)] * N
    for i, e in enumerate(es):
        if e < N:
            c[e] += ((-1) ** i) if s == -1 else ((-1) ** (i // 2))
    return PS(c)


def c01():
    u, v = l_A()
    return u - v, P(x ** 5, 5) / rrcf()


def c02():
    a1, a4 = pl(x, 5), pl(x ** 4, 5)
    lhs = (S(lambda n: (-1) ** n * qp(n * (5 * n - 1) // 2) / a1[n + 1], 6)
           + S(lambda n: (-1) ** n * qp(n * (5 * n + 1) // 2) / a4[n], 6, 1))
    return lhs, P(x ** 5, 5) * rrcf()


def pent3():
    """1 - x^3 + x^6 - x^15 + x^21 - ... (alternating signs along the pentagonal numbers times 3)."""
    return th(lambda n: (1, 3 * n * (3 * n + 1) // 2), 0, 6) - th(lambda n: (1, 3 * n * (3 * n - 1) // 2), 1, 6)


def c03():
    b = pl(-x * x, 3)
    lhs = S(lambda n: (-1) ** (n - 1) * qp(n * (3 * n - 1) // 2) / b[n], 8, 1)
    return lhs, (pent3() - phi(-1) / P(x ** 3, 6)) * F(1, 2)


def c04():
    b = pl(-x, 3)
    lhs = S(lambda n: (-1) ** n * qp(n * (3 * n + 1) // 2) / b[n + 1], 8)
    return lhs, (pent3() + phi(-1) / P(x ** 3, 6)) * F(1, 2)


def c05(a):
    def run():
        A1, A2 = pl(-a * x), pl(-a * x * x, 2)
        return (S(lambda n: (-a) ** n * qp(T(n)) / A1[n], 11),
                S(lambda n: (-a) ** n * qp(n) / A2[n], N))
    return run


def c06():
    b = pl(-x * x, 2)
    pent = th(lambda n: (1, n * (3 * n + 1) // 2), 0, 9) - th(lambda n: (1, n * (3 * n - 1) // 2), 1, 9)
    return S(lambda n: (-1) ** n * qp(n) / b[n], N), pent


def t_1_2_10_16():
    """1 + x^2 - x^10 - x^16 + x^32 + x^42 - ...: exponents 2n(3n-2), 2n(3n+2), sign (-1)^(n-1), (-1)^n."""
    return (th(lambda n: ((-1) ** n, 2 * n * (3 * n + 2)), 0, 6)
            + th(lambda n: ((-1) ** (n - 1), 2 * n * (3 * n - 2)), 1, 6))


def c07():
    xo = pl(x, 2)
    return S(lambda n: (-1) ** n * qp(n) / xo[n + 1], N), t_1_2_10_16()


def c09():
    c = pl(-x ** 3, 5)
    lhs = S(lambda n: (-1) ** (n - 1) * qp(n * (5 * n - 3) // 2) / c[n], 6, 1)
    rhs = (theta1(-1) + x * theta2(-1) - f(2, 8, -1) / P(-x)) * F(1, 2)
    return lhs, rhs


def c10():
    u, v = l_A()
    return v, (theta1(1) + x * theta2(1) - P(x ** 5, 5) / rrcf()) * F(1, 2)


def c11():
    u, v = l_A()
    return u, (theta1(1) + x * theta2(1) + P(x ** 5, 5) / rrcf()) * F(1, 2)


def c12x():
    """Not written on the page ('and so on'): the completion by analogy with p036-09."""
    c = pl(-x ** 2, 5)
    lhs = S(lambda n: (-1) ** n * qp(n * (5 * n + 3) // 2) / c[n + 1], 6)
    return lhs, (theta1(-1) + x * theta2(-1) + f(2, 8, -1) / P(-x)) * F(1, 2)


def c13(a):
    def run():
        B2, A1 = pl(a * a * x * x, 2, 10), pl(-a * x)
        lhs = S(lambda n: (-1) ** n * a ** (2 * n) * qp(n * n) / B2[n], 8)
        return lhs, 1 - a * S(lambda n: a ** n * qp(n) / A1[n], N, 1)
    return run


CHECKS = {
    "p036-01": c01, "p036-02": c02, "p036-03": c03, "p036-04": c04,
    "p036-05": c05(A_VALUES[0]), "p036-05b": c05(A_VALUES[1]),
    "p036-06": c06, "p036-07": c07, "p036-09": c09, "p036-10": c10, "p036-11": c11,
    "p036-12x": c12x,
    "p036-13": c13(A_VALUES[0]), "p036-13b": c13(A_VALUES[1]),
}
