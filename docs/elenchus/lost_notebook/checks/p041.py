"""Exact checks for lost notebook page 41 (image lost_nb_p-077.jpg). x of the manuscript is q here.
Parametric identities are checked at every parameter set in PARAMS; the callable returns the
first failing pair, or the pair at the first parameter set if all agree."""
from fractions import Fraction as F
from qcheck import PS, q, qpoch, agree

x = q
PARAMS = [(F(2), F(3), F(5)), (F(-3), F(5), F(-2)), (F(4), F(-2), F(3))]


def prod(f, lo, hi):
    r = PS([1])
    for k in range(lo, hi + 1):
        r = r * f(k)
    return r


def multi(f):
    def run():
        first = None
        for p in PARAMS:
            l, r = f(*p)
            if first is None:
                first = (l, r)
            if agree(l, r) < PS.N:
                return l, r
        return first
    return run


def phi(a, b):
    return sum(a**n * x**(n*(n+1)//2) / qpoch(b*x, n) for n in range(12))


def c01(a, b, c):
    r = 1 + sum(a**n * x**(n*(3*n-1)//2) * prod(lambda k: b + a*x**k, 1, n-1) * (1 + a*x**(2*n))
                / qpoch(b*x, n) for n in range(1, 8))
    return phi(a, b), r


def c02(a, b, c):
    r = sum(a**n * x**(n*(3*n+1)//2) * prod(lambda k: b + a*x**k, 1, n) * (1 + a*x**(2*n+1))
            / qpoch(b*x, n) for n in range(8))
    return phi(a, b), r


def c03(a, b, c):
    return phi(a, b), (b + a*x) * phi(a*x, b) + 1 - b


def lhs_rr(a, shift):
    return qpoch(a*x) * sum(a**n * x**(n*n + shift*n) / qpoch(x, n) for n in range(9))


def c04(a, b, c):
    r = 1 + sum((-1)**n * a**(2*n) * x**(n*(5*n-1)//2) * qpoch(a*x, n-1) * (1 - a*x**(2*n))
                / qpoch(x, n) for n in range(1, 7))
    return lhs_rr(a, 0), r


def c05(a, b, c):
    r = sum((-1)**n * a**(2*n) * x**(n*(5*n+1)//2) * qpoch(a*x, n) * (1 - a*a*x**(4*n+2))
            / qpoch(x, n) for n in range(7))
    return lhs_rr(a, 0), r


def c06(a, b, c):
    r = sum((-1)**n * a**(2*n) * x**(n*(5*n+3)//2) * qpoch(a*x, n) * (1 - a*x**(2*n+1))
            / qpoch(x, n) for n in range(7))
    return lhs_rr(a, 1), r


def G(a, lam, b):
    return sum(x**(n*(n+1)//2) * prod(lambda k: a + lam*x**k, 0, n-1) / (qpoch(x, n) * qpoch(-b*x, n))
               for n in range(12))


def c07(a, b, lam):
    cf = PS([1])
    for k in range(70, 0, -1):   # partial numerators: a x^j + lam x^(2j-1), b x^j + lam x^(2j)
        num = (a*x**((k+1)//2) if k % 2 else b*x**(k//2)) + lam*x**k
        cf = 1 + num/cf
    return G(a*x, lam*x, b) / G(a, lam, b), 1/cf


def psi(m=1):
    return sum(x**(m*n*(n+1)//2) for n in range(60) if m*n*(n+1)//2 < 60)


def two_sided(f, sign=lambda n: 1):
    return sum(sign(n) * x**f(n) for n in range(-12, 13) if f(n) < 60)


def S(shift, den):
    return sum((-1)**n * x**(n*n + shift*n) * qpoch(x, n, x**2) / den(n) for n in range(9))


d4 = lambda n: qpoch(x**4, n, x**4)
d22 = lambda n: qpoch(x**2, n, x**2)**2
d2 = lambda n: qpoch(x**2, n, x**2)


def c13():
    # 1 - x + x^2 - x^5 + x^7 - ... : exponent n(3n+1)/2 with sign + (n>=0), exponent n(3n-1)/2 with sign - (n>=1)
    lhs = (sum(x**(n*(3*n+1)//2) for n in range(7)) - sum(x**(n*(3*n-1)//2) for n in range(1, 7))) * qpoch(-x, None, x**2)
    rhs = 1 + sum(2*x**(n*(n+2)) / (qpoch(x**2, n-1, x**2) * (1 - x**(4*n))) for n in range(1, 8))
    return lhs, rhs


def c16(a, b, c):
    l = sum(a**n * q**(n*(n+1)//2) / qpoch(-a*q**2, n, q**2) for n in range(12))
    r = sum(a**(3*n) * q**(5*n*n+n) * qpoch(q, n, q**2) / qpoch(-a*q**2, n, q**2) * (1 + a*q**(4*n+1))
            for n in range(5))
    return l, r


CHECKS = {
    "p041-01": multi(c01),
    "p041-02": multi(c02),
    "p041-03": multi(c03),
    "p041-04": multi(c04),
    "p041-05": multi(c05),
    "p041-06": multi(c06),
    "p041-07": multi(c07),
    "p041-08": lambda: (two_sided(lambda n: 3*n*n) / psi(), S(0, d4)),
    "p041-09": lambda: (two_sided(lambda n: n*(3*n+2)) / psi(), S(2, d4)),
    "p041-10": lambda: (1 / psi(), S(0, d22)),
    "p041-11": lambda: (two_sided(lambda n: n*(3*n+2), lambda n: (-1)**((abs(n) if n >= 0 else -n-1))) / psi(), S(2, d22)),
    "p041-12": c13,
    "p041-13": lambda: (psi(4) / two_sided(lambda n: n*(4*n+3)), S(0, d2)),
    "p041-14": lambda: (psi(4) / two_sided(lambda n: n*(4*n+1)), S(2, d2)),
    "p041-15": multi(c16),
}
