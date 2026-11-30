"""Exact checks for lost-notebook manuscript page 051 (image lost_nb_p-087.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
q is Ramanujan's x. Every series is built from the general term stated under "Reading:" in
pages/p051.md, with enough terms that truncation at q^60 is exact. Free parameters are set to rational
values; identities in fractional powers of x are checked after x -> x^M; integrals are checked in
differentiated form (x d/dx of both sides) where that is an exact reformulation.
Ids ending in a letter that are not in the ledger are alternative (not-as-written) forms quoted in notes.
A finite agreement is evidence for the reading, not a proof.
"""
from fractions import Fraction as F
from math import gcd
from qcheck import PS, q, qpoch, agree

N = 60


def qp(e):
    """q^e (zero if e >= N)."""
    return PS([0] * e + [1]) if 0 <= e < N else PS([0])


def rf(a, b, sa=1, sb=1):
    """Ramanujan's f(sa*q^a, sb*q^b) = sum_n (sa q^a)^(n(n+1)/2) (sb q^b)^(n(n-1)/2), a, b >= 0, a+b > 0."""
    c = [F(0)] * N
    for n in range(-130, 131):
        e = a * n * (n + 1) // 2 + b * n * (n - 1) // 2
        if 0 <= e < N:
            c[e] += F(sa) ** (n * (n + 1) // 2) * F(sb) ** (n * (n - 1) // 2)
    return PS(c)


def R(a, b):
    """f(-q^a, -q^b)."""
    return rf(a, b, -1, -1)


def fm(m=1):
    """f(-q^m) = (q^m; q^m)_infinity."""
    return rf(m, 2 * m, -1, -1)


def phi(m=1, s=1):
    """phi(s q^m) = sum_n s^n q^(m n^2)."""
    return rf(m, m, s, s)


def psi(m=1):
    """psi(q^m) = sum_{n>=0} q^(m n(n+1)/2)."""
    return rf(m, 3 * m)


def eis(k, coef, m=1):
    """1 + coef * sum_{n>=1} n^k q^(mn)/(1-q^(mn))."""
    c = [F(0)] * N
    c[0] = F(1)
    for n in range(1, N):
        for j in range(1, N):
            if m * n * j < N:
                c[m * n * j] += F(coef) * n ** k
    return PS(c)


def nroot(s, n):
    """n-th root (constant term 1) of a series with constant term 1, exact, coefficient by coefficient."""
    assert s.c[0] == 1
    r = PS([1])
    for _ in range(7):                      # Newton, doubles the number of exact coefficients
        r = ((n - 1) * r + s / r ** (n - 1)) * F(1, n)
    return r


def deriv(s):
    """x d/dx."""
    return PS([i * x for i, x in enumerate(s.c)])


def rrcf(m=1, K=60):
    """1/(1 + q^m/(1 + q^2m/(1 + ...))) evaluated literally as a continued fraction."""
    t = PS([1])
    for k in range(K, 0, -1):
        t = 1 + qp(m * k) / t
    return 1 / t


class LP:
    """Laurent polynomial in two symbols u, v: {(a, b): coefficient}."""

    def __init__(self, d=None):
        self.d = {k: F(c) for k, c in (d or {}).items() if c}

    @staticmethod
    def lift(x):
        return x if isinstance(x, LP) else LP({(0, 0): x})

    def __add__(self, o):
        o = LP.lift(o)
        d = dict(self.d)
        for k, c in o.d.items():
            d[k] = d.get(k, 0) + c
        return LP(d)

    __radd__ = __add__

    def __neg__(self):
        return LP({k: -c for k, c in self.d.items()})

    def __sub__(self, o):
        return self + (-LP.lift(o))

    def __rsub__(self, o):
        return LP.lift(o) - self

    def __mul__(self, o):
        o = LP.lift(o)
        d = {}
        for (a, b), c in self.d.items():
            for (a2, b2), c2 in o.d.items():
                k = (a + a2, b + b2)
                d[k] = d.get(k, 0) + c * c2
        return LP(d)

    __rmul__ = __mul__

    def __pow__(self, n):
        if n < 0:
            assert len(self.d) == 1      # only monomials are inverted
            ((a, b), c), = self.d.items()
            return LP({(-a * -n, -b * -n): 1 / c ** -n})
        r = LP({(0, 0): 1})
        for _ in range(n):
            r = r * self
        return r


SU, SV = LP({(1, 0): 1}), LP({(0, 1): 1})


def lp_eval(sides, U, V, eu, ev):
    """Evaluate Laurent polynomials at u = x^eu * U(x), v = x^ev * V(x) (U, V series with constant term 1,
    eu, ev rational). Substitutes x -> q^M to make every exponent an integer and multiplies every side by the
    same power of q so that no negative power remains. Returns the list of series."""
    eu, ev = F(eu), F(ev)
    exps = [a * eu + b * ev for s in sides for (a, b) in s.d]
    lo = min(exps)
    M = 1
    for e in exps:
        M = M * (e - lo).denominator // gcd(M, (e - lo).denominator)
    Um, Vm = U.subs_pow(M), V.subs_pow(M)
    Ui, Vi = 1 / Um, 1 / Vm
    out = []
    for s in sides:
        tot = PS([0])
        for (a, b), c in s.d.items():
            e = int((a * eu + b * ev - lo) * M)
            if e < N:
                tot = tot + c * qp(e) * (Um ** a if a >= 0 else Ui ** -a) * (Vm ** b if b >= 0 else Vi ** -b)
        out.append(tot)
    return out


class Q5:
    """Series with coefficients in Q(sqrt5): r + s*sqrt5, r and s rational series."""

    def __init__(self, r, s=0):
        self.r, self.s = PS._lift(r), PS._lift(s)

    @staticmethod
    def lift(x):
        return x if isinstance(x, Q5) else Q5(x)

    def __add__(self, o):
        o = Q5.lift(o)
        return Q5(self.r + o.r, self.s + o.s)

    __radd__ = __add__

    def __sub__(self, o):
        o = Q5.lift(o)
        return Q5(self.r - o.r, self.s - o.s)

    def __mul__(self, o):
        o = Q5.lift(o)
        return Q5(self.r * o.r + 5 * self.s * o.s, self.r * o.s + self.s * o.r)

    __rmul__ = __mul__


def also(primary, *others):
    """Run the primary check and return its pair; the other checks (other parameter values, the other
    component of an identity over Q(sqrt5), ...) must agree on all N coefficients or the check fails."""
    pair = primary()
    for o in others:
        lo, ro = o()
        assert agree(lo, ro) == N, "secondary check disagrees"
    return pair


def c02():
    # x d/dx of both sides. With W = (1-11v-v^2)/(1+v-v^2) and tan(phi/2) = sqrt(W/5):
    # d(rhs) = -(1/5) * 5 dW / sqrt(W (5(5+W)^2 - 36 W)); the radicand is 144 at x = 0. Both sides vanish at x = 0.
    v = q * fm(1) ** 3 * fm(15) ** 3 / (fm(3) ** 3 * fm(5) ** 3)
    W = (1 - 11 * v - v * v) / (1 + v - v * v)
    rad = W * (5 * (5 + W) ** 2 - 36 * W) * F(1, 144)
    return q * fm(1) * fm(3) * fm(5) * fm(15), -1 * deriv(W) / (12 * nroot(rad, 2))


def _QR():
    return eis(3, 240), eis(5, -504)


def c09(literal=False):
    # x d/dx log((Q^(3/2) - R)/(Q^(3/2) + R)) = sqrt(Q)  [integrand sqrt(Q) dx/x, check p051-09b];
    # literal=True: integrand sqrt(Q) dx as in the ink, i.e. x d/dx of the right side is x sqrt(Q).  Q^(3/2) - R = 864 x + ... : divide the x out first.
    Q, Rr = _QR()
    sq = nroot(Q, 2)
    D = Q * sq - Rr
    E = PS(D.c[1:] + [0])            # D/x; its last coefficient is unknown, so compare after multiplying back by x
    S = Q * sq + Rr
    # x D'/D = 1 + x E'/E ; multiply the identity by x*E*S (which kills the unknown top coefficient)
    lhs = q * (E * S + deriv(E) * S - E * deriv(S))
    return lhs, (q if literal else 1) * q * sq * E * S


def c10():
    # z = R^2/Q^3:  x z'/z = -(Q^3 - R^2)/(QR)
    Q, Rr = _QR()
    return 2 * deriv(Rr) / Rr - 3 * deriv(Q) / Q, -1 * (Q ** 3 - Rr ** 2) / (Q * Rr)


def _abc():
    return fm(1) ** 15 / fm(5) ** 3, q * fm(1) ** 9 * fm(5) ** 3, qp(2) * fm(1) ** 3 * fm(5) ** 9


def _S():
    t = q * fm(5) ** 6 / fm(1) ** 6
    return nroot(1 + 22 * t + 125 * t * t, 2)


def c11():
    a, b, c = _abc()
    return eis(5, -504), (a - 500 * b - 15625 * c) * _S()


def c12():
    a, b, c = _abc()
    return eis(5, -504, 5), (a + 4 * b - c) * _S()


def _ABC2():
    return fm(1) ** 10 / fm(5) ** 2, q * fm(1) ** 4 * fm(5) ** 4, qp(2) * fm(5) ** 10 / fm(1) ** 2


def c14():
    # squared: A^2 + 94AB + 625B^2 = 720 {...}^2  (both sides have positive constant term, so the roots agree)
    A, B = eis(3, 240), eis(3, 240, 5)
    a, b, c = _ABC2()
    return A * A + 94 * A * B + 625 * B * B, 720 * (a + 26 * b + 125 * c) ** 2


def c16():
    # squared, with the radical completed as f^10(-x)/f^2(-x^5) + 22x f^4(-x)f^4(-x^5) + 125x^2 f^10(-x^5)/f^2(-x)
    A, B = eis(5, -504), eis(5, -504, 5)
    a, b, c = _ABC2()
    return 5 * (A + 125 * B) ** 2 - 126 ** 2 * A * B, 252 ** 2 * (a + 62 * b + 125 * c) ** 2 * (a + 22 * b + 125 * c)


CHECKS = {"p051-02": c02, "p051-09": lambda: c09(True), "p051-09b": c09, "p051-10": c10, "p051-11": c11,
          "p051-12": c12, "p051-14": c14,
          "p051-16b": c16}      # 16b: radical completed by the reader, not in the ink (ledger: NOT_CHECKED)
