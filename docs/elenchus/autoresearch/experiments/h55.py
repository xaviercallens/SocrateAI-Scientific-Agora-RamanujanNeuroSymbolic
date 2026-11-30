#!/usr/bin/env python3
"""H55: two polynomial identities over Z[a,b]:
 (R) Ramanujan:  (3a^2+5ab-5b^2)^3 + (4a^2-4ab+6b^2)^3 + (5a^2-5ab-3b^2)^3 = (6a^2-4ab+4b^2)^3   [3^3+4^3+5^3=6^3 at a=1,b=0]
 (E) Euler, s=a^2+3b^2:  x^3+y^3 = z^3+w^3 with x=1-(a-3b)s, y=(a+3b)s-1, z=s^2-(a-3b), w=(a+3b)-s^2.
Exact symbolic expansion (sympy, Z[a,b]) + exact integer evaluation on a grid. Controls: perturbed coefficients/signs/exponents must NOT vanish."""
import json, time, itertools
import sympy as sp
t0 = time.time()
a, b = sp.symbols('a b')
R = lambda c: (3*a**2+5*a*b-5*b**2)**3+(4*a**2-4*a*b+6*b**2)**3+(5*a**2-5*a*b-3*b**2)**3-(6*a**2-4*a*b+4*b**2)**3
s = a**2+3*b**2
x = 1-(a-3*b)*s; y = (a+3*b)*s-1; z = s**2-(a-3*b); w = (a+3*b)-s**2
Eu = x**3+y**3-z**3-w**3
symR = sp.expand(R(0)) == 0; symE = sp.expand(Eu) == 0
# grid evaluation, exact ints
grid = range(-30, 31); bad = 0; cnt = 0
for av, bv in itertools.product(grid, grid):
    cnt += 1
    r = (3*av*av+5*av*bv-5*bv*bv)**3+(4*av*av-4*av*bv+6*bv*bv)**3+(5*av*av-5*av*bv-3*bv*bv)**3-(6*av*av-4*av*bv+4*bv*bv)**3
    sv = av*av+3*bv*bv; X = 1-(av-3*bv)*sv; Y = (av+3*bv)*sv-1; Z = sv*sv-(av-3*bv); W = (av+3*bv)-sv*sv
    if r != 0 or X**3+Y**3 != Z**3+W**3: bad += 1
# controls: perturbed identities must have a nonzero expansion
ctrl_expr = {
 "R coeff 5ab->6ab": (3*a**2+6*a*b-5*b**2)**3+(4*a**2-4*a*b+6*b**2)**3+(5*a**2-5*a*b-3*b**2)**3-(6*a**2-4*a*b+4*b**2)**3,
 "R rhs 6a^2->7a^2": (3*a**2+5*a*b-5*b**2)**3+(4*a**2-4*a*b+6*b**2)**3+(5*a**2-5*a*b-3*b**2)**3-(7*a**2-4*a*b+4*b**2)**3,
 "R sign +3 cubes with minus 4th": (3*a**2+5*a*b-5*b**2)**3+(4*a**2-4*a*b+6*b**2)**3-(5*a**2-5*a*b-3*b**2)**3-(6*a**2-4*a*b+4*b**2)**3,
 "E w sign": x**3+y**3-z**3+w**3,
 "E s=a^2+2b^2": (lambda s2: (1-(a-3*b)*s2)**3+((a+3*b)*s2-1)**3-(s2**2-(a-3*b))**3-((a+3*b)-s2**2)**3)(a**2+2*b**2),
}
ctrl_nonzero = {k: sp.expand(v) != 0 for k, v in ctrl_expr.items()}
cf = sum(1 for v in ctrl_nonzero.values() if not v)
print(json.dumps({"id": "H55", "ok": symR and symE and bad == 0, "range": "symbolic over Z[a,b]; grid |a|,|b|<=30", "cases": cnt, "controls_failed": cf, "controls_total": len(ctrl_nonzero),
  "seconds": round(time.time()-t0, 1), "detail": {"ramanujan_cubic_symbolic_zero": symR, "euler_symbolic_zero": symE, "grid_failures": bad, "controls_nonzero": ctrl_nonzero,
  "note": "identities are exact polynomial identities (proof by expansion), not finite evidence"}}))
