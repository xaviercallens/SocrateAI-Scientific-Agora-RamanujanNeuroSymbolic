#!/usr/bin/env python3
"""H61 (round 5), auxiliary, exact, not the experiment: formal consequences of D(u) D(-u/D(u)) = 1 for D = 1 - sum y_k u^k (generic y_k), to order u^8.
Polynomials in y1..y8 as dicts {exponent tuple: Fraction}; series in u as lists."""
from fractions import Fraction as F
NV, U = 8, 8
def padd(a, b, c=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + c * v
        if r[k] == 0: del r[k]
    return r
def pmul(a, b):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            r[k] = r.get(k, 0) + v1 * v2
            if r[k] == 0: del r[k]
    return r
Z = (0,) * NV
ONE = {Z: F(1)}
def var(i):
    e = [0] * NV; e[i - 1] = 1
    return {tuple(e): F(1)}
def smul(a, b):
    r = [dict() for _ in range(U + 1)]
    for i, x in enumerate(a):
        if not x: continue
        for j, y in enumerate(b[:U + 1 - i]):
            if y: r[i + j] = padd(r[i + j], pmul(x, y))
    return r
def sinv(a):
    r = [dict(ONE)] + [dict() for _ in range(U)]
    for d in range(1, U + 1):
        s = {}
        for i in range(1, d + 1):
            if a[i]: s = padd(s, pmul(a[i], r[d - i]))
        r[d] = {k: -v for k, v in s.items()}
    return r
def show(p):
    names = [f"y{i}" for i in range(1, NV + 1)]
    out = []
    for k, v in sorted(p.items()):
        mon = "*".join(f"{n}^{e}" if e > 1 else n for n, e in zip(names, k) if e)
        out.append(f"{'+' if v > 0 else '-'} {abs(v)}{'*' + mon if mon else ''}")
    return " ".join(out) if out else "0"
def subst(p, rules):
    """Substitute y_i -> polynomial for i in rules."""
    r = {}
    for k, v in p.items():
        term = {Z: v}
        for i in range(NV):
            if k[i]:
                base = rules.get(i + 1, var(i + 1))
                for _ in range(k[i]):
                    term = pmul(term, base)
        r = padd(r, term)
    return r
D = [dict(ONE)] + [{k: -v for k, v in var(i).items()} for i in range(1, U + 1)]
Dinv = sinv(D)
v = [dict()] + [{k: -c for k, c in Dinv[d - 1].items()} for d in range(1, U + 1)]   # -u/D(u)
comp = [dict(ONE)] + [dict() for _ in range(U)]
vp = [dict(ONE)] + [dict() for _ in range(U)]
for k in range(1, U + 1):
    vp = smul(vp, v)
    for d in range(U + 1):
        if vp[d]: comp[d] = padd(comp[d], pmul(D[k], vp[d]))
prod = smul(D, comp)
rules = {}
for d in range(1, U + 1):
    c = subst(prod[d], rules)
    print(f"u^{d}:", show(c))
    # solve for the even y_d when it appears linearly with coefficient +-2
    if d % 2 == 0 and c:
        key = tuple(1 if i == d - 1 else 0 for i in range(NV))
        if key in c:
            coef = c[key]
            rest = {k: -w / coef for k, w in c.items() if k != key}
            rules[d] = rest
            print(f"   => y{d} =", show(rest))
