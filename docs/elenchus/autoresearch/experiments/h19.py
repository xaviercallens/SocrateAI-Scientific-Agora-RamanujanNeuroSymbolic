#!/usr/bin/env python3
"""H19: Zagier-type search. (n+1)^2 u_{n+1} = (A n^2 + A n + lam) u_n - B n^2 u_{n-1}, u_0=1. Integer u_0..u_NT."""
import json, time
t0 = time.time(); NT = 40
def integral(A, B, lam, NT=NT):
    prev, cur = 0, 1; seq = [1]
    for n in range(0, NT):
        num = (A*n*n+A*n+lam)*cur - B*n*n*prev
        d = (n+1)**2
        if num % d: return None
        prev, cur = cur, num//d; seq.append(cur)
    return seq
hits = []; tried = 0
for A in range(1, 31):
    for B in range(-150, 151):
        for lam in range(1, 13):
            tried += 1
            s = integral(A, B, lam)
            if s is not None: hits.append((A, B, lam))
zagier = {(7, -8, 2), (9, 27, 3), (10, 9, 3), (11, -1, 3), (12, 32, 4), (17, 72, 6)}
# Zagier's table, sign convention of this script checked below: report which of the six are found
found_six = sorted(zagier & set(hits))
nonzero = [h for h in hits if h[1] != 0]
# controls: perturb each found triple's lambda by +1 / B by +1 must lose integrality (counted as failing control if it survives)
surv = sum(1 for (A, B, l) in found_six if integral(A, B, l+1) is not None or integral(A, B+1, l) is not None)
# deeper test of the survivors: integrality to 150 terms
deep = [h for h in nonzero if integral(*h, NT=150) is not None]
from math import gcd
def primitive(h):
    A, B, l = h
    for c in range(max(abs(A), 1), 1, -1):
        if A % c == 0 and l % c == 0 and B % (c*c) == 0: return (A//c, B//(c*c), l//c)
    return h
prim = sorted({primitive(h) for h in nonzero})
degenerate = [h for h in prim if h[0]**2 == 4*h[1]]
zprim = {primitive(z) for z in zagier}
extra = [h for h in prim if h not in zprim and h not in degenerate]
print(json.dumps({"id": "H19", "ok": set(found_six) == zagier and not extra, "range": f"1<=A<=30, |B|<=150, 1<=lam<=12, u integral to n={NT}", "cases": tried,
 "controls_failed": surv, "controls_total": max(1, len(found_six)), "seconds": round(time.time()-t0, 1),
 "detail": {"primitive_hits": prim, "primitive_degenerate_A2_eq_4B": degenerate, "primitive_unexplained": extra, "hits_total": len(hits), "found_of_zagier_six": found_six, "hits_B_nonzero_integral_to_150": deep,
            "hits_B_zero": [h for h in hits if h[1] == 0][:20]}}))
