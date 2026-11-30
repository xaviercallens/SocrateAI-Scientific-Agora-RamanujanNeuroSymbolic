"""Exact checks for lost-notebook manuscript page 035 (image lost_nb_p-071.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p035.md, with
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


def odd(n):
    return 1 - qp(2 * n + 1)


def c01():
    m2, D, xo = pl(-x * x, 2), pl(x), pl(x, 2)
    lhs = S(lambda n: qp(T(n)) * m2[n] / D[n] / xo[n + 1], 11)
    num = th(lambda n: ((-1) ** ((n + 1) // 2), n * (n + 1)), 0, 10)
    return lhs, num / phi(-1)


def c02():
    m2, D = pl(-x * x, 2), pl(x)
    lhs = S(lambda n: qp(2 * T(n)) * m2[n] / D[2 * n + 1], 8)
    return lhs, f(1, 5) / phi(-1, 2)


def c03():
    m2, D = pl(-x * x, 2), pl(x)
    return phi(-1, 2) / phi(-1), S(lambda n: qp(n * n) * m2[n] / D[2 * n + 1], 8)


def c04():
    m1, D, xo = pl(-x), pl(x), pl(x, 2)
    return psi(1, 2) / phi(-1), S(lambda n: qp(T(n)) * m1[n] ** 2 / D[n] / xo[n + 1], 11)


def c05():
    D = pl(x)
    return S(lambda n: (-1) ** n * qp(T(n)) / D[n] / odd(n), 11), f(3, 5)


def c06():
    D = pl(x)
    return S(lambda n: (-1) ** n * qp(T(n) + n + 1) / D[n] / odd(n), 11), x * f(1, 7)


def c07():
    D = pl(x * x, 2)
    return S(lambda n: (-1) ** n * qp(2 * T(n)) / D[n] / odd(n), 8), f(1, 3)


def c08():
    # second reader: (1+x)(1+x^3)... over (1-x)(1-x^3)(1-x^5)... and (1-x)(1-x^2)...
    mo, xo, D = pl(-x, 2), pl(x, 2), pl(x)
    lhs = S(lambda n: qp(T(n) + n + 1) * mo[n] / xo[n + 1] / D[n], 11)
    return lhs, x * f(1, 7, -1) / phi(-1)          # numerator as written: 1 - x - x^7 + x^10 + ...


def c09():
    mo, xo, D = pl(-x, 2), pl(x, 2), pl(x)
    lhs = S(lambda n: qp(T(n)) * mo[n] / xo[n + 1] / D[n], 11)
    return lhs, f(3, 5, -1) / phi(-1)              # numerator as written: 1 - x^3 - x^5 + x^14 + ...


def c08x():
    """Not on the page: the first reader's reading of p035-08, (-x;x)_n/((x;x)_n^2 (1-x^(2n+1))), has a false-theta numerator."""
    m1, D = pl(-x), pl(x)
    lhs = S(lambda n: qp(T(n) + n + 1) * m1[n] / D[n] ** 2 / odd(n), 11)
    num = th(lambda n: (1, n * (4 * n + 3)), 0, 9) - th(lambda n: (1, n * (4 * n - 3)), 1, 9)
    return lhs, x * num / phi(-1)


def c09x():
    """Not on the page: the first reader's reading of p035-09, (-x;x)_n/((x;x)_n^2 (1-x^(2n+1))), has a false-theta numerator."""
    m1, D = pl(-x), pl(x)
    lhs = S(lambda n: qp(T(n)) * m1[n] / D[n] ** 2 / odd(n), 11)
    num = th(lambda n: (1, n * (4 * n + 1)), 0, 9) - th(lambda n: (1, n * (4 * n - 1)), 1, 9)
    return lhs, num / phi(-1)


def c10():
    A, B, D = pl(-x * x, 4), pl(x * x, 4), pl(x * x, 2)
    lhs = S(lambda n: qp(2 * T(n)) * A[n] / B[n] / D[n] / odd(n), 8)
    # 1 + x - x^3 - x^6 - x^10 - x^15 + x^21 + x^28 + x^36 + x^45 - ...
    num = th(lambda n: ((-1) ** ((n + 2) // 4), T(n)), 0, 12)
    return num / phi(-1, 2), lhs


CHECKS = {
    "p035-01": c01, "p035-02": c02, "p035-03": c03, "p035-04": c04, "p035-05": c05,
    "p035-06": c06, "p035-07": c07, "p035-08": c08, "p035-09": c09, "p035-10": c10,
    "p035-08x": c08x, "p035-09x": c09x,
}
