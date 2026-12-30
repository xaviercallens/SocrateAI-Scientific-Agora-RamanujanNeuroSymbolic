"""T6 step 2 (exploration): the numerators theta_num * conj(theta_den) residue by residue, factored with sympy,
and each factor tested for being a single product of period 21. Run: python -I t6_explore.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
from t6poly import *

N = 150
x = sp.Symbol("x")
Jsym = sp.symbols("J1:11")


def tosym(p):
    return sp.Add(*[cf * x**k * sp.Mul(*[Jsym[i]**v for i, v in enumerate(e)]) for (k, e), cf in p.items()])


def fromsym(expr):
    expr = sp.expand(expr)
    out = {}
    for term in sp.Add.make_args(expr):
        cf, rest = term.as_coeff_Mul()
        pw = rest.as_powers_dict()
        k = int(pw.get(x, 0))
        e = tuple(int(pw.get(Jsym[i], 0)) for i in range(10))
        out[(k, e)] = out.get((k, e), 0) + int(cf)
    return out


for a in (1, 2, 3):
    nm = norm(a)
    print(f"norm N_{a} = {pstr(nm)}  -> product? {as_bracket(pseries(nm, N), N)}")
cases = {"R71": (2, 1), "R72": (3, 2), "R73": (1, 3)}
for key, (num, den) in cases.items():
    for label, (nn, dd) in (("s", (num, den)), ("1/s", (den, num))):
        res = numerators(nn, dd)
        for i in range(3):
            f = sp.factor_list(tosym(res[i]))
            print(f"{key} {label} r={i}: numerator = {pstr(res[i])}")
            for fac, mult in f[1]:
                ser = pseries(fromsym(fac), N)
                print(f"     factor {fac} ^{mult}: product? {as_bracket(ser, N)}")
