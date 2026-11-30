"""Exact checks for lost notebook page 46 (image lost_nb_p-082.jpg). x of the manuscript is q here."""
from fractions import Fraction as F
from qcheck import PS, q, qpoch, agree

x = q


def kcf(k, al, be):
    """1/(1 + (k+x)/(1 + (k+x^2)/(1 + ...)))  against  1/(al + x/(al + be x + x^2/(al + be x^2 + ...))),
    al = (1+sqrt(1+4k))/2, be = al - 1 rational. The left fraction is limit-periodic: its tail is
    replaced by its constant limit al at depth 64 (a change of the tail at depth n moves the value
    by O(x^n) only)."""
    t = PS([al])
    for j in range(64, 0, -1):
        t = 1 + (k + x**j) / t
    v = PS([al]) + be * x**62
    for j in range(61, 0, -1):
        v = al + be * x**j + x**(j+1) / v
    return 1 / t, 1 / (al + x / v)


def c04():
    for k, al, be in ((F(6), F(3), F(2)), (F(3, 4), F(3, 2), F(1, 2)), (F(12), F(4), F(3))):
        l, r = kcf(k, al, be)
        if agree(l, r) < PS.N:
            return l, r
    return kcf(F(6), F(3), F(2))


def E(m):
    return qpoch(x**m, None, x**m)


def phi_neg(m):
    """phi(-x^m) = sum_{n in Z} (-1)^n x^(m n^2), from the theta series (not from the product)."""
    return sum((-1)**n * x**(m*n*n) for n in range(-8, 9) if m*n*n < 60)


def psi(m):
    """psi(x^m) = sum_{n>=0} x^(m n(n+1)/2), from the theta series."""
    return sum(x**(m*n*(n+1)//2) for n in range(12) if m*n*(n+1)//2 < 60)


def st():
    # second reader: s and t are built as the page defines them (theta series for phi, the products
    # (1+x^5)(1+x^10).../((1+x)(1+x^2)...) for t), so that p046-07..09 are not algebraic cancellations
    # between eta-quotients written by hand.
    s = phi_neg(1) / phi_neg(5)                       # phi(-x)/phi(-x^5)
    T = qpoch(-x**5, None, x**5) / qpoch(-x)         # t / x^(1/6)
    return s, T


def c07():
    s, T = st()
    return E(1) / E(5), s / T


def c08():
    s, T = st()
    return E(2) / E(10), s / T**2


def c09():
    s, T = st()
    return psi(1) / psi(5), s / T**3


def c10():
    # s = (1/2){sqrt(1+2 sqrt5 t^3+t^6) + sqrt(1-2 sqrt5 t^3+t^6)}  <=>  s^4 - s^2 (1+t^6) + 5 t^6 = 0, s(0) = 1
    s, T = st()
    v = x * T**6                                     # t^6
    return s**4 + 5*v, s*s*(1 + v)


CHECKS = {
    "p046-03": lambda: kcf(F(2), F(2), F(1)),
    "p046-04": c04,
    "p046-07": c07,
    "p046-08": c08,
    "p046-09": c09,
    "p046-10": c10,
}
