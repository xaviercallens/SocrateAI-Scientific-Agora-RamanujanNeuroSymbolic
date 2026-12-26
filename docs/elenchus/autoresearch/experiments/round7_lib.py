#!/usr/bin/env python3
"""Shared rigorous helpers for the round-7 experiments (H83 to H86).

Everything that counts as evidence is integer arithmetic. Real intervals are the class RI of round6_lib
(integer endpoints at scale 2^-128, outward rounding); round6_lib is imported, not modified.
Floating point appears only (1) inside round6_lib's logarithm as a starting guess that is then enclosed,
(2) to choose truncation orders and rational sample points (the bounds that follow are exact whatever the
choice), (3) to print decimals.

New here:
  sqrt_iv            square root of an RI by math.isqrt.
  CI                 rectangular complex interval (two RI).
  cexp               complex exponential: argument halving, Taylor polynomial of degree 30, squaring.
  TM                 Taylor model on a closed disk |h| <= r: a polynomial in h with CI coefficients and one
                     number err >= 0, meaning: there are complex numbers p_k in the coefficient boxes with
                     |f(c + h) - sum_k p_k h^k| <= err for every complex h with |h| <= r.
  prog_tm            Taylor model of S(s; q, b) = sum_{x >= 0} (q x + b)^-s by Euler-Maclaurin.
  zeros_by_rouche    0, 1 or None from one Taylor model.
  TriTheta           a(x) = sum over integers m, n of x^(m^2 + mn + n^2): exact coefficients r(k) and monotone
                     enclosures with a proved tail.

Analytic inputs (classical, not proved here):
  (C1) |exp(z) - sum_{j<=J} z^j/j!| <= 2 |z|^(J+1)/(J+1)! for complex |z| <= 1/2.
  (C2) |exp(w) - sum_{j<=K} w^j/j!| <= |w|^(K+1) exp(|w|)/(K+1)! for complex w.
  (C3) Euler-Maclaurin, for f(x) = (q x + b)^-s, Re s + 2M > 1, s != 1, integers q >= 1, b >= 1, N >= 1, M >= 1,
       n = q N + b, c_k = B_{2k}/(2k)!, P_j(s) = s (s+1) ... (s+j-1):
         sum_{x >= N} f(x) = n^(1-s)/(q (s-1)) + n^-s/2 + sum_{k=1}^M c_k q^(2k-1) P_{2k-1}(s) n^(-s-2k+1) + R,
         R = -(1/(2M)!) int_N^oo Bt_{2M}(x) f^(2M)(x) dx,  f^(2M)(x) = q^(2M) P_{2M}(s) (q x + b)^(-s-2M),
         |Bt_{2M}| <= |B_{2M}| (Lehmer), hence |R| <= |c_M| q^(2M-1) |P_{2M}(s)| n^(1 - Re s - 2M)/(Re s + 2M - 1).
       The identity holds first for Re s > 1 and then on Re s > 1 - 2M by analytic continuation.
  (C4) r(k) := #{(m, n): m^2 + mn + n^2 = k} <= 6 k for k >= 1. Elementary: m^2 + mn + n^2 = (m + n/2)^2 + 3 n^2/4,
       so |n| <= sqrt(4k/3) and each n gives at most 2 values of m: r(k) <= 2 (2 sqrt(4k/3) + 1) <= 6k for k >= 2;
       r(1) = 6. Hence for 0 < x < 1: sum_{k > K} r(k) x^k <= 6 sum_{k > K} k x^k = 6 x^(K+1) (K + 1 - K x)/(1 - x)^2.
  (C5) Rouche: if f is analytic on a neighbourhood of the closed disk and |f - g| < |g| on the circle, f and g have
       the same number of zeros in the open disk and f has none on the circle.
"""
from __future__ import annotations

import math
from fractions import Fraction

from round6_lib import ONE, P, RI, UNIT, ZERO, bern_c, exp_iv, logn

F = Fraction


# ------------------------------------------------------------------ real helpers
def sqrt_iv(x: RI) -> RI:
    """Enclosure of sqrt over an RI with x.lo >= 0."""
    assert x.lo >= 0
    lo = math.isqrt(x.lo << P)
    hi = math.isqrt(x.hi << P) + 1
    return RI(lo, hi)


