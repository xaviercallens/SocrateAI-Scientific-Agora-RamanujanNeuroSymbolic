"""Exact checks for lost-notebook manuscript page 037 (image lost_nb_p-073.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p037.md, with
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


def pent(a=1, m=1):
    """1 - a^2 x^m + a^3 x^(2m) - a^5 x^(5m) + a^6 x^(7m) - ...  (a^(3n) x^(m n(3n+1)/2) - a^(3n-1) x^(m n(3n-1)/2))."""
    return (th(lambda n: (a ** (3 * n), m * n * (3 * n + 1) // 2), 0, 9)
            - th(lambda n: (a ** (3 * n - 1), m * n * (3 * n - 1) // 2), 1, 9))


def t7(a):
    """1 - a x + a^3 x^5 - a^4 x^8 + a^6 x^16 - ..."""
    return (th(lambda n: (a ** (3 * n), n * (3 * n + 2)), 0, 6)
            - th(lambda n: (a ** (3 * n + 1), (n + 1) * (3 * n + 1)), 0, 6))


def c01(a):
    def run():
        A = pl(-a * x)
        return pent(a), S(lambda n: (-1) ** n * a ** (2 * n) * qp(T(n)) / A[n], 11)
    return run


def c02():
    m1 = pl(-x)
    return pent(), S(lambda n: (-1) ** n * qp(T(n)) / m1[n], 11)


def c03():
    m1 = pl(-x)
    return pent(), S(lambda n: qp(n * (2 * n + 1)) / m1[2 * n + 1], 7)


def c04():
    m1 = pl(-x)
    return pent(), 1 - S(lambda n: qp(n * (2 * n - 1)) / m1[2 * n], 7, 1)


def c05(a):
    def run():
        A, B = pl(-a * x), pl(-x / a)
        lhs = S(lambda n: qp(n) / A[n] / B[n], N)
        rhs = (1 + a) * pent(a) - a * th(lambda n: ((-1) ** n * a ** (2 * n), T(n)), 0, 11) / A[N] / B[N]
        return lhs, rhs
    return run


def c06(a, b):
    def run():
        A, B = pl(a * x), pl(b * x)
        return (S(lambda n: (a * b) ** n * qp(n * n) / A[n] / B[n], 8),
                1 + a * S(lambda n: b ** n * qp(n) / A[n], N, 1))
    return run


def c07(a):
    def run():
        Ao = pl(-a * x, 2)
        return t7(a), S(lambda n: (-1) ** n * a ** (2 * n) * qp(2 * T(n)) / Ao[n + 1], 8)
    return run


def c08(a):
    def run():
        Ao, Bo = pl(-a * x, 2), pl(-x / a, 2)
        lhs = S(lambda n: qp(2 * n - 1) / Ao[n] / Bo[n], 31, 1)
        rhs = a * t7(a) - a * th(lambda n: ((-1) ** n * a ** (2 * n), 2 * T(n)), 0, 8) / Ao[31] / Bo[31]
        return lhs, rhs
    return run


def c09():
    mo = pl(-x, 2)
    t = (th(lambda n: ((-1) ** n, 2 * n * (3 * n + 2)), 0, 6)
         + th(lambda n: ((-1) ** (n - 1), 2 * n * (3 * n - 2)), 1, 6))
    return t, S(lambda n: qp(n) / mo[n + 1], N)


CHECKS = {
    "p037-01": c01(A_VALUES[0]), "p037-01b": c01(A_VALUES[1]),
    "p037-02": c02, "p037-03": c03, "p037-04": c04,
    "p037-05": c05(A_VALUES[0]), "p037-05b": c05(A_VALUES[1]),
    "p037-06": c06(F(2), F(3, 5)), "p037-06b": c06(F(-2, 3), F(5, 2)),
    "p037-07": c07(A_VALUES[0]), "p037-07b": c07(A_VALUES[1]),
    "p037-08": c08(A_VALUES[0]), "p037-08b": c08(A_VALUES[1]),
    "p037-09": c09,
}
