#!/usr/bin/env python3
"""Shared helpers of round 9 (H89 to H109). Exact integers and rationals only; no floating point in any decision.

  series       truncated integer power series as Python lists (index = exponent), in-place binomial steps
  Ctx9         the integer interval class Ctx of h88.py (its source is read and executed here, because importing
               h88 would run that experiment), with the psi_0 series and a general main term
  cos_bounds   rational enclosure of cos(2 pi r / n)
  stackings    cyclic words over {0, 1, 2} and their autocorrelation counts
  min_terms    least number of elements of a set T with sum n, for all n <= N (numpy boolean shifts)
"""
from __future__ import annotations

import math
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- series
def mul_binom(a: list, k: int, c: int) -> None:
    """a <- a * (1 + c q^k), in place, truncated at len(a)."""
    for i in range(len(a) - 1, k - 1, -1):
        if a[i - k]:
            a[i] += c * a[i - k]


def div_binom(a: list, k: int, c: int) -> None:
    """a <- a / (1 + c q^k), in place."""
    for i in range(k, len(a)):
        if a[i - k]:
            a[i] -= c * a[i - k]


def shift(a: list, k: int) -> list:
    return ([0] * k + a)[:len(a)]


def add_to(s: list, a: list, c: int = 1) -> None:
    for i, v in enumerate(a):
        if v:
            s[i] += c * v


def smul(a: list, b: list, n: int) -> list:
    out = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[:n - i]):
                if y:
                    out[i + j] += x * y
    return out


def sinv1(a: list, n: int) -> list:
    """1/a for an integer series with a[0] = 1."""
    assert a[0] == 1
    out = [0] * n
    out[0] = 1
    for i in range(1, n):
        out[i] = -sum(a[j] * out[i - j] for j in range(1, min(i, len(a) - 1) + 1))
    return out


def theta_signed(n: int) -> list:
    """phi(-q) = sum_{m in Z} (-1)^m q^(m^2)."""
    t = [0] * n
    t[0] = 1
    m = 1
    while m * m < n:
        t[m * m] = 2 * (-1) ** m
        m += 1
    return t


