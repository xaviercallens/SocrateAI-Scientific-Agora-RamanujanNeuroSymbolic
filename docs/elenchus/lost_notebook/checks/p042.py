"""Exact checks for lost notebook page 42 (image lost_nb_p-078.jpg). x of the manuscript is q here.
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


def G(a, b):
    return sum(a**n * x**(n*(n+1)//2) / (qpoch(x, n) * qpoch(-b*x, n)) for n in range(12))


def c02(a, b, c):
    return G(a, b) / G(a*x, b), 1 + a*x*G(b*x, a*x) / G(b, a*x)


def c03(a, b, c):
    return G(a, b) / G(a*x, b), 1 + a*x / (1 + b*x*G(a*x*x, b*x) / G(a*x, b*x))


def c04(a, b, c):
    cf = PS([1])
    for k in range(130, 0, -1):
        cf = 1 + (a*x**((k+1)//2) if k % 2 else b*x**(k//2)) / cf
    return G(a, b) / G(a*x, b), cf


def c05(a, b, c):
    # c_N = coefficient of lambda^N in 1/((a lambda;x)_inf (b lambda;x)_inf) = sum_{n+m=N} a^n b^m/((x)_n (x)_m)
    cN = lambda N: sum(a**n * b**(N-n) / (qpoch(x, n) * qpoch(x, N-n)) for n in range(N+1))
    return sum(cN(N) * x**(N*(N+1)//2) for N in range(12)), qpoch(-b*x) * G(a, b)


def c06(a, b, c):
    return G(a, b) / G(b, a), qpoch(-a*x) / qpoch(-b*x)


def rr(a):
    return sum(a**n * x**(n*n) / qpoch(x, n) for n in range(9))


def c07(a, b, c):
    r = qpoch(-a*x, None, x*x) * sum(a**n * x**(n*n+n) / (qpoch(x*x, n, x*x) * qpoch(-a*x, n, x*x)) for n in range(9))
    return rr(a), r


def c08(a, b, c):
    r = qpoch(-a*x*x, None, x*x) * sum(a**n * x**(n*n) / (qpoch(x*x, n, x*x) * qpoch(-a*x*x, n, x*x)) for n in range(9))
    return rr(a), r


def c09(a, b, c):
    r = qpoch(-a*x) * sum((-1)**n * (a*b)**n * x**(n*(3*n+1)//2) / (qpoch(x, n) * qpoch(-a*x, n) * qpoch(-b*x, n))
                          for n in range(8))
    return G(a, b), r


def c11(a, b, c):
    def lhs(n):
        v = a / PS([1])
        for k in range(n, 0, -1):
            v = a / (1 + b / (x**k + v))
        return 1 + v

    def rhs(n):
        v = a + b + x**n
        for k in range(n-1, 0, -1):
            v = a + b + x**k - a*b / v
        return 1 + a - a*b / v
    for n in (1, 2, 3, 5):
        l, r = lhs(n), rhs(n)
        if agree(l, r) < PS.N:
            return l, r
    return lhs(3), rhs(3)


def c12(a, b, c):
    l = sum(a**(2*n) * x**(4*n*n) / qpoch(x**4, n, x**4) for n in range(5))
    r = qpoch(a*x, None, x*x) * sum(a**n * x**(n*n) / (qpoch(x*x, n, x*x) * qpoch(a*x, n, x*x)) for n in range(9))
    return l, r


def l13(a, b, c):
    return qpoch(a*x) / qpoch(-b*x) * sum(x**(n*(n+1)//2) / qpoch(x, n) * prod(lambda k: b + a*x**k, 1, n)
                                           / qpoch(-c*x, n) for n in range(12))


def c13(a, b, c):
    r = sum((-1)**n * x**(n*(3*n+1)//2) * qpoch(a*x, n) / qpoch(x, n)
            * prod(lambda k: (b + a*x**k) * (c + a*x**k), 1, n) / (qpoch(-b*x, n) * qpoch(-c*x, n))
            * (1 - a*x**(2*n+1)) for n in range(8))
    return l13(a, b, c), r


def c14(a, b, c):
    r = qpoch(a*x) * sum(x**(n*(n+1)) * prod(lambda k: a - b*c*x**k, 0, n-1)
                         / (qpoch(x, n) * qpoch(-b*x, n) * qpoch(-c*x, n)) for n in range(8))
    return l13(a, b, c), r


CHECKS = {
    "p042-02": multi(c02),
    "p042-03": multi(c03),
    "p042-04": multi(c04),
    "p042-05": multi(c05),
    "p042-06": multi(c06),
    "p042-07": multi(c07),
    "p042-08": multi(c08),
    "p042-09": multi(c09),
    "p042-11": multi(c11),
    "p042-12": multi(c12),
    "p042-13": multi(c13),
    "p042-14": multi(c14),
}
