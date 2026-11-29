"""Exact truncated power series in q, for checking transcribed q-series identities.

Layer 0 (no model in the loop). Coefficients are exact rationals; every series is
truncated at q^(N-1), with N = PS.N (default 60, change with set_precision).

    from qcheck import PS, q, qpoch, set_precision, agree
    lhs = sum((-1)**n * q**(n*(n+1)) * qpoch(q, n, q**2) / qpoch(-q, 2*n+1) for n in range(8))
    rhs = sum((-1)**n * q**(n*(n+1)//2) for n in range(11))
    agree(lhs, rhs)   # number of leading coefficients that agree (PS.N if all do)

qpoch(a, n, base=q) is (a; base)_n = prod_{k<n} (1 - a*base^k); n=None means the
infinite product (base must have positive order). Fractional powers of q are not
supported: substitute q -> q^m on both sides first.
A finite agreement is evidence that a reading is right, never a proof of the identity.
"""
from fractions import Fraction


class PS:
    N = 60

    def __init__(self, coeffs):
        c = [Fraction(x) for x in list(coeffs)[: PS.N]]
        self.c = c + [Fraction(0)] * (PS.N - len(c))

    @staticmethod
    def _lift(x):
        return x if isinstance(x, PS) else PS([x])

    def order(self):
        for i, x in enumerate(self.c):
            if x:
                return i
        return PS.N

    def __add__(self, o):
        o = PS._lift(o)
        return PS([a + b for a, b in zip(self.c, o.c)])

    __radd__ = __add__

    def __neg__(self):
        return PS([-a for a in self.c])

    def __sub__(self, o):
        return self + (-PS._lift(o))

    def __rsub__(self, o):
        return PS._lift(o) - self

    def __mul__(self, o):
        o = PS._lift(o)
        out = [Fraction(0)] * PS.N
        for i, a in enumerate(self.c):
            if a:
                for j, b in enumerate(o.c[: PS.N - i]):
                    if b:
                        out[i + j] += a * b
        return PS(out)

    __rmul__ = __mul__

    def inv(self):
        if not self.c[0]:
            raise ZeroDivisionError("series has zero constant term")
        b = [Fraction(0)] * PS.N
        b[0] = 1 / self.c[0]
        for n in range(1, PS.N):
            b[n] = -sum(self.c[k] * b[n - k] for k in range(1, n + 1)) / self.c[0]
        return PS(b)

    def __truediv__(self, o):
        o = PS._lift(o)
        k = o.order()
        if k == 0:
            return self * o.inv()
        if k >= PS.N or self.order() < k:
            raise ZeroDivisionError("division would need negative powers of q")
        # exact to order N-k only: the top k coefficients of the result are not determined
        return PS(self.c[k:]) * PS(o.c[k:]).inv()

    def __rtruediv__(self, o):
        return PS._lift(o) / self

    def __pow__(self, n):
        if not isinstance(n, int):
            raise TypeError("integer powers only")
        if n < 0:
            return (self ** (-n)).inv()
        r, b = PS([1]), self
        while n:
            if n & 1:
                r = r * b
            b = b * b
            n >>= 1
        return r

    def subs_pow(self, m):
        """q -> q^m (m a positive integer)."""
        out = [Fraction(0)] * PS.N
        for i, a in enumerate(self.c):
            if i * m < PS.N:
                out[i * m] = a
        return PS(out)

    def ints(self, n=None):
        """Leading coefficients as integers (raises if one is not an integer)."""
        out = []
        for x in self.c[: n or PS.N]:
            if x.denominator != 1:
                raise ValueError("non-integer coefficient")
            out.append(int(x))
        return out

    def __eq__(self, o):
        return self.c == PS._lift(o).c

    def __repr__(self):
        return "PS(%s ...)" % ", ".join(str(x) for x in self.c[:12])


def set_precision(n):
    """Set the truncation order. Call before building any series; rebind q after."""
    PS.N = n
    global q
    q = PS([0, 1])
    return q


q = PS([0, 1])


def qpoch(a, n=None, base=None):
    """(a; base)_n. a and base are series (or numbers); base defaults to q."""
    a = PS._lift(a)
    base = PS([0, 1]) if base is None else PS._lift(base)
    if n is None:
        if base.order() == 0:
            raise ValueError("infinite product needs a base of positive order")
        n = PS.N // base.order() + 1
    r, p = PS([1]), a
    for _ in range(n):
        r = r * (1 - p)
        p = p * base
    return r


def agree(lhs, rhs):
    """Number of leading coefficients on which the two series agree."""
    lhs, rhs = PS._lift(lhs), PS._lift(rhs)
    for i, (a, b) in enumerate(zip(lhs.c, rhs.c)):
        if a != b:
            return i
    return PS.N