def psi_tri(n: int) -> list:
    """psi(q) = sum_{m>=0} q^(m(m+1)/2)."""
    t = [0] * n
    m = 0
    while m * (m + 1) // 2 < n:
        t[m * (m + 1) // 2] = 1
        m += 1
    return t


def series_a(n: int) -> list:
    """sum_{m>=0} q^m / ((q;q)_m (q;q^2)_m) (ledger entry p025-05)."""
    s = [0] * n
    term = [0] * n
    term[0] = 1
    m = 0
    while True:
        add_to(s, term)
        m += 1
        if m >= n:
            return s
        term = shift(term, 1)
        div_binom(term, m, -1)
        div_binom(term, 2 * m - 1, -1)


def series_b(n: int) -> list:
    """sum_{m>=0} q^m (-q;q^2)_m / (q;q)_(2m) (ledger entries p006-06, p012-02)."""
    s = [0] * n
    term = [0] * n
    term[0] = 1
    m = 0
    while True:
        add_to(s, term)
        m += 1
        if m >= n:
            return s
        term = shift(term, 1)
        mul_binom(term, 2 * m - 1, 1)
        div_binom(term, 2 * m - 1, -1)
        div_binom(term, 2 * m, -1)


# ---------------------------------------------------------------- interval class of round 8, extended
def _load_ctx():
    src = open(os.path.join(HERE, "h88.py")).read()
    a, b = src.index("class Ctx:"), src.index("\ndef precision")
    ns = {"F": F, "math": math}
    exec("from math import comb, factorial\n" + src[a:b], ns)
    return ns["Ctx"]


Ctx = _load_ctx()


class Ctx9(Ctx):
    def G0_iv(self, t: F):
        """Enclosure of sum_{n>=0} v_n, v_0 = q, v_n = v_(n-1) q^(n+1) (1 + q^n), q = e^(-t). Same scheme and same
        tail rule as Ctx.G_iv: once q^n <= 1/4 the ratio of consecutive terms is below 1/2, so the tail after the
        last term kept is at most that term."""
        PP, ONE = self.PP, self.ONE
        q = self.inv(self.exp_small(self.of_frac(t)))
        qn = (ONE, ONE)
        w = q
        e = 0
        Slo, Shi = q
        n = 0
        big, small = 1 << (PP + 64), ONE >> 64
        while True:
            n += 1
            qn = self.mul(qn, q)
            w = self.mul(w, self.mul(self.mul(qn, q), (qn[0] + ONE, qn[1] + ONE)))
            while w[1] >= big:
                w = (w[0] >> 64, -((-w[1]) >> 64))
                e += 64
            while w[1] < small and e > -4 * PP:
                w = (w[0] << 64, w[1] << 64)
                e -= 64
            if e >= 0:
                tlo, thi = w[0] << e, w[1] << e
            else:
                tlo, thi = w[0] >> (-e), -((-w[1]) >> (-e))
            Slo += tlo
            Shi += thi
            assert n < 400000
            if qn[1] <= ONE // 4 and thi < (ONE >> 400):
                return (Slo, Shi + thi), n

    def M_gen(self, t: F, lin: F, plus: bool) -> tuple:
        """(2/(5 +- sqrt5))^(1/2) (pi/t)^(1/2) exp(pi^2/(60 t) + lin * t); plus=True takes 5 + sqrt5."""
        PP, ONE = self.PP, self.ONE
        a, b = t.numerator, t.denominator
        if plus:
            den = ((5 * ONE + self.S5[0]) * a, (5 * ONE + self.S5[1]) * a)
        else:
            den = ((5 * ONE - self.S5[1]) * a, (5 * ONE - self.S5[0]) * a)
        arg = ((2 * self.PI[0] * b << PP) // den[1], -((-(2 * self.PI[1] * b << PP)) // den[0]))
        pref = (math.isqrt(arg[0] << PP), math.isqrt(arg[1] << PP) + 1)
        c = 1 / (60 * t)
        ex = ((self.PI2[0] * c.numerator) // c.denominator, -((-(self.PI2[1] * c.numerator)) // c.denominator))
        l = self.of_frac(lin * t)
        return self.mul(pref, self.exp_pos((ex[0] + l[0], ex[1] + l[1])))


def precision(j: int) -> int:
    return 256 * ((2374 * 2 ** j // 1000 + 700) // 256 + 1)


def mordell_coefficients(num: int, lin: F, kmax: int = 8) -> list:
    """c_0..c_kmax: g_k + 2 sum_{j=1..k} C(2k,2j) 100^j g_(k-j) = num^(2k);
    c_k = sum_j lin^(k-j)/(k-j)! g_j/(60^j j!)."""
    g = []
    for k in range(kmax + 1):
        g.append(num ** (2 * k) - 2 * sum(math.comb(2 * k, 2 * j) * 100 ** j * g[k - j] for j in range(1, k + 1)))
    return [sum(lin ** (k - j) / math.factorial(k - j) * F(g[j], 60 ** j * math.factorial(j)) for j in range(k + 1))
            for k in range(kmax + 1)], g


# ---------------------------------------------------------------- rational cosines
def pi_bounds(digits: int = 60) -> tuple:
    """Machin: pi = 16 atan(1/5) - 4 atan(1/239); alternating series, consecutive partial sums bracket."""
    def atan_inv(q: int) -> tuple:
        s = F(0)
        k = 0
        lo = hi = None
        while True:
            term = F(1, (2 * k + 1) * q ** (2 * k + 1))
            s2 = s + term if k % 2 == 0 else s - term
            if k >= 1 and term < F(1, 10 ** (digits + 5)):
                return min(s, s2), max(s, s2)
            s = s2
            k += 1
    a, b = atan_inv(5), atan_inv(239)
    return 16 * a[0] - 4 * b[1], 16 * a[1] - 4 * b[0]


_PI0 = pi_bounds()
_PI = (F(math.floor(_PI0[0] * (1 << 200)), 1 << 200), F(math.ceil(_PI0[1] * (1 << 200)), 1 << 200))   # outward, small denominators
_XB = 96                                   # the angle is rounded outwards to multiples of 2^-96
_TERMS = 40
_FACT = [math.factorial(2 * k) for k in range(_TERMS)]
_DEN = (1 << (2 * _XB * (_TERMS - 1))) * _FACT[-1]
_REM = F(4) ** 80 / math.factorial(80)


def _cos_taylor(X: int) -> F:
    """Exact value of sum_{k<40} (-1)^k x^(2k)/(2k)! at x = X / 2^96, as one fraction over the common denominator."""
    s = 0
    X2 = X * X
    p = 1
    for k in range(_TERMS):
        t = p * (_FACT[-1] // _FACT[k]) << (2 * _XB * (_TERMS - 1 - k))
        s += t if k % 2 == 0 else -t
        p *= X2
    return F(s, _DEN)


def cos_bounds(r: int, n: int) -> tuple:
    """Rational (lo, hi) with lo <= cos(2 pi r/n) <= hi. The angle is reduced to (0, pi), where cos decreases, so the
    Taylor polynomial of degree 78 at the two rational ends of the angle, with remainder x^80/80! < 4^80/80!, gives the bounds."""
    r %= n
    r = min(r, n - r)
    if r == 0:
        return F(1), F(1)
    if 2 * r == n:
        return F(-1), F(-1)
    xlo = math.floor(_PI[0] * 2 * r / n * (1 << _XB))
    xhi = math.ceil(_PI[1] * 2 * r / n * (1 << _XB))
    assert 0 < xlo <= xhi < 315 * (1 << _XB) // 100
    return _cos_taylor(xhi) - _REM, _cos_taylor(xlo) + _REM


# ---------------------------------------------------------------- stackings
def cyclic_words(L: int) -> list:
    """All words s in {0,1,2}^L with s_i != s_(i+1) for all i (cyclically) and s_0 = 0, s_1 = 1 (up to renaming)."""
    out = []

    def rec(w):
        if len(w) == L:
            if w[-1] != w[0]:
                out.append(tuple(w))
            return
        for c in range(3):
            if c != w[-1]:
                rec(w + [c])
    if L >= 2:
        rec([0, 1])
    return out


def autocorr(s: tuple) -> list:
    """c[k] = #{i : s_i = s_(i+k)} for k = 0..L-1 (so rho_k = c[k mod L] / L)."""
    L = len(s)
    return [sum(1 for i in range(L) if s[i] == s[(i + k) % L]) for k in range(L)]


def gauss_sums(x: F, L: int, K: int) -> list:
    """S[r] = sum_{1 <= k <= K, k = r mod L} x^(k^2), exact."""
    S = [F(0)] * L
    for k in range(1, K + 1):
        S[k % L] += x ** (k * k)
    return S


# ---------------------------------------------------------------- least number of terms
def min_terms(T: list, N: int, kmax: int = 12):
    """g[n] = least k with n a sum of k elements of T (0 for n = 0, 255 if more than kmax), for 0 <= n <= N.
    Level sets by boolean shifts: reach_k = OR_t shift(reach_(k-1), t)."""
    import numpy as np
    T = sorted(t for t in set(T) if 0 < t <= N)
    g = np.full(N + 1, 255, dtype=np.uint8)
    g[0] = 0
    prev = np.zeros(N + 1, dtype=bool)
    prev[0] = True
    for k in range(1, kmax + 1):
        cur = np.zeros(N + 1, dtype=bool)
        for t in T:
            cur[t:] |= prev[:N + 1 - t]
        new = cur & (g == 255)
        if not new.any():
            break
        g[new] = k
        prev = new          # an n first reached at level k: minimal sums of k+1 terms extend minimal sums of k terms
        if (g != 255).all():
            break
    return g


def min_terms_plain(T: list, N: int) -> list:
    """Second method: plain dynamic programme g[n] = 1 + min_t g[n - t]."""
    T = sorted(t for t in set(T) if 0 < t <= N)
    g = [0] + [10 ** 9] * N
    for n in range(1, N + 1):
        b = 10 ** 9
        for t in T:
            if t > n:
                break
            v = g[n - t]
            if v < b:
                b = v
        g[n] = b + 1
    return g


# ---------------------------------------------------------------- eta quotients
DEEP_BURN = (24, 23, -14, -24, -24, -24, -24, -24, -24, -24, -24, -24)


def eta_quotient_coeffs(e: tuple, n: int) -> list:
    """a(0..n-1) of prod_{d=1..len(e)} prod_{m>=1} (1 - q^(dm))^(e_d), by the logarithmic derivative:
    k a(k) = sum_{j=1..k} g(j) a(k-j), g(j) = - sum_{d | j, d <= len(e)} d e_d sigma(j/d)."""
    sig = [0] * n
    for d in range(1, n):
        for m in range(d, n, d):
            sig[m] += d
    g = [0] * n
    for d, ed in enumerate(e, start=1):
        if ed:
            for j in range(d, n, d):
                g[j] -= d * ed * sig[j // d]
    a = [1] + [0] * (n - 1)
    for k in range(1, n):
        s = 0
        for j in range(1, k + 1):
            s += g[j] * a[k - j]
        assert s % k == 0
        a[k] = s // k
    return a


def eta_quotient_direct(e: tuple, n: int) -> list:
    """Second method: multiply or divide by the binomials (1 - q^(dm)) one at a time."""
    a = [1] + [0] * (n - 1)
    for d, ed in enumerate(e, start=1):
        for m in range(1, (n - 1) // d + 1):
            for _ in range(abs(ed)):
                if ed > 0:
                    mul_binom(a, d * m, -1)
                else:
                    div_binom(a, d * m, -1)
    return a


def all_words(lmax: int = 12) -> list:
    return [s for L in range(2, lmax + 1) for s in cyclic_words(L)]


def is_rep(s: tuple, base: tuple) -> bool:
    return len(s) % len(base) == 0 and all(s[i] == base[i % len(base)] for i in range(len(s)))


def rho_sum(s: tuple, x: F, K: int, cache: dict) -> F:
    """sum_{1 <= k <= K} rho_k(s) x^(k^2), exact; rho_k = autocorr(s)[k mod L] / L."""
    L = len(s)
    if (x, L) not in cache:
        cache[(x, L)] = gauss_sums(x, L, K)
    S = cache[(x, L)]
    return sum(c * S[r] for r, c in enumerate(autocorr(s)) if c) / L


def tail_bound(x: F, K: int) -> F:
    """sum_{k > K} x^(k^2) <= x^((K+1)^2) / (1 - x); every rho_k and every indicator lies in [0, 1]."""
    return x ** ((K + 1) ** 2) / (1 - x)


def norm_squares(form: tuple, N: int) -> list:
    """Squares <= N of the non-zero values of a x^2 + b x y + c y^2 (positive definite), as a sorted list."""
    a, b, c = form
    assert a > 0 and 4 * a * c - b * b > 0
    R = math.isqrt(N)
    vals = set()
    lim = math.isqrt(4 * c * R // (4 * a * c - b * b)) + 2          # |x| bound from the minimum over y
    limy = math.isqrt(4 * a * R // (4 * a * c - b * b)) + 2
    for x in range(-lim, lim + 1):
        for y in range(0, limy + 1):
            v = a * x * x + b * x * y + c * y * y
            if 0 < v <= R:
                vals.add(v * v)
    return sorted(vals)


def waring_report(g, top: int) -> dict:
    """Counts by number of terms and, for the two largest numbers of terms, the list (first 40) and the largest n."""
    import numpy as np
    out = {"count by number of terms": {int(k): int((g[1:] == k).sum()) for k in np.unique(g[1:])}}
    for k in (top, top - 1):
        idx = np.nonzero(g == k)[0]
        out["n needing %d: how many, first 40, largest" % k] = [int(idx.size), [int(v) for v in idx[:40]], int(idx[-1]) if idx.size else None]
    return out
