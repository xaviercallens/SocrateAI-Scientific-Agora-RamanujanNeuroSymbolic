#!/usr/bin/env python3
"""T4 (H164): proof, from T1 (H161), of the four closed forms of the 6-dissection of u = H/G,
by the valence formula for modular functions on Gamma_1(N) (method of Frye-Garvan, arXiv:1807.08051:
Robins' modularity criterion, Theorem 2.1; cusps of Cho-Koo-Park, Theorem 2.2; orders at cusps
(Biagioli / Robins), Theorem 2.3; Corollary 2.5).

Variable: y = q^3 (the variable of T1). x = y^2 = q^6 (the variable of the 6-dissection).
T1 gives, as formal series in y:  A0 = (j7 - y j2)/P,  A2 = j3/P,  B0 = j6/R,  B1 = (j4 + y j1)/R.
The 6-dissection components are the even / odd parts in y of these:
   s r=3  = [A0(y) - A0(-y)]/(2y),   s r=5 = [A2(y) - A2(-y)]/(2y),
   1/s r=1 = [B1(y) + B1(-y)]/2,     1/s r=3 = [B0(y) - B0(-y)]/(2y).
Each claimed closed form (experiments/r14_forms.py, key 'u') turns this into an identity sum_j c_j y^s_j Pi_j(y) = 0
between products Pi_j(y) = prod_n (1 - y^n)^{a(n mod 60)}. This script, for each of the four identities:
 1. writes every term as a generalized eta quotient of level 60 (checks the symmetry a(g) = a(60-g), a(0) = 0);
 2. checks that the q-power prefactors are consistent (s_j - E_j constant);
 3. checks Robins' conditions (i), (ii) for f_j = term_j/term_1 on Gamma_1(N), N = 60k (smallest k that works);
 4. builds a complete set of inequivalent cusps of Gamma_1(N) (checked: count and sum of widths);
 5. computes ORD(f_j, cusp) (checked: total order 0 for every f_j);
 6. computes B (Corollary 2.5) and verifies the identity to y^(s_1 - B + 1) at least (exact integers).
Exact arithmetic throughout (fractions.Fraction, Python ints). Run:  python -I t4_preuve_modulaire.py
"""
import importlib.util
import math
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
FORMS_PATH = os.path.normpath(os.path.join(HERE, "..", "..", "..", "experiments", "r14_forms.py"))
spec = importlib.util.spec_from_file_location("r14_forms", FORMS_PATH)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
U = mod.FORMS["u"]

M = 60  # residues of the factors (1 - y^n), n mod 60


def vec():
    return [0] * M


def add(a, b, k=1):
    return [x + k * y for x, y in zip(a, b)]


def jr(r):
    """j_r(y) = (y^r, y^(15-r), y^15; y^15)_inf as exponents mod 60."""
    v = vec()
    for n in range(M):
        if n % 15 in (r % 15, (15 - r) % 15, 0):
            v[n] += 1
    return v


