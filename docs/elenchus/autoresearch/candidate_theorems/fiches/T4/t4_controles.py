#!/usr/bin/env python3
"""Controls for t4_preuve_modulaire.py.
 (a) the cusp / order machinery reproduces the worked example of Frye-Garvan (arXiv:1807.08051, eq. (2.18)-(2.19),
     level 25): their ORD lists and B = -9;
 (b) the transcription of T1 used in the proof gives the true 3-dissection components of u = H/G, and the
     closed forms give the true 6-dissection components (direct series, to q^1800 / x^300);
 (c) perturbed closed forms (coefficient negated; one power of x later; one more factor) are REJECTED by the same
     identity check (the coefficients below the bound are not all zero).
Run:  python -I t4_controles.py"""
import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("pm", os.path.join(HERE, "t4_preuve_modulaire.py"))
pm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pm)

out = []
# ---------------- (a) Frye-Garvan level 25 --------------------------------------------------------
pm.M = 25
N = 25
f1 = [0] + [1] * 24                       # eta(tau)/eta(25 tau): every residue except 0
f2 = [0] * 25
f2[10] = f2[15] = 1
f2[5] = f2[20] = -1                       # eta_{25;10}/eta_{25;5}
f3 = [-k for k in f2]
rs = [pm.geta(v) for v in (f1, f2, f3)]
C = pm.cusps(N)
# their cusp order: oo, 0, 1/2, ..., we compare multisets of (width, ORD) and B
isinf = lambda a, c: c % N == 0 and a % N in (1, N - 1)
B = 0
for a, c in C:
    if isinf(a, c):
        continue
    w = pm.width(c, N)
    B += min([w * pm.ordc(r, a, c) for r in rs] + [0])
ords1 = sorted(pm.width(c, N) * pm.ordc(rs[0], a, c) for a, c in C)
paper1 = sorted([-1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, -1, 0, 0, -1, 0, -1, -1, 0, -1, -1, 0, -1, -1, -1])
ords2 = sorted(pm.width(c, N) * pm.ordc(rs[1], a, c) for a, c in C)
paper2 = sorted([-1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, -1, -1, 0, 1, 1, 0, -1, -1, 1])
out.append(f"(a) Gamma_1(25): {len(C)} cusps (paper 28); ORDS f1 as multiset = paper: {ords1 == paper1}; "
           f"ORDS f2 = paper: {ords2 == paper2}; B = {B} (paper -9)")
pm.M = 60

# ---------------- (b) T1 transcription and closed forms against u = N/T directly -----------------
LQ = 1800


def ser_q(res, mod, L):
    v = [0] * mod
    for r in res:
        v[r] += 1
    pm.M = mod
    s = pm.series(v, L)
    pm.M = 60
    return s


def mul(a, b, L):
    c = [0] * L
    for i, x in enumerate(a[:L]):
        if x:
            for j in range(L - i):
                c[i + j] += x * b[j]
    return c


def inv(a, L):
    b = [0] * L
    b[0] = 1
    for m in range(1, L):
        b[m] = -sum(a[k] * b[m - k] for k in range(1, m + 1))
    return b


Nq = ser_q([1, 4], 5, LQ)                 # (q, q^4; q^5)
Tq = ser_q([2, 3], 5, LQ)                 # (q^2, q^3; q^5)
u = mul(Nq, inv(Tq, LQ), LQ)
ui = mul(Tq, inv(Nq, LQ), LQ)
Ly = LQ // 3


def piece(terms, L):
    tot = [F(0)] * L
    for c, s, v in terms:
        ser = pm.series(v, L)
        for i in range(L - s):
            tot[i + s] += c * ser[i]
    return tot


ok = (piece(pm.A0, Ly) == u[0::3][:Ly] and piece(pm.A2, Ly) == u[2::3][:Ly]
      and piece(pm.B0, Ly) == ui[0::3][:Ly] and piece(pm.B1, Ly) == ui[1::3][:Ly])
out.append(f"(b) T1 forms A0, A2, B0, B1 (as transcribed) = 3-dissection of u, 1/u to y^{Ly - 1}: {ok}")
Lx = LQ // 6
for key, src, r, e in (("s r=3", u, 3, 1), ("s r=5", u, 5, 1), ("1/s r=1", ui, 1, 0), ("1/s r=3", ui, 3, 1)):
    terms = pm.closed_terms(key, 1)
    # closed_terms gives terms in y (x = y^2); read off even coefficients
    ys = piece(terms, 2 * Lx)
    assert all(ys[i] == 0 for i in range(1, 2 * Lx, 2))
    out.append(f"    closed form {key} = component of the 6-dissection to x^{Lx - 1}: {ys[0::2][:Lx] == src[r::6][:Lx]}")

# ---------------- (c) perturbed closed forms must fail ---------------------------------------------
def check(terms, L=200):
    tot = piece(terms, L)
    return all(t == 0 for t in tot)


for name, base, sign, key, e in (("s r=3", pm.A0, -1, "s r=3", 1), ("s r=5", pm.A2, -1, "s r=5", 1),
                                 ("1/s r=1", pm.B1, 1, "1/s r=1", 0), ("1/s r=3", pm.B0, -1, "1/s r=3", 1)):
    cl = pm.closed_terms(key, -2)
    good = pm.even_odd_terms(base, sign) + [(c, s + e, v) for c, s, v in cl]
    neg = pm.even_odd_terms(base, sign) + [(-c if i == 0 else c, s + e, v) for i, (c, s, v) in enumerate(cl)]
    later = pm.even_odd_terms(base, sign) + [(c, s + e + (2 if i == len(cl) - 1 else 0), v) for i, (c, s, v) in enumerate(cl)]
    extra = []
    for i, (c, s, v) in enumerate(cl):
        w = list(v)
        if i == 0:
            w[2] += 1
            w[58] += 1                     # one more factor (x; x^30)(x^29; x^30) in y
        extra.append((c, s + e, w))
    extra = pm.even_odd_terms(base, sign) + extra
    out.append(f"(c) {name}: true form vanishes {check(good)}; negated {check(neg)}; one power of x later "
               f"{check(later)}; one more factor {check(extra)}  (expected True, False, False, False)")
print("\n".join(out))
