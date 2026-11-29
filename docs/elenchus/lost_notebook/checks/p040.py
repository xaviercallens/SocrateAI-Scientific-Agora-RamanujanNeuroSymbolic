"""Exact checks for lost-notebook manuscript page 040 (image lost_nb_p-076.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p040.md, with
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


AB = ((F(2), F(3, 5)), (F(-2, 3), F(5, 2)))


def br(a, b):
    """(1 + 1/a) {1 - (b/a) x/(1+bx) + (b/a)^2 x^3/((1+bx)(1+bx^2)) - ...}"""
    B = pl(-b * x)
    return (1 + 1 / a) * S(lambda n: (-b / a) ** n * qp(T(n)) / B[n], 11)


def c01(a, b):
    def run():
        A, B = pl(-a * x), pl(-b * x)
        lhs = S(lambda n: qp(n) / A[n] / B[n], N)
        rhs = br(a, b) - th(lambda n: ((-b / a) ** n, T(n)), 0, 11) / A[N] / B[N] / a
        return lhs, rhs
    return run


def c02(a, b):
    def run():
        rhs = (1 / b - 1 / a) * P(a / b * x) * P(b / a * x) * P(x) / P(-a * x) / P(-b * x)
        return br(b, a) - br(a, b), rhs
    return run


def c03(c, b, m):
    """Parameter a specialised to c*x^m (the identity is a power series in a, not in x)."""
    def run():
        a = c * qp(m)
        D, B = pl(x), pl(b * x)
        lhs = qpoch(a, N + 2) * S(lambda n: a ** n / D[n] / B[n], N)
        rhs = S(lambda n: (a * b) ** n * qp(n * n) / D[n] / B[n], 8)
        return lhs, rhs
    return run


def G(a, b):
    """G(a) = sum a^n x^(n^2) / ((x)_n (-bx)_n); a may be a series."""
    D, B = pl(x, 1, 10), pl(-b * x, 1, 10)
    a = PS._lift(a)
    return S(lambda n: a ** n * qp(n * n) / D[n] / B[n], 8)


def c04(a, b):
    def run():
        cf = PS([1])
        for k in range(40, 0, -1):
            cf = 1 + a * qp(2 * k + 1) / cf
            cf = 1 + (a * qp(2 * k) + b * qp(k)) / cf
        return 1 / (1 + a * x / cf), G(a * x, b) / G(a, b)
    return run


def c05(a, b):
    def run():
        cf = PS([1])
        for k in range(N + 1, 0, -1):
            cf = 1 + b * qp(k) + a * qp(k + 1) / cf
        return 1 / (1 + a * x / cf), G(a * x, b) / G(a, b)
    return run


def c08(a, b):
    def run():
        return G(a, b), (1 - b) * G(a * x, b) + (b + a * x) * G(a * x * x, b)
    return run


CHECKS = {
    "p040-01": c01(*AB[0]), "p040-01b": c01(*AB[1]),
    "p040-02": c02(*AB[0]), "p040-02b": c02(*AB[1]),
    "p040-03": c03(F(2), F(3, 5), 1), "p040-03b": c03(F(-2, 3), F(5, 2), 2),
    "p040-04": c04(*AB[0]), "p040-04b": c04(*AB[1]),
    "p040-05": c05(*AB[0]), "p040-05b": c05(*AB[1]),
    "p040-08": c08(*AB[0]), "p040-08b": c08(*AB[1]),
}
