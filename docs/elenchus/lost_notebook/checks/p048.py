"""Exact checks for lost notebook page 48 (image lost_nb_p-084.jpg).

Second half of the page: x of the manuscript is q.
First half: x is the zero of 1 - ax/(1 - ax^2/(1 - ax^3/(1 - ...))) expanded in powers of 1/a.
There the series variable q stands for 1/a, so that x = q - q^2 + 2q^3 - ... is a power series
in q; ax^k = x^k/q has order k-1 and the continued fraction is a well-defined formal series.
The manuscript gives ten coefficients, so those checks compare truncations (stated in each)."""
from fractions import Fraction as F
from qcheck import PS, q, qpoch, agree

x = q


def trunc(s, n):
    """keep the coefficients of q^0 .. q^(n-1)"""
    return PS(s.c[:n])


def sqrt1(t):
    s = [F(1)] + [F(0)] * (PS.N - 1)
    for n in range(1, PS.N):
        s[n] = (t.c[n] - sum(s[k] * s[n-k] for k in range(1, n))) / 2
    return PS(s)


_ZC = {}


def zero_series(n):
    """x(a) with 1 - ax/(1 - ax^2/(1 - ...)) = 0, as a series in q = 1/a, exact up to q^(n-1).
    Write x = q X; the equation is X = 1 - q X^2/(1 - q^2 X^3/(1 - ...)); iterate from X = 1
    (each pass fixes at least one more coefficient)."""
    if n in _ZC:
        return _ZC[n]
    X = PS([1])
    for _ in range(n + 1):
        v = PS([1])
        for j in range(n + 1, 1, -1):
            v = 1 - q**(j-1) * trunc(X**j, n) / v
        X = trunc(v, n)
    _ZC[n] = trunc(q * X, n)
    return _ZC[n]


def root():
    return sqrt1((1 + q) * (1 + 5*q))        # sqrt((a+1)(a+5))/a


def main_term():
    return 2*q / (1 - q + root())            # 2/(a-1+sqrt((a+1)(a+5)))


WRITTEN_X = [0, 1, -1, 2, -6, 21, -79, 311, -1266, 5289, -22553]
WRITTEN_MAIN = [0, 1, -1, 2, -6, 21, -79, 311, -1265, 5275, -22431]


def c06():
    r = (1 + 3*q - root()) / (1 - q + root())
    nested = 2*q / ((1 - q + root()) + 2*q*r**3)   # 1/((a-1+sqrt)/2 + r^3)
    return zero_series(14), trunc(nested, 14)


def E(m):
    return qpoch(x**m, None, x**m)


def f(a, b):
    """Ramanujan's f(-x^a, -x^b) = sum_n (-1)^n x^(a n(n+1)/2 + b n(n-1)/2)."""
    return sum((-1)**n * x**(a*n*(n+1)//2 + b*n*(n-1)//2) for n in range(-12, 13)
               if a*n*(n+1)//2 + b*n*(n-1)//2 < 60)


u = lambda: sum(x**(n*n) / qpoch(x, n) for n in range(8))
v = lambda: sum(x**(n*n+n) / qpoch(x, n) for n in range(8))


def theta5(c, sign):
    """sum_n sign(n) (10n+c) x^(n(5n+c)/2)"""
    return sum(sign(n) * (10*n + c) * x**(n*(5*n+c)//2) for n in range(-6, 7) if n*(5*n+c)//2 < 60)


def plain5(c):
    return sum(x**(n*(5*n+c)//2) for n in range(-6, 7) if n*(5*n+c)//2 < 60)


alt = lambda n: (-1)**n
one = lambda n: 1


def L(res, sgn):
    """sum over n = res mod 5 of x^n/(1 + sgn x^n) minus the same over n = -res mod 5."""
    s = PS([0])
    for n in range(1, 60):
        if n % 5 == res:
            s = s + x**n / (1 + sgn * x**n)
        if n % 5 == 5 - res:
            s = s - x**n / (1 + sgn * x**n)
    return s


def side18(a):
    pw = lambda n: a**(n//2) if n % 2 == 0 else a**(-(n+1)//2)   # 1, 1/a, a, 1/a^2, a^2, ...
    N = sum((-1)**n * (2*n+1) * pw(n) * x**(n*(n+1)//2) for n in range(11))
    Dn = sum(pw(n) * x**(n*(n+1)//2) for n in range(11))
    R = 1 - 4 * sum((x**k / (a + x**k) if k % 4 == 1 else -x**k / (1/a + x**k)) for k in range(1, 60, 2))
    return N / Dn, R


def c18():
    l, r = side18(F(-3))
    if agree(l, r) < PS.N:
        return l, r
    return side18(F(2))


CHECKS = {
    "p048-03": lambda: (zero_series(8), trunc(main_term(), 8)),
    "p048-04": lambda: (PS(WRITTEN_X), zero_series(11)),
    "p048-05": lambda: (PS(WRITTEN_MAIN), trunc(main_term(), 11)),
    "p048-06": c06,
    "p048-08": lambda: (E(2) * u(), f(13, 17) + x * f(7, 23)),
    "p048-09": lambda: (E(2) * v(), f(11, 19) + x**3 * f(1, 29)),
    "p048-10": lambda: (theta5(3, alt), E(5)**3 * (3*u()**2 / v()**2 + x * v()**3 / u()**3)),
    "p048-11": lambda: (theta5(1, alt), E(5)**3 * (u()**3 / v()**3 - 3*x * v()**2 / u()**2)),
    "p048-12": lambda: (theta5(3, alt) * theta5(1, alt), 3*E(1)**6 + 25*x*E(5)**6),
    "p048-13": lambda: (u()**3 / v()**2 * E(5)**2, 1 + 3*L(1, -1) + L(2, -1)),
    "p048-14": lambda: (x * v()**3 / u()**2 * E(5)**2, L(1, -1) - 3*L(2, -1)),
    "p048-16": lambda: (theta5(1, one) / plain5(1), 1 - 10*L(2, 1)),
    "p048-17": lambda: (theta5(3, one) / plain5(3), 3 - 10*L(1, 1)),
    "p048-18": c18,
    "p048-19": lambda: (f(13, 17)**3 + x**3 * f(7, 23)**3, u().subs_pow(3) * E(6) * E(10)**3 / E(30)),
    "p048-20": lambda: (f(11, 19)**3 + x**9 * f(1, 29)**3, v().subs_pow(3) * E(6) * E(10)**3 / E(30)),
}
