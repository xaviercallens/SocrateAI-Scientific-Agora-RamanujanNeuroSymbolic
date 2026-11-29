"""Exact checks for lost notebook page 45 (image lost_nb_p-081.jpg). x of the manuscript is q here.
omega is a primitive cube root of unity: series with coefficients in Q[omega] are kept as pairs
(A, B) meaning A + B*omega, with omega^2 = -1 - omega; an identity holds iff the A parts and the
B parts agree separately. Each check returns the first part that disagrees, or a non-trivial part."""
from fractions import Fraction as F
from qcheck import PS, q, qpoch, agree

x = q


class W:
    def __init__(self, A, B=0):
        self.A, self.B = PS._lift(A), PS._lift(B)

    @staticmethod
    def lift(o):
        return o if isinstance(o, W) else W(o)

    def __mul__(self, o):
        o = W.lift(o)
        return W(self.A*o.A - self.B*o.B, self.A*o.B + self.B*o.A - self.B*o.B)

    def __add__(self, o):
        o = W.lift(o)
        return W(self.A + o.A, self.B + o.B)

    def __neg__(self):
        return W(-self.A, -self.B)

    def __sub__(self, o):
        return self + (-W.lift(o))

    def inv(self):
        # 1/(A + B w) = (A + B w^2)/(A^2 - AB + B^2), and A + B w^2 = (A - B) - B w
        n = (self.A*self.A - self.A*self.B + self.B*self.B).inv()
        return W((self.A - self.B)*n, (-self.B)*n)


ONE, w, w2 = W(1), W(0, 1), W(-1, -1)


def approximant(n, a):
    """1/(1 - 1/(1+x - 1/(1+x^2 - ... - 1/(1+x^n + a))))."""
    t = W(1 + x**n) + a
    for k in range(n - 1, 0, -1):
        t = W(1 + x**k) - t.inv()
    return (ONE - t.inv()).inv()


def poch(z):
    """(z x; x)_infinity for z in Q[omega]."""
    r = ONE
    for k in range(1, 61):
        r = r * (ONE - z * W(x**k))
    return r


def pick(l, r, prefer_B=False):
    if agree(l.A, r.A) < PS.N:
        return l.A, r.A
    if agree(l.B, r.B) < PS.N:
        return l.B, r.B
    return (l.B, r.B) if prefer_B else (l.A, r.A)


def c01():
    # for n >= 60 the approximant no longer changes below x^60 (checked for n = 60, 61, 62 here)
    v = ONE
    for k in range(40, 0, -1):
        v = W(1 + x**k) - W(x**(2*k+1)) * v.inv()
    rhs = -(w * (ONE - W(x) * v.inv()).inv())
    for n in (60, 61, 62):
        l = approximant(n, w)
        if agree(l.A, rhs.A) < PS.N or agree(l.B, rhs.B) < PS.N:
            return pick(l, rhs)
    return pick(approximant(60, w), rhs, prefer_B=True)   # the series is purely "omega part"


def c08():
    prod3 = W(qpoch(x**2, None, x**3) / qpoch(x, None, x**3))
    wpow = lambda n: [ONE, w, w2][n % 3]
    first = None
    for a in (F(2), F(-3)):
        Om = (ONE - w2 * a) * (ONE - w * a).inv() * poch(w2) * poch(w).inv()
        for n in (60, 61, 62):
            l = approximant(n, W(a))
            r = -(w2 * (Om - wpow(n + 1)) * (Om - wpow(n - 1)).inv()) * prod3
            if first is None:
                first = (l, r)
            if agree(l.A, r.A) < PS.N or agree(l.B, r.B) < PS.N:
                return pick(l, r)
    return pick(*first)


CHECKS = {
    "p045-01": c01,
    "p045-08": c08,
}
