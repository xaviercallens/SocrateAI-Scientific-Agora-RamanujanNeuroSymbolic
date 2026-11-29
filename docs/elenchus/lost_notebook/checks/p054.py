"""Exact checks for lost-notebook manuscript page 054 (image lost_nb_p-090.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
q is Ramanujan's x. Every series is built from the general term stated under "Reading:" in
pages/p054.md, with enough terms that truncation at q^60 is exact. Free parameters are set to rational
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


def c01():
    A, B = R(7, 8), q * R(2, 13)
    return A + B, R(2, 3) / R(1, 4) * fm(5)


def c02():
    # x -> x^3:  A - B = f(-x^2, -x^3) + x^2 f(-x^9, -x^36)
    A, B = R(21, 24), qp(3) * R(6, 39)
    return A - B, R(2, 3) + qp(2) * R(9, 36)


def c03():
    A, B = R(7, 8), q * R(2, 13)
    return A ** 3 + B ** 3, R(6, 9) / R(3, 12) * fm(5) ** 3


def c04():
    A, B = R(7, 8), q * R(2, 13)
    return (A - B) ** 3, R(2, 3) * R(1, 4) ** 3 / R(3, 12) + qp(2) * R(3, 12) ** 3


def c07():
    A, B = R(4, 11), q * R(1, 14)
    return A - B, R(1, 4) / R(2, 3) * fm(5)


def c08():
    # x -> x^3:  x (A + B) = -( f(-x, -x^4) - f(-x^18, -x^27) )
    A, B = R(12, 33), qp(3) * R(3, 42)
    return q * (A + B), -1 * (R(1, 4) - R(18, 27))


def c09():
    A, B = R(4, 11), q * R(1, 14)
    return A ** 3 - B ** 3, R(3, 12) / R(6, 9) * fm(5) ** 3


def c10():
    A, B = R(4, 11), q * R(1, 14)
    return -1 * q * (A + B) ** 3, R(1, 4) * R(2, 3) ** 3 / R(6, 9) - R(6, 9) ** 3


def gf(a, b):
    """f(a, b) for monomials a = (coef, exponent), b likewise (exponents >= 0, not both 0)."""
    return rf(a[1], b[1], a[0], b[0])


def mm(*ms):
    """Product of monomials given as ((coef, exp), power) pairs."""
    c, e = F(1), 0
    for (mc, me), p in ms:
        c, e = c * F(mc) ** p, e + me * p
    return (c, e)


def fneg(m, p=1):
    """f(-m^p) for a monomial m: (m^p; m^p)_infinity."""
    c, e = mm((m, p))
    return gf((-c, e), (-c * c, 2 * e)) if e > 0 else None


def series(m):
    return m[0] * qp(m[1])


def lhs_n(n, a, b):
    """f^n(al, be) + a f^n(al*d, be/d) + b f^n(al/d, be*d) + a^3 b f^n(al*d^2, be/d^2) + ... (n terms),
    al = a^((n+1)/2) b^((n-1)/2), be = a^((n-1)/2) b^((n+1)/2), d = ab, n odd."""
    h = (n - 1) // 2
    tot = PS([0])
    for k in range(-h, h + 1):
        al = mm((a, h + 1 + k), (b, h + k))
        be = mm((a, h - k), (b, h + 1 - k))
        co = mm((a, k * (k + 1) // 2), (b, k * (k - 1) // 2))
        tot = tot + series(co) * gf(al, be) ** n
    return tot


def c5(a, b):
    ab = mm((a, 1), (b, 1))
    return lhs_n(5, a, b), gf(a, b) * (fneg(ab) ** 5 / fneg(ab, 5) + 5 * series(ab) * fneg(ab, 5) ** 5 / fneg(ab))


def c7(a, b):
    ab = mm((a, 1), (b, 1))
    x = series(ab)
    return lhs_n(7, a, b), gf(a, b) * (fneg(ab) ** 7 / fneg(ab, 7) + 7 * x * fneg(ab) ** 3 * fneg(ab, 7) ** 3
                                      + 7 * x * x * fneg(ab, 7) ** 7 / fneg(ab))


def c3(a, b):
    # the n = 3 case with F(x) = psi^3(x)/psi(x^3) + 3x psi^3(x^3)/psi(x), x = ab (coefficient 1 monomials only)
    ab = mm((a, 1), (b, 1))
    assert ab[0] == 1
    e = ab[1]
    return lhs_n(3, a, b), gf(a, b) * (psi(e) ** 3 / psi(3 * e) + 3 * qp(e) * psi(3 * e) ** 3 / psi(e))


def c13():
    return nroot(fm(1) ** 9 / fm(3) ** 3 + 27 * q * fm(3) ** 9 / fm(1) ** 3, 3), \
        psi(1) ** 3 / psi(3) + 3 * q * psi(3) ** 3 / psi(1)


def c14(A, B):
    # n = 2 with a = A^2, b = B^2:  f^2(A^3 B, A B^3) + A^2 f^2(A^5 B^3, B/A) = f(A^2, B^2) phi(AB)
    al, be = mm((A, 3), (B, 1)), mm((A, 1), (B, 3))
    al2, be2 = mm((A, 5), (B, 3)), mm((B, 1), (A, -1))
    AB = mm((A, 1), (B, 1))
    return gf(al, be) ** 2 + series(mm((A, 2))) * gf(al2, be2) ** 2, \
        gf(mm((A, 2)), mm((B, 2))) * gf(AB, AB)


def c15(A, B):
    # n = 4 with a = A^2, b = B^2, x = ab: four terms k = -1, 0, 1, 2 and F = phi^3(x^2) + (2 sqrt x)^3 psi^3(x^4)
    tot = PS([0])
    for k in (-1, 0, 1, 2):
        al = mm((A, 5 + 2 * k), (B, 3 + 2 * k))
        be = mm((A, 3 - 2 * k), (B, 5 - 2 * k))
        co = mm((A, k * (k + 1)), (B, k * (k - 1)))
        tot = tot + series(co) * gf(al, be) ** 4
    AB = mm((A, 1), (B, 1))
    x2, x4 = mm((AB, 4)), mm((AB, 8))
    Fx = gf(x2, x2) ** 3 + 8 * series(mm((AB, 3))) * gf(x4, mm((x4, 3))) ** 3
    return tot, gf(mm((A, 2)), mm((B, 2))) * Fx


def c16():
    # x -> x^2:  f(x)/f(-x^4) = A + B, f(-x)/f(-x^4) = A - B  =>  A^2 - B^2 = f(x) f(-x) / f(-x^4)^2
    return rf(1, 2, 1, -1) * fm(1) / fm(4) ** 2, fm(2) ** 3 / fm(4) ** 3


def c18(n, a, b, a2, b2):
    """General statement at odd n: lhs_n(a, b)/f(a, b) is a function F of ab alone. Compared at two pairs
    with the same product ab = x^3 (so F is a series in q^3), after asserting the stated beginning
    F(x) = 1 + 2n x^((n-1)/2) + ..."""
    F1 = lhs_n(n, a, b) / gf(a, b)
    F2 = lhs_n(n, a2, b2) / gf(a2, b2)
    h = (n - 1) // 2
    assert F1.c[0] == 1 and F1.c[3 * h] == 2 * n and not any(F1.c[1: 3 * h])
    return F1, F2


def c19():
    return rf(7, 8) - q * rf(2, 13), qpoch(q, None, q * q) * R(4, 6)


def c20():
    return rf(4, 11) - q * rf(1, 14), qpoch(q, None, q * q) * R(2, 8)


def _P(n):
    return qpoch(q, n)


def _pr(minus=(), plus=(), mod=20):
    r = PS([1])
    for k in range(1, N):
        if k % mod in minus:
            r = r * (1 - qp(k))
        if k % mod in plus:
            r = r * (1 + qp(k))
    return r


def c21():
    return sum(qp(n * n) / _P(2 * n) for n in range(8)), 1 / (qpoch(q, None, q * q) * _pr((4, 16)))


def c22():
    return sum(qp(n * n + n) / _P(2 * n + 1) for n in range(8)), \
        1 / (qpoch(q, None, q * q) * _pr((2, 8, 12, 18), (3, 7, 13, 17)))


def c23():
    return sum(qp(n * n + n) / _P(2 * n) for n in range(8)), \
        1 / (qpoch(q, None, q * q) * _pr((4, 6, 14, 16), (1, 9, 11, 19)))


def c24():
    return sum(qp(n * n + 2 * n) / _P(2 * n + 1) for n in range(8)), 1 / (qpoch(q, None, q * q) * _pr((8, 12)))


def c25(a, n):
    """1 + ax/(1 + a^2x^4/(1 + a^2x^8/(1 + ... (n terms) = 1/(1 - ax/(1 + ax/(1 - ax^3/(1 + ax^3/(1 - ... (2n terms)."""
    a = F(a)
    t = PS([1])
    for k in range(n - 1, 0, -1):
        t = 1 + a * a * qp(4 * k) / t
    lhs = 1 + a * q / t
    t = PS([1])
    for j in range(n, 0, -1):
        t = 1 + a * qp(2 * j - 1) / t
        t = 1 - a * qp(2 * j - 1) / t
    return lhs, 1 / t


def c26():
    # Euler product => multiplicative coefficients a_n; compare with x f^3(-x) f^3(-x^7)
    def prime_power_coeffs(p, kmax):
        if p == 7:
            return [F(-7) ** k for k in range(kmax + 1)]              # 1/(1 + 7^(1-s))
        if p % 7 in (3, 5, 6):
            return [F(p) ** k if k % 2 == 0 else F(0) for k in range(kmax + 1)]   # 1/(1 - p^(2-2s))
        Uv = next((U, V) for U in range(1, 40) for V in range(1, 40) if 7 * U * U + V * V == 4 * p)
        cq = F(7 * Uv[0] ** 2 - Uv[1] ** 2, 4)                          # c_q = 7u^2 - v^2, q = 7u^2 + v^2
        out = [F(1), -2 * cq]                                           # 1/(1 + 2 c_q q^-s + q^(2-2s))
        for k in range(2, kmax + 1):
            out.append(-2 * cq * out[-1] - p * p * out[-2])
        return out
    a = [F(0)] * N
    a[1] = F(1)
    for n in range(2, N):
        m, val = n, F(1)
        p = 2
        while m > 1:
            if m % p == 0:
                k = 0
                while m % p == 0:
                    m //= p
                    k += 1
                val *= prime_power_coeffs(p, k)[k]
            p += 1
        a[n] = val
    return q * fm(1) ** 3 * fm(7) ** 3, PS(a)


m_ = lambda c, e: (F(c), e)
CHECKS = {
    "p054-01": c01, "p054-02": c02, "p054-03": c03, "p054-04": c04,
    "p054-07": c07, "p054-08": c08, "p054-09": c09, "p054-10": c10,
    # (a, b) = (x, x^2); also (2x/3, -x/2) and (-3x^2, x/5)
    "p054-11": lambda: also(lambda: c5(m_(1, 1), m_(1, 2)), lambda: c5(m_(F(2, 3), 1), m_(F(-1, 2), 1)),
                            lambda: c5(m_(-3, 2), m_(F(1, 5), 1))),
    "p054-12": lambda: also(lambda: c7(m_(1, 1), m_(1, 2)), lambda: c7(m_(F(2, 3), 1), m_(F(-1, 2), 1))),
    # the two sides of the displayed equality; also the n = 3 theorem with this F at (a, b) = (x, x^2)
    "p054-13": lambda: also(c13, lambda: c3(m_(1, 1), m_(1, 2))),
    # a = A^2, b = B^2 with (A, B) = (1, x); also (1/2, 3x)
    "p054-14": lambda: also(lambda: c14(m_(1, 0), m_(1, 1)), lambda: c14(m_(F(1, 2), 0), m_(3, 1))),
    "p054-15": lambda: also(lambda: c15(m_(1, 0), m_(1, 1)), lambda: c15(m_(F(1, 2), 0), m_(3, 1))),
    "p054-16": c16,
    # n = 3 (primary, non-trivial series), n = 9 and n = 11: F depends on ab only, and F = 1 + 2n x^((n-1)/2) + ...
    "p054-17": lambda: also(lambda: c18(3, m_(1, 1), m_(1, 2), m_(5, 0), m_(F(1, 5), 3)),
                            lambda: c18(9, m_(1, 1), m_(1, 2), m_(2, 2), m_(F(1, 2), 1)),
                            lambda: c18(11, m_(1, 1), m_(1, 2), m_(F(-1, 3), 3), m_(-3, 0))),
    "p054-18": c19, "p054-19": c20, "p054-20": c21, "p054-21": c22, "p054-22": c23, "p054-23": c24,
    # a = 1/2 with n = 4; also a = -2/3 with n = 7 and a = 3 with n = 2 (finite continued fractions, exact)
    "p054-24": lambda: also(lambda: c25(F(1, 2), 4), lambda: c25(F(-2, 3), 7), lambda: c25(3, 2)),
    "p054-25": c26,
}
