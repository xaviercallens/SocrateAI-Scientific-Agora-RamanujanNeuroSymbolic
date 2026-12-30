"""T5: small search for 'sum of two products' forms of the two components with no closed form, s1 and (1/s)2.

Form tried:  target = eps x^k base * J_i/J_j  +  (period-24 product times +-x^m),  base in {s2/x, (1/s)0, (1/s)1 const part},
with i, j in 1..11, k in -2..2, eps = +-1. A hit is reported when the remainder is +-x^m times a product whose
exponents are periodic mod 24 on the whole range N. Exploratory only. Usage: python -I t5_search.py [N]"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t5_lib import *  # noqa

N = int(sys.argv[1]) if len(sys.argv) > 1 else 150
M = 3 * N + 12
num = prod_form(8, {1: 1, 7: 1}, M)
den = prod_form(8, {3: 1, 5: 1}, M)
GG = mul(num, inv(den, M), M)
GGi = mul(den, inv(num, M), M)
s = [GG[r::3][:N + 4] for r in range(3)]
si = [GGi[r::3][:N + 4] for r in range(3)]
Jp = {r: J_prod(r, N + 4) for r in range(1, 12)}
Jinv = {r: inv(Jp[r], N + 4) for r in range(1, 12)}


def as_product(f):
    nz = [i for i, v in enumerate(f[:N]) if v]
    if not nz:
        return "zero"
    m = nz[0]
    g = f[m:N]
    if g[0] not in (1, -1):
        return None
    sg = g[0]
    g = scal(sg, g)
    e = product_exponents(g, len(g))
    pe = periodic_exponents(e, 24, len(g))
    return None if pe is None else (sg, m, pe)


bases = {"s2/x": s[2][1:] + [0], "(1/s)0": si[0], "s0": s[0]}
targets = {"s1": s[1], "(1/s)2": si[2]}
hits = 0
for tname, tgt in targets.items():
    for bname, base in bases.items():
        for i in range(1, 12):
            for j in range(1, 12):
                if i == j:
                    continue
                prod = mul(mul(base, Jp[i], N + 4), Jinv[j], N + 4)
                for k in range(0, 3):
                    sh = shift(prod, k)
                    for eps in (1, -1):
                        rem = [tgt[n] - eps * sh[n] for n in range(N)]
                        res = as_product(rem)
                        if res is not None:
                            hits += 1
                            print(f"HIT {tname} = {eps:+d} x^{k} {bname} J{i}/J{j} + {res[0]:+d} x^{res[1]} prod {res[2]}")
print(f"search done, N = {N}, hits = {hits}")
