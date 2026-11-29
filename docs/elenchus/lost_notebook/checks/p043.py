"""Exact checks for lost notebook page 43 (image lost_nb_p-079.jpg). x of the manuscript is q here.
Parametric identities are checked at every parameter set in PARAMS; the callable returns the
first failing pair, or the pair at the first parameter set if all agree.
p043-01 involves a primitive cube root of unity omega: series with coefficients in Z[omega] are
kept as pairs (A, B) meaning A + B*omega, with omega^2 = -1 - omega; an identity holds iff the
A parts and the B parts agree separately."""
from fractions import Fraction as F
from qcheck import PS, q, qpoch, agree

x = q
PARAMS = [(F(2), F(3), F(5)), (F(-3), F(5), F(-2)), (F(4), F(-2), F(3))]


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


class W:
    """A + B*omega with A, B power series."""
    def __init__(self, A, B=0):
        self.A, self.B = PS._lift(A), PS._lift(B)

    def __mul__(self, o):
        o = o if isinstance(o, W) else W(o)
        return W(self.A*o.A - self.B*o.B, self.A*o.B + self.B*o.A - self.B*o.B)

    def __add__(self, o):
        o = o if isinstance(o, W) else W(o)
        return W(self.A + o.A, self.B + o.B)


def c01():
    def poch(n):                      # (x*omega; x)_n
        r = W(1)
        for k in range(1, n + 1):
            r = r * W(1, -x**k)
        return r
    wpow = [W(1), W(0, 1), W(-1, -1)]  # omega^0, omega^1, omega^2
    lhs = W(0)
    for n in range(11):               # n(n+1)/2 >= 60 from n = 11
        lhs = lhs + wpow[n % 3] * poch(n) * ((-1)**n * x**(n*(n+1)//2) / qpoch(x**3, n, x**3))
    rhs = poch(60) * qpoch(x**2, None, x**3)
    if agree(lhs.A, rhs.A) < PS.N:
        return lhs.A, rhs.A
    return lhs.B, rhs.B               # omega-part (non-trivial: -x - x^2 - ...)


def c02(a, b, c):
    cf = PS([1])
    for k in range(60, 0, -1):
        cf = 1 + (a*x**k if k % 2 else a*(x**k - x**(k//2))) / cf
    return sum((-a)**n * x**(n*(n+1)//2) for n in range(11)), 1/cf


def c03(a, b, c):
    cf = PS([1])
    for k in range(60, 0, -1):
        cf = 1 + (a*x**k if k % 2 else a*x**k + x**(k//2)) / cf
    return qpoch(-a*x*x, None, x*x) / qpoch(-a*x, None, x*x), 1/cf


def c04(a, b, c):
    cf = PS([1])
    for k in range(124, 0, -1):
        j = (k - 1)//2
        cf = 1 + ((a*x**j + c*x**(2*j)) if k % 2 else (b*x**(j+1) + c*x**(2*j+1))) / cf
    v = PS([1])
    for k in range(62, 0, -1):
        v = 1 + x**k*(a+b) + (c*x**k - a*b*x**(2*k+1)) / v
    return cf, 1 + a + (c - a*b*x) / v


CHECKS = {
    "p043-01": c01,
    "p043-02": multi(c02),
    "p043-03": multi(c03),
    "p043-04": multi(c04),
}
