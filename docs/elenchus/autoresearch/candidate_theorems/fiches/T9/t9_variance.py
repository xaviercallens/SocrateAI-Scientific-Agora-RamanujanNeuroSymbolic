#!/usr/bin/env python3
"""T9 (H42) -- controle de la lecture << crank = rang + bruit >>.
Si M(.,n)/p(n) ~ f * (bruit de variance V), alors D ~ p (V/2) f'' ; avec f(m) = (beta/4) sech^2(beta m/2)
cela redonne D ~ p beta^2 S(beta m) exactement quand V = 2/beta = 2 sqrt(6n)/pi.
On calcule exactement V(n) = sum_m m^2 (M(m,n) - N(m,n)) / p(n) (= 2 spt(n)/p(n) par Andrews/Dyson,
non utilise ici : calcul direct) et on le compare a 2/beta."""
import math, os, sys
from fractions import Fraction
here = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], "6000", "0"]
src = open(os.path.join(here, "t9_numerique.py"), encoding="utf8").read().split("# ---- 1. enumeration brute")[0]
ns = {"__file__": os.path.join(here, "t9_numerique.py")}; exec(src, ns)
D, dnum, p = ns["D"], ns["dnum"], ns["p"]
print("   n    V(n) = sum m^2 D / p     2/beta     rapport    (rapport-1)*sqrt(n)")
for n in (100, 500, 1000, 2000, 4000, 6000):
    tot = 0
    for m in range(1, n + 1):
        tot += 2 * m * m * D(m, n, dnum(m, n))      # m et -m
    V = float(Fraction(tot, p[n])); ref = 2 * math.sqrt(6 * n) / math.pi
    print(f"{n:6d} {V:18.4f} {ref:12.4f} {V/ref:10.6f} {(V/ref-1)*math.sqrt(n):10.4f}")