def neg(a):
    """Exponent vector of F(-y), for F of period dividing 30.
    (1 - (-y)^n) = 1 - y^n (n even), (1 - y^(2n))/(1 - y^n) (n odd)."""
    assert all(a[n] == a[n % 30] for n in range(M))
    b = vec()
    for m in range(M):
        b[m] += a[m] if m % 2 == 0 else -a[m]
        if m % 4 == 2:
            b[m] += a[(m // 2) % 30]
    return b


def xform(f):
    """closed form (c, s, 30, {r: e}) in x = y^2 -> (c, 2s, exponent vector mod 60 in y)."""
    c, s, p, e = f
    assert p == 30
    v = vec()
    for r, k in e.items():
        v[(2 * r) % M] += k
    return c, 2 * s, v


def atom_t(a, p):
    if a == 0:
        return {p: 1}
    if 2 * a == p:
        return {a: 1}
    return {a: 1, p - a: 1}


def times_atoms(f, ta, tb):
    c, s, p, exps = f
    e = dict(exps)
    for r, k in atom_t(ta, p).items():
        e[r] = e.get(r, 0) + k
    for r, k in atom_t(tb, p).items():
        e[r] = e.get(r, 0) - k
    return (c, s, p, {r: k for r, k in e.items() if k})


# ---------- the T1 products -------------------------------------------------
J = {r: jr(r) for r in range(1, 8)}


def prod(*pairs):
    v = vec()
    for r, k in pairs:
        v = add(v, J[r], k)
    return v


P = prod((1, 1), (4, 1), (5, 2), (6, 1), (2, -1), (3, -2), (7, -1))
R = prod((2, 1), (3, 1), (5, 2), (7, 1), (1, -1), (4, -1), (6, -2))


def quot(num_r, den):
    return add(J[num_r], den, -1)


def even_odd_terms(pieces, sign):
    """pieces: list of (c, s, vec) with F(y) = sum c y^s Pi(y), period 30.
    Returns the terms of F(y) + sign*F(-y)."""
    out = []
    for c, s, v in pieces:
        out.append((F(c), s, v))
        out.append((F(sign * c * (-1) ** s), s, neg(v)))
    return out


def closed_terms(key, coefmult):
    """the claimed closed form of component key, as terms in y, times coefmult."""
    for k, f in U["products"].items():
        if k == key:
            c, s, v = xform(f)
            return [(F(coefmult * c), s, v)]
    for t in U["twos"]:
        if f"{t['of']} r={t['r']}" == key:
            first = times_atoms(U["products"][t["base"]], t["ta"], t["tb"])
            first = (first[0] * t["coef"], first[1] + t["shift"], first[2], first[3])
            c1, s1, v1 = xform(first)
            c2, s2, v2 = xform(t["second"])
            return [(F(coefmult * c1), s1, v1), (F(coefmult * c2), s2, v2)]
    raise KeyError(key)


A0 = [(1, 0, quot(7, P)), (-1, 1, quot(2, P))]
A2 = [(1, 0, quot(3, P))]
B0 = [(1, 0, quot(6, R))]
B1 = [(1, 0, quot(4, R)), (1, 1, quot(1, R))]

# identity:  F(y) + sign F(-y) - 2 y^e S(y^2) = 0 ;  e = 1 for odd parts, 0 for even parts
IDENT = {
    "s r=3 (odd part of A0)": even_odd_terms(A0, -1) + [(c, s + 2 * 0 + 1, v) for c, s, v in closed_terms("s r=3", -2)],
    "s r=5 (odd part of A2)": even_odd_terms(A2, -1) + [(c, s + 1, v) for c, s, v in closed_terms("s r=5", -2)],
    "1/s r=1 (even part of B1)": even_odd_terms(B1, +1) + [(c, s, v) for c, s, v in closed_terms("1/s r=1", -2)],
    "1/s r=3 (odd part of B0)": even_odd_terms(B0, -1) + [(c, s + 1, v) for c, s, v in closed_terms("1/s r=3", -2)],
}


# ---------- generalized eta quotients ----------------------------------------
def P2(t):
    t = t - math.floor(t)
    return t * t - t + F(1, 6)


def geta(v):
    """exponent vector mod 60 -> {g: r_{60,g}} (0 < g <= 30), weight-0 check."""
    assert v[0] == 0, "a(0) != 0: weight not 0"
    for g in range(1, M):
        assert v[g] == v[M - g], f"asymmetric at {g}"
    r = {g: F(v[g]) for g in range(1, (M + 1) // 2) if v[g]}
    if M % 2 == 0 and v[M // 2]:
        r[M // 2] = F(v[M // 2], 2)
    return r


def prefactor(r):
    """E such that prod = y^(-E) * eta-quotient (eta_{60,g} = y^(30 P2(g/60)) prod)."""
    return sum(F(M, 2) * P2(F(g, M)) * k for g, k in r.items())


def robins_ok(r, N):
    i = sum(M * P2(F(g, M)) * k for g, k in r.items())
    ii = sum(F(N, M) * P2(F(0)) * k for g, k in r.items())
    return i.denominator == 1 and i.numerator % 2 == 0 and ii.denominator == 1 and ii.numerator % 2 == 0


def cusps(N):
    """complete set of inequivalent cusps of Gamma_1(N), N >= 5: (a, c) with gcd(a,c)=1 (c = N stands for infinity
    class).  Equivalence (Frye-Garvan Thm 2.2(i)): (a',c') = +-(a + n c, c) mod N."""
    seen = {}
    for c in range(1, N + 1):
        g = math.gcd(c, N)
        for a0 in range(g if g > 1 else 1):
            if math.gcd(a0, g) != 1 and g > 1:
                continue
            a = a0 if a0 > 0 else (1 if g == 1 else a0)
            while math.gcd(a, c) != 1 or a % g != a0 % g:
                a += 1
            key1 = (c % N, a % g)
            key2 = ((-c) % N, (-a) % g)
            key = min(key1, key2)
            if key not in seen:
                seen[key] = (a, c)
    return list(seen.values())


def width(c, N):
    return N // math.gcd(c, N)


def ordc(r, a, c):
    """invariant order of prod eta_{60,g}^{r_g} at cusp a/c (Robins / Biagioli), in units of q."""
    e = math.gcd(M, c)
    return sum(F(e * e, 2 * M) * P2(F(a * g, e)) * k for g, k in r.items())


# ---------- exact series -------------------------------------------------------
def series(v, L):
    """prod_{n>=1} (1 - y^n)^{v[n mod 60]} mod y^L, by the log-derivative recurrence."""
    cm = [0] * L
    for d in range(1, L):
        k = v[d % M]
        if k:
            for m in range(d, L, d):
                cm[m] -= d * k
    f = [0] * L
    f[0] = 1
    for m in range(1, L):
        s = 0
        for k in range(1, m + 1):
            if cm[k]:
                s += cm[k] * f[m - k]
        assert s % m == 0
        f[m] = s // m
    return f


def main():
    T0 = time.time()
    out = []
    allok = True
    for name, terms in IDENT.items():
        out.append(f"=== {name}: {len(terms)} terms")
        rs = [geta(v) for c, s, v in terms]
        Es = [prefactor(r) for r in rs]
        cons = {s - E for (c, s, v), E in zip(terms, Es)}
        out.append(f"  prefactor consistency (s_j - E_j constant): {len(cons) == 1}  value {cons}")
        allok &= len(cons) == 1
        # f_j = term_j / term_1
        fr = []
        for r in rs[1:]:
            d = dict(r)
            for g, k in rs[0].items():
                d[g] = d.get(g, 0) - k
            fr.append({g: k for g, k in d.items() if k})
        k = 1
        while not all(robins_ok(f, M * k) for f in fr):
            k += 1
        N = M * k
        out.append(f"  Robins conditions hold for all f_j on Gamma_1({N})")
        C = cusps(N)
        nc = sum(phi(d) * phi(N // d) for d in divisors(N)) // 2
        idx = N * N // 2
        for p in primes(N):
            idx = idx * (p * p - 1) // (p * p)
        sw = sum(width(c, N) for a, c in C)
        out.append(f"  cusps of Gamma_1({N}): {len(C)} (formula {nc}); sum of widths {sw} (index {idx})")
        allok &= len(C) == nc and sw == idx
        tot_ok = True
        B = 0
        isinf = lambda a, c: c % N == 0 and a % N in (1, N - 1)  # the cusp 1/N, equivalent to infinity
        assert sum(1 for a, c in C if isinf(a, c)) == 1
        for a, c in C:
            if isinf(a, c):
                continue
            w = width(c, N)
            ords = [w * ordc(f, a, c) for f in fr]
            B += min(ords + [0])
        for f in fr:
            tot = sum(width(c, N) * ordc(f, a, c) for a, c in C)
            tot_ok &= tot == 0
        out.append(f"  total order of every f_j is 0: {tot_ok};  B = {B}")
        allok &= tot_ok
        s1 = terms[0][1]
        need = s1 - B + 1  # coefficients y^0 .. y^(need-1) must vanish
        L = max(int(need) + 1, 200)
        tot = [F(0)] * L
        for c, s, v in terms:
            ser = series(v, L)
            for i in range(L - s):
                tot[i + s] += c * ser[i]
        zero = all(t == 0 for t in tot)
        out.append(f"  identity needs y^0..y^{int(need) - 1} (ORD at infinity > -B = {-B}); checked y^0..y^{L - 1}: all zero = {zero}")
        allok &= zero and tot_ok
    out.append(f"ALL FOUR IDENTITIES PROVED (given T1 and the cited theorems): {allok}")
    out.append(f"time {time.time() - T0:.1f} s")
    print("\n".join(out))


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def phi(n):
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)


def primes(n):
    ps, p = [], 2
    while n > 1:
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return ps


if __name__ == "__main__":
    main()