def up(x: RI) -> RI:
    """Point interval at the upper end."""
    return RI(x.hi, x.hi)


def dn(x: RI) -> RI:
    return RI(x.lo, x.lo)


def frac_up(x: RI, digits: int = 40) -> Fraction:
    """A rational upper bound of x (exact: the endpoint itself)."""
    return Fraction(x.hi, ONE)


# ------------------------------------------------------------------ complex intervals
class CI:
    """Rectangle re + i im, re and im RI."""
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re = RI.of(re)
        self.im = RI.of(im)

    @staticmethod
    def of(z) -> "CI":
        if isinstance(z, CI):
            return z
        if isinstance(z, tuple):
            return CI(RI.of(z[0]), RI.of(z[1]))
        return CI(RI.of(z), ZERO)

    def __neg__(self):
        return CI(-self.re, -self.im)

    def __add__(self, o):
        o = CI.of(o)
        return CI(self.re + o.re, self.im + o.im)

    __radd__ = __add__

    def __sub__(self, o):
        o = CI.of(o)
        return CI(self.re - o.re, self.im - o.im)

    def __rsub__(self, o):
        return CI.of(o) - self

    def __mul__(self, o):
        if isinstance(o, (int, Fraction, RI)):
            return CI(self.re * o, self.im * o)
        return CI(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    __rmul__ = __mul__

    def half(self, m: int) -> "CI":
        """Division by 2^m."""
        d = 1 << m
        return CI(self.re / d, self.im / d)

    def norm2(self) -> RI:
        a = self.re.abs()
        b = self.im.abs()
        return a * a + b * b

    def abs_hi(self) -> RI:
        """Point interval: an upper bound of |z| over the rectangle."""
        return up(sqrt_iv(self.norm2()))

    def abs_lo(self) -> RI:
        """Point interval: a lower bound of |z| over the rectangle (may be 0)."""
        return dn(sqrt_iv(self.norm2()))

    def inv(self) -> "CI":
        n = self.norm2()
        assert n.lo > 0, "inverse of a complex interval containing 0"
        ni = n.inv()
        return CI(self.re * ni, -(self.im * ni))

    def mid(self) -> "CI":
        return CI(self.re.mid(), self.im.mid())

    def rad_hi(self) -> RI:
        """Upper bound of the distance from mid() to any point of the rectangle."""
        return (self - self.mid()).abs_hi()

    def overlaps(self, o: "CI") -> bool:
        return self.re.overlaps(o.re) and self.im.overlaps(o.im)

    def fl(self) -> list:
        return [self.re.fl(), self.im.fl()]

    def width(self) -> float:
        return max(self.re.width(), self.im.width())


CZERO = CI(ZERO, ZERO)
CONE = CI(UNIT, ZERO)


def cexp(z: CI) -> CI:
    """Enclosure of exp over the rectangle z, by (C1): exp(z) = (exp(z/2^m))^(2^m), |z/2^m| <= 1/4."""
    b = z.abs_hi().hi
    m = max(0, b.bit_length() - P + 2)            # b / 2^m < 2^(P-2), i.e. |z| / 2^m < 1/4
    w = z.half(m)
    assert w.abs_hi().hi <= ONE // 4 + 1
    s = CONE
    term = CONE
    for j in range(1, 31):
        term = term * w
        term = CI(term.re / j, term.im / j)
        s = s + term
    # remainder 2 (1/4)^31/31! < 2^-160: two units of the last place cover it
    s = CI(RI(s.re.lo - 2, s.re.hi + 2), RI(s.im.lo - 2, s.im.hi + 2))
    for _ in range(m):
        s = s * s
    return s


def n_pow(n: int, c: CI) -> CI:
    """n^-c = exp(-c log n) for an integer n >= 1."""
    if n == 1:
        return CONE
    return cexp(-(c * logn(n)))


def cfrac(re: Fraction, im: Fraction) -> CI:
    return CI(RI.of(Fraction(re)), RI.of(Fraction(im)))


# ------------------------------------------------------------------ Taylor models on a disk
class TM:
    """Polynomial of degree K in h with CI coefficients, plus err (RI point, >= 0), valid for |h| <= r."""
    __slots__ = ("c", "err", "r")

    def __init__(self, coefs: list, err: RI, r: Fraction):
        self.c = coefs
        self.err = up(RI.of(err))
        self.r = Fraction(r)

    @property
    def K(self) -> int:
        return len(self.c) - 1

    @staticmethod
    def const(z, K: int, r: Fraction) -> "TM":
        return TM([CI.of(z)] + [CZERO] * K, ZERO, r)

    @staticmethod
    def linear(a, K: int, r: Fraction) -> "TM":
        """a + h."""
        assert K >= 1
        return TM([CI.of(a), CONE] + [CZERO] * (K - 1), ZERO, r)

    def rpow(self, k: int) -> RI:
        return up(RI.of(self.r ** k))

    def poly_bound(self, start: int = 0) -> RI:
        """Upper bound of sum_{k >= start} |c_k| r^k."""
        b = ZERO
        for k in range(start, len(self.c)):
            b = b + self.c[k].abs_hi() * self.rpow(k)
        return up(b)

    def bound(self) -> RI:
        """Upper bound of |f| on the disk."""
        return up(self.poly_bound() + self.err)

    def __add__(self, o):
        if not isinstance(o, TM):
            o = TM.const(o, self.K, self.r)
        assert o.r == self.r and o.K == self.K
        return TM([a + b for a, b in zip(self.c, o.c)], self.err + o.err, self.r)

    __radd__ = __add__

    def __neg__(self):
        return TM([-a for a in self.c], self.err, self.r)

    def __sub__(self, o):
        if not isinstance(o, TM):
            o = TM.const(o, self.K, self.r)
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def scale(self, z) -> "TM":
        """Product by a constant (int, Fraction, RI or CI)."""
        if isinstance(z, CI):
            m = z.abs_hi()
            return TM([a * z for a in self.c], self.err * m, self.r)
        z = RI.of(z)
        return TM([a * z for a in self.c], self.err * z.mag(), self.r)

    def __mul__(self, o):
        if not isinstance(o, TM):
            return self.scale(o)
        assert o.r == self.r and o.K == self.K
        K = self.K
        out = [CZERO] * (K + 1)
        over = ZERO                                # bound of the terms of degree > K on the disk
        for i, a in enumerate(self.c):
            for j, b in enumerate(o.c):
                p = a * b
                if i + j <= K:
                    out[i + j] = out[i + j] + p
                else:
                    over = over + p.abs_hi() * self.rpow(i + j)
        err = over + self.err * o.poly_bound() + o.err * self.poly_bound() + self.err * o.err
        return TM(out, err, self.r)

    __rmul__ = __mul__


def tm_npow(n: int, c: CI, K: int, r: Fraction) -> TM:
    """Model of s -> n^-s on |s - c| <= r: n^-c exp(-h log n), remainder by (C2)."""
    if n == 1:
        return TM.const(CONE, K, r)
    L = logn(n)
    base = n_pow(n, c)
    coefs = []
    t = UNIT
    for k in range(K + 1):
        coefs.append(base * t)
        t = -(t * L) / (k + 1)
    w = up(L * RI.of(r))                           # |h log n| <= w
    rem = base.abs_hi() * up(exp_iv(w))
    for k in range(1, K + 2):
        rem = rem * w / k
    return TM(coefs, up(rem), r)


def tm_inv_linear(a: CI, K: int, r: Fraction) -> TM:
    """Model of h -> 1/(a + h), |a| > r: geometric series, remainder (r/|a|)^(K+1)/(|a| - r)."""
    al = a.abs_lo()
    rr = RI.of(r)
    assert al.lo > rr.hi, "the disk reaches the pole"
    ai = a.inv()
    coefs = []
    t = ai
    for k in range(K + 1):
        coefs.append(t)
        t = -(t * ai)
    q = up(rr / al)
    rem = UNIT
    for _ in range(K + 1):
        rem = rem * q
    rem = rem / (al - rr)
    return TM(coefs, up(rem), r)


def prog_tm(c: CI, q: int, b: int, N: int, M: int, K: int, r: Fraction) -> TM:
    """Model on |s - c| <= r of S(s; q, b) = sum_{x >= 0} (q x + b)^-s, by (C3)."""
    tm = TM.const(CZERO, K, r)
    for x in range(N):
        tm = tm + tm_npow(q * x + b, c, K, r)
    n = q * N + b
    nm = tm_npow(n, c, K, r)                        # n^-s
    tm = tm + nm.scale(Fraction(1, 2))
    tm = tm + (nm * tm_inv_linear(c - 1, K, r)).scale(Fraction(n, q))
    cs = bern_c(M)
    # Q_j(s) = prod_{i<j} (q/n) (s + i) = (q/n)^j P_j(s): the factor (q/n)^(2k-1) of (C3) is carried inside the product,
    # so that no number far below the resolution 2^-128 is ever formed.
    qn = Fraction(q, n)
    Qj = TM.const(CONE, K, r)
    for j in range(1, 2 * M):
        Qj = Qj * TM.linear(c + (j - 1), K, r).scale(qn)
        if j % 2 == 1:
            k = (j + 1) // 2
            tm = tm + (nm * Qj).scale(cs[k])
    # remainder: |c_M| q^(2M-1) |P_2M(s)| n^(1-a)/(a-1), a = Re s + 2M
    #          = |c_M| prod_{i<2M} [(q/n) |s + i|] n^(1 - Re s)/(q (a-1))
    rr = RI.of(r)
    sig = dn(dn(c.re) - rr)                         # Re s >= sig on the disk
    am1 = dn(sig + (2 * M - 1))
    assert am1.lo > 0, "Euler-Maclaurin needs Re s > 1 - 2M"
    Pb = UNIT
    for i in range(2 * M):
        Pb = Pb * ((c + i).abs_hi() + up(rr)) * RI.of(qn)       # (q/n) |s + i| <= (q/n) (|c + i| + r)
    npw = up(exp_iv(-((sig - 1) * logn(n))))        # n^(1 - Re s) <= n^(1 - sig)
    rem = RI.of(abs(cs[M])) * Pb * npw / (am1 * q)
    return TM(tm.c, tm.err + up(rem), r)


def zeros_by_rouche(f: TM):
    """Number of zeros of f in the closed disk |h| <= r, when the model decides it; else None.
    1: sum_{k>=2} |f_k| r^k + err < |f_1| r - |f_0|, then (C5) against g = f_0 + f_1 h, whose only zero
       -f_0/f_1 has modulus < r; no zero on the circle.
    0: |f_0| > sum_{k>=1} |f_k| r^k + err.
    Returns (count or None, margin of the test that decided or of the 'one zero' test)."""
    r = up(RI.of(f.r))
    f0, f1 = f.c[0], f.c[1]
    high = up(f.poly_bound(2) + f.err)
    one_lhs = high
    one_rhs = f1.abs_lo() * r - f0.abs_hi()
    zero_lhs = up(f.poly_bound(1) + f.err)
    zero_rhs = f0.abs_lo()
    if one_lhs.hi < one_rhs.lo:
        return 1, (one_rhs - one_lhs).lo / ONE
    if zero_lhs.hi < zero_rhs.lo:
        return 0, (zero_rhs - zero_lhs).lo / ONE
    return None, (one_rhs - one_lhs).lo / ONE


# ------------------------------------------------------------------ theta series of the triangular lattice
class TriTheta:
    """a(x) = sum_{m, n} x^(m^2 + mn + n^2) = 1 + sum_{k >= 1} r(k) x^k, r(k) exact for k <= KMAX."""

    def __init__(self, kmax: int):
        self.kmax = kmax
        r = [0] * (kmax + 1)
        B = math.isqrt(4 * kmax // 3) + 2
        for m in range(-B, B + 1):
            for n in range(-B, B + 1):
                k = m * m + m * n + n * n
                if k <= kmax:
                    r[k] += 1
        self.r = r
        self.support = [k for k in range(1, kmax + 1) if r[k]]
        self.bound_ok = r[0] == 1 and all(r[k] <= 6 * k for k in range(1, kmax + 1))

    def order(self, xhi: int, bits: int = 110) -> int:
        """A truncation order with x^K < 2^-bits (float choice; the tail bound is exact whatever K)."""
        x = xhi / ONE
        K = int(bits * math.log(2.0) / -math.log(x)) + 2
        assert K < self.kmax, ("kmax too small", K, self.kmax)
        return K

    def lower(self, x: int) -> int:
        """Integer L with L / 2^P <= a(x / 2^P): partial sum, powers rounded down."""
        K = self.order(x)
        s = ONE
        pw = ONE
        last = 0
        for k in self.support:
            if k > K:
                break
            for _ in range(k - last):
                pw = (pw * x) >> P
            last = k
            s += self.r[k] * pw
        return s

    def upper(self, x: int) -> int:
        """Integer U with a(x / 2^P) <= U / 2^P: partial sum, powers rounded up, plus the tail (C4)."""
        assert 0 < x < ONE
        K = self.order(x)
        s = ONE
        pw = ONE
        last = 0
        for k in self.support:
            if k > K:
                break
            for _ in range(k - last):
                pw = -((-(pw * x)) >> P)
            last = k
            s += self.r[k] * pw
        for _ in range(K + 1 - last):               # pw >= x^(K+1)
            pw = -((-(pw * x)) >> P)
        xq = Fraction(x, ONE)
        tail = 6 * Fraction(pw, ONE) * (K + 1 - K * xq) / (1 - xq) ** 2
        return s + (-((-tail.numerator << P) // tail.denominator))

    def iv(self, x: RI) -> RI:
        """Enclosure of a over the interval x, 0 < x.lo <= x.hi < 1 (a is increasing)."""
        assert 0 < x.lo and x.hi < ONE
        return RI(self.lower(x.lo), self.upper(x.hi))


def ipow_lo(x: int, k: int) -> int:
    """floor-rounded x^k at scale 2^P, x >= 0."""
    r = ONE
    for _ in range(k):
        r = (r * x) >> P
    return r


def ipow_hi(x: int, k: int) -> int:
    r = ONE
    for _ in range(k):
        r = -((-(r * x)) >> P)
    return r


def pow_ri(x: RI, k: int) -> RI:
    """x^k for an RI with x.lo >= 0."""
    assert x.lo >= 0
    return RI(ipow_lo(x.lo, k), ipow_hi(x.hi, k))



# ------------------------------------------------------------------ H84, H85: a combination of a(p^e) at equal density
def gauss_compare(hid: str, terms: list, p0: Fraction, p1: Fraction, y1: Fraction, mid: tuple, width0: Fraction,
                  ctl_power: tuple, ctl_swap: tuple, ctl_point: Fraction, cross_points: list):
    """Certificate of D(p) = sum_i c_i a(p^e_i) > 0 on (0, 1), for terms = [(c_i, e_i)] with sum c_i = 0, sum c_i/e_i = 0,
    exactly one negative c_i, the smallest and the largest exponent with positive c_i.
    Notation: e_min, c_min the smallest exponent and its coefficient; e_max, c_max the largest; (c_neg, e_neg) the negative term.

    Range (i), 0 < p <= p0. From a(x) - 1 = sum_{k>=1} r(k) x^k, r(1) = 6, r(k) >= 0 and (C4):
        D(p) >= 6 c_min p^e_min - |c_neg| (a(p^e_neg) - 1) >= 6 c_min p^e_min - 6 |c_neg| p^e_neg/(1 - p^e_neg)^2,
        D(p)/p^e_min >= g(p) := 6 c_min - 6 |c_neg| p^(e_neg - e_min)/(1 - p^e_neg)^2, and g decreases on (0, 1).
      So D > 0 on (0, p0] as soon as g(p0) > 0 (exact rational).
    Range (ii), p1 <= p < 1. Poisson summation for the triangular lattice, TAKEN AS KNOWN:
        a(e^-u) = (2 pi/(sqrt 3 u)) a(e^(-4 pi^2/(3u))) for u > 0.
      With p = e^-t, y = exp(-4 pi^2/(3 e_max t)) and f_i = e_max/e_i (integers):
        D(p) = (2 pi/(sqrt 3 t)) B(y),  B(y) = sum_i (c_i/e_i) (a(y^f_i) - 1)   (the constants cancel: sum c_i/e_i = 0),
        B(y)/y >= G(y) := 6 c_max/e_max - 6 (|c_neg|/e_neg) y^(f_neg - 1)/(1 - y^f_neg)^2, and G decreases on (0, 1).
      y is an increasing function of t, so p >= p1 gives y <= y(p1); the script certifies y(p1) <= y1 and G(y1) > 0.
    Range (iii), mid = [m0, m1]: adaptive subdivision; on a cell [pl, ph], because a is increasing,
        D >= sum_{c_i > 0} c_i a_lower(pl^e_i) + sum_{c_i < 0} c_i a_upper(ph^e_i) (TriTheta.lower/upper, tail by (C4)).
    The three ranges cover (0, 1) when m0 <= p0 and p1 <= m1 (and (i), (ii) alone when p1 <= p0).

    Controls (perturbed statements; each must be FALSE):
      ctl_power = (kappa, m): "D(p) > kappa p^m on (0, 1)", refuted by a certified point; in addition the cell machinery
                  applied to D - kappa p^m on range (iii) must fail to certify.
      ctl_swap = (e_old, e_new): the inequality with a(p^e_new) in place of a(p^e_old), refuted at ctl_point >= p1.
    Returns (ok, cases, controls dict, detail dict, extra_ok)."""
    from round6_lib import certify, log_iv, pi_iv
    F = Fraction
    assert sum(c for c, _ in terms) == 0 and sum(F(c, e) for c, e in terms) == 0
    neg = [(c, e) for c, e in terms if c < 0]
    assert len(neg) == 1
    c_neg, e_neg = neg[0]
    e_min = min(e for _, e in terms)
    e_max = max(e for _, e in terms)
    c_min = [c for c, e in terms if e == e_min][0]
    c_max = [c for c, e in terms if e == e_max][0]
    assert c_min > 0 and c_max > 0 and all(e_max % e == 0 for _, e in terms)
    f_neg = e_max // e_neg
    th = TriTheta(6000)
    pi = pi_iv()

    # r(k): exact counts against the divisor formula 6 sum_{d | k} chi_-3(d) (independent of the counting loop)
    def chi3(d: int) -> int:
        return (0, 1, -1)[d % 3]
    div_ok = all(th.r[k] == 6 * sum(chi3(d) for d in range(1, k + 1) if k % d == 0) for k in range(1, 601))

    # ---- range (i)
    g_p0 = 6 * c_min - 6 * abs(c_neg) * p0 ** (e_neg - e_min) / (1 - p0 ** e_neg) ** 2
    i_ok = g_p0 > 0 and 0 < p0 < 1

    # ---- range (ii)
    G_y1 = F(6 * c_max, e_max) - 6 * F(abs(c_neg), e_neg) * y1 ** (f_neg - 1) / (1 - y1 ** f_neg) ** 2
    t1 = log_iv(RI.of(1 / p1))                                         # t at p = p1
    y_p1 = exp_iv(-(pi * pi * 4 / (t1 * (3 * e_max))))                 # y(p1)
    y_ok = y_p1.le(y1)
    ii_ok = G_y1 > 0 and y_ok and 0 < y1 < 1

    # ---- range (iii)
    stat = {"min": None, "evals": 0}

    def cell_lower(J: RI, kappa: int = 0, m: int = 0) -> int:
        lo = 0
        for c, e in terms:
            if c > 0:
                lo += c * th.lower(ipow_lo(J.lo, e))
            else:
                lo += c * th.upper(ipow_hi(J.hi, e))
        if kappa:
            lo -= kappa * ipow_hi(J.hi, m)
        return lo

    def pred(J: RI) -> bool:
        stat["evals"] += 1
        lo = cell_lower(J)
        if lo > 0:
            stat["min"] = lo if stat["min"] is None else min(stat["min"], lo)
            return True
        return False

    m0, m1 = mid
    c3 = certify(m0, m1, pred, width0, 16)
    iii_ok = c3[0]
    cover = (m0 <= p0 and p1 <= m1) or p1 <= p0
    overlap_i_ii = p1 <= p0

    def D_iv(p: Fraction, tt: list = terms) -> RI:
        x = RI.of(p)
        s = ZERO
        for c, e in tt:
            s = s + th.iv(pow_ri(x, e)) * c
        return s

    # ---- cross-checks (all must hold)
    # Poisson identity at a few points: both sides enclosed directly
    s3 = sqrt_iv(RI.of(3))
    pois = {}
    pois_ok = True
    for u in (F(1, 2), F(1), F(2), F(7, 2)):
        lhs = th.iv(exp_iv(RI.of(-u)))
        rhs = pi * 2 / (s3 * RI.of(u)) * th.iv(exp_iv(-(pi * pi * 4 / RI.of(3 * u))))
        good = lhs.overlaps(rhs) and lhs.width() < 1e-25 and rhs.width() < 1e-25
        pois_ok = pois_ok and good
        pois[str(u)] = {"a(e^-u)": lhs.fl()[0], "Poisson side": rhs.fl()[0], "overlap": good}
    # D by the direct series against D by the Poisson side at points of both ranges
    cross = {}
    cross_ok = True
    for p in cross_points:
        d = D_iv(p)
        t = log_iv(RI.of(1 / p))
        y = exp_iv(-(pi * pi * 4 / (t * (3 * e_max))))
        Bv = ZERO
        for c, e in terms:
            Bv = Bv + (th.iv(pow_ri(y, e_max // e)) - 1) * RI.of(F(c, e))
        dp = pi * 2 / (s3 * t) * Bv
        lowb = RI.of(G_y1) * y * pi * 2 / (s3 * t)                      # the bound of range (ii), if p >= p1
        good = d.overlaps(dp) and d.gt(0) and (p < p1 or d.lo >= lowb.lo - 4)
        gi = True
        if p <= p0:                                                     # the bound of range (i)
            gi = d.ge(RI.of(g_p0 * p ** e_min))
        cross_ok = cross_ok and good and gi
        cross[str(p)] = {"direct": d.fl(), "Poisson side": dp.fl(), "overlap and bounds respected": good and gi}

    # ---- controls
    kappa, m = ctl_power
    cp_point = None
    for p in (F(3, 5), F(7, 10), F(4, 5), F(9, 10)):
        v = D_iv(p) - RI.of(kappa * p ** m)
        if v.lt(0):
            cp_point = (p, v)
            break
    cert_ctl = certify(m0, m1, lambda J: cell_lower(J, kappa, m) > 0, width0, 8)
    e_old, e_new = ctl_swap
    swapped = [(c, e_new if e == e_old else e) for c, e in terms]
    sw = D_iv(ctl_point, swapped)
    controls = {
        f"D(p) > {kappa} p^{m} on (0, 1) [refuted by a certified point; the cell certificate must also fail]":
            not (cp_point is not None and not cert_ctl[0]),
        f"the inequality with a(p^{e_new}) in place of a(p^{e_old}) on [p1, 1) [refuted at p = {ctl_point} >= p1]":
            not (sw.lt(0) and ctl_point >= p1),
    }
    # non-vacuity: the two analytic bounds do fail further out (they are not always positive), and D is small but
    # positive at a point near 1 while the perturbed combination is negative there
    g_far = 6 * c_min - 6 * abs(c_neg) * F(9, 10) ** (e_neg - e_min) / (1 - F(9, 10) ** e_neg) ** 2
    G_far = F(6 * c_max, e_max) - 6 * F(abs(c_neg), e_neg) * F(9, 10) ** (f_neg - 1) / (1 - F(9, 10) ** f_neg) ** 2
    nonvac = g_far < 0 and G_far < 0 and stat["min"] is not None
    ok = i_ok and ii_ok and iii_ok and cover
    extra_ok = th.bound_ok and div_ok and pois_ok and cross_ok and nonvac
    detail = {
        "terms (c_i, e_i)": [list(x) for x in terms],
        "range (i): p0": str(p0),
        "range (i): certified lower bound g(p0) of D(p)/p^e_min on (0, p0] (exact)": [str(g_p0), float(g_p0)],
        "range (i) certified": i_ok,
        "range (ii): p1, y1": [str(p1), str(y1)],
        "range (ii): enclosure of y(p1), and y(p1) <= y1": [y_p1.fl(), y_ok],
        "range (ii): certified lower bound G(y1) of B(y)/y on (0, y1] (exact)": [str(G_y1), float(G_y1)],
        "range (ii) certified (Poisson formula taken as known)": ii_ok,
        "range (iii): [m0, m1]": [str(m0), str(m1)],
        "range (iii): [ok, cells, smallest cell width, failing interval]": [c3[0], c3[1], float(c3[2]), c3[3]],
        "range (iii): smallest certified lower bound of D over the cells": None if stat["min"] is None else stat["min"] / ONE,
        "range (iii): enclosure evaluations (cells and refused cells)": stat["evals"],
        "the ranges cover (0, 1): m0 <= p0 and p1 <= m1, or p1 <= p0": cover,
        "ranges (i) and (ii) overlap by themselves (p1 <= p0)": overlap_i_ii,
        "certified: D(p) > 0 for every p in (0, 1)": ok,
        "r(k) <= 6k for 1 <= k <= 6000 and r(0) = 1 (exact counts)": th.bound_ok,
        "r(k) = 6 sum_{d|k} chi_-3(d) for k <= 600": div_ok,
        "Poisson identity, both sides enclosed (cross-check, not a proof)": pois,
        "D direct against Poisson side": cross,
        "cross-checks ok": pois_ok and cross_ok,
        "non-vacuity: g(9/10) < 0 and G(9/10) < 0 (the analytic bounds are not always positive)": [float(g_far), float(G_far)],
        "non-vacuity ok": nonvac,
        "control: point refuting D > kappa p^m": None if cp_point is None else [str(cp_point[0]), cp_point[1].fl()],
        "control: cell certificate of D - kappa p^m on range (iii) [ok, cells, width, failing interval]":
            [cert_ctl[0], cert_ctl[1], float(cert_ctl[2]), cert_ctl[3]],
        "control: value of the swapped combination at ctl_point": [str(ctl_point), sw.fl()],
        "controls_hold(should be false)": controls,
        "statements_tried": 1 + len(controls),
    }
    return ok, c3[1] + 2, controls, detail, extra_ok


if __name__ == "__main__":
    # self-test of the helpers (not an experiment)
    from round6_lib import pi_iv
    pi = pi_iv()
    s2 = sqrt_iv(RI.of(2))
    assert (s2 * s2).contains(F(2)) and s2.width() < 1e-30
    # exp(i pi) = -1
    e = cexp(CI(ZERO, pi))
    assert e.re.contains(F(-1)) and e.im.contains(F(0)) and e.width() < 1e-30, e.fl()
    e = cexp(CI(RI.of(3), pi * 40))
    assert e.re.overlaps(exp_iv(RI.of(3))) and e.im.contains(F(0)) and e.width() < 1e-25, e.fl()
    # zeta(2), zeta(4), L(3, chi_-4) = pi^3/32 through the Taylor models (constant coefficient)
    r = F(1, 1000)
    z2 = prog_tm(cfrac(2, 0), 1, 1, 20, 8, 4, r)
    assert (z2.c[0].re + z2.err.pm()).overlaps(pi * pi / 6) and z2.c[0].width() < 1e-20 and z2.err.hi / ONE < 1e-12, (z2.c[0].fl(), z2.err.fl())
    z4 = prog_tm(cfrac(4, 0), 1, 1, 20, 8, 4, r)
    assert (z4.c[0].re + z4.err.pm()).overlaps(pi * pi * pi * pi / 90)
    l3 = prog_tm(cfrac(3, 0), 4, 1, 10, 8, 4, r) - prog_tm(cfrac(3, 0), 4, 3, 10, 8, 4, r)
    assert (l3.c[0].re + l3.err.pm()).overlaps(pi * pi * pi / 32) and l3.err.hi / ONE < 1e-10, (l3.c[0].fl(), l3.err.fl())
    # derivative coefficient: d/ds zeta at 2 equals -sum log n n^-2 (compare with a Dirichlet sum and its tail)
    N = 4000
    d = ZERO
    for n in range(2, N + 1):
        d = d - logn(n) * RI.of(F(1, n * n))
    tail = (logn(N) + 1) * RI.of(F(1, N))            # int_N^oo log x x^-2 dx = (log N + 1)/N
    dz = RI(d.lo - tail.hi, d.hi)
    assert (z2.c[1].re + z2.err.pm() * 1000).overlaps(dz), (z2.c[1].fl(), dz.fl())
    th = TriTheta(400)
    assert th.r[:8] == [1, 6, 0, 6, 6, 0, 0, 12] and th.bound_ok
    print("round7_lib self-test ok", z2.c[0].re.fl(), l3.c[0].re.fl(), z2.err.hi / ONE)
