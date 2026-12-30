"""T6: symbolic layer. A J-polynomial is a dict {(k, e) : coef} meaning coef * x^k * prod_{r=1..10} J_r^e[r-1]
(e a tuple of 10 integers, negative allowed for Laurent monomials). The q-polynomials of the splitting, the
conjugate products and the norms; conversion to series; product detection."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from t6lib import *

Z10 = (0,) * 10


def mono(k=0, **js):
    e = [0] * 10
    for name, v in js.items():
        e[int(name[1:]) - 1] += v
    return (k, tuple(e))


def P(*terms):
    """P((coef, k, {r: e}), ...)"""
    out = {}
    for cf, k, d in terms:
        e = [0] * 10
        for r, v in d.items():
            e[r - 1] += v
        key = (k, tuple(e))
        out[key] = out.get(key, 0) + cf
    return {a: b for a, b in out.items() if b}


def padd(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, 0) + v
    return {a: b for a, b in out.items() if b}


def pscal(c, p, k=0):
    return {(a[0] + k, a[1]): c * b for a, b in p.items() if c * b}


def pmul(p, q):
    out = {}
    for (k1, e1), c1 in p.items():
        for (k2, e2), c2 in q.items():
            key = (k1 + k2, tuple(a + b for a, b in zip(e1, e2)))
            out[key] = out.get(key, 0) + c1 * c2
    return {a: b for a, b in out.items() if b}


ONE = {(0, Z10): 1}

# theta_a = T0 + q T1 + q^2 T2  (coefficients in x = q^3)
THETA = {
    1: [P((1, 0, {8: 1}), (-1, 2, {1: 1})), P((-1, 0, {6: 1})), {}],
    2: [P((1, 0, {9: 1})), {}, P((-1, 0, {5: 1}), (-1, 1, {2: 1}))],
    3: [P((1, 0, {10: 1}), (-1, 1, {4: 1})), P((-1, 1, {3: 1})), {}],
}


def qmul(A, B):
    """product of q-polynomials given as lists of J-polys indexed by q-power (q^3 -> x reduced at the end)."""
    out = {}
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            if a and b:
                out[i + j] = padd(out.get(i + j, {}), pmul(a, b))
    res = [{}, {}, {}]
    for n, p in out.items():
        res[n % 3] = padd(res[n % 3], pscal(1, p, n // 3))
    return res


def conj(a):
    """theta_a(wq) theta_a(w^2 q) = T0^2 + q^2T1^2 + q^4T2^2 - qT0T1 - q^2T0T2 - q^3T1T2, as residues."""
    T0, T1, T2 = THETA[a]
    terms = [(0, pmul(T0, T0)), (2, pmul(T1, T1)), (4, pmul(T2, T2)),
             (1, pscal(-1, pmul(T0, T1))), (2, pscal(-1, pmul(T0, T2))), (3, pscal(-1, pmul(T1, T2)))]
    res = [{}, {}, {}]
    for n, p in terms:
        res[n % 3] = padd(res[n % 3], pscal(1, p, n // 3))
    return res


def norm(a):
    T0, T1, T2 = THETA[a]
    return padd(pmul(T0, pmul(T0, T0)), pscal(1, pmul(T1, pmul(T1, T1)), 1),
                pscal(1, pmul(T2, pmul(T2, T2)), 2), pscal(-3, pmul(T0, pmul(T1, T2)), 1))


def numerators(num, den):
    """residues of theta_num * conj(theta_den)."""
    return qmul(THETA[num], conj(den))


_JS = {}


def Jser(r, n):
    if (r, n) not in _JS:
        _JS[(r, n)] = J(r, n)
    return _JS[(r, n)]


def pseries(p, n):
    """series of a J-polynomial (Laurent monomials allowed: J_r^-1 via inverse)."""
    out = [0] * n
    for (k, e), cf in p.items():
        if k >= n:
            continue
        ex = {}
        for i, v in enumerate(e):
            if v:
                r = i + 1
                for rr in ({r, 21 - r} if r != 7 else {7, 14}):
                    ex[rr] = ex.get(rr, 0) + v
                ex[21] = ex.get(21, 0) + v
        s = bracket(ex, n)
        assert k >= 0, "negative x power"
        out = add(out, scal(cf, shift(s, k, n)))
    return out


def product_exponents(a, n):
    """If a = c*x^s*prod_{m>=1} (1-x^m)^{b_m} (a[0]...), return (c, s, b list) up to x^n."""
    s = 0
    while s < len(a) and a[s] == 0:
        s += 1
    c0 = a[s]
    if abs(c0) != 1:
        return None
    f = [v * c0 for v in a[s:s + n]]
    n = len(f)
    # successive division: find b_m
    expo = [0] * n
    cur = f[:]
    for m in range(1, n):
        bm = -cur[m]
        if abs(bm) > 40:
            return None
        expo[m] = bm
        if bm:
            # divide cur by (1-x^m)^bm
            if bm > 0:
                for _ in range(bm):
                    for k in range(m, n):
                        cur[k] += cur[k - m]
            else:
                for _ in range(-bm):
                    for k in range(n - 1, m - 1, -1):
                        cur[k] -= cur[k - m]
    return c0, s, expo


def as_bracket(a, n=200, p=21):
    """Return (c, s, {r: e}) if a is c x^s prod (x^r;x^p)^e (periodic exponents) up to x^n, else None."""
    r = product_exponents(a, n)
    if r is None:
        return None
    c0, s, expo = r
    per = {}
    for m in range(1, n - s):
        rr = (m - 1) % p + 1
        if rr in per and per[rr] != expo[m]:
            return None
        per[rr] = expo[m]
    return c0, s, {k: v for k, v in sorted(per.items()) if v}


def pstr(p):
    parts = []
    for (k, e), cf in sorted(p.items()):
        m = "*".join(f"J{i+1}" + (f"^{v}" if v != 1 else "") for i, v in enumerate(e) if v)
        xs = f"x^{k}" if k else ""
        parts.append(f"{cf:+d}" + ("*" + xs if xs else "") + ("*" + m if m else ""))
    return " ".join(parts) if parts else "0"
