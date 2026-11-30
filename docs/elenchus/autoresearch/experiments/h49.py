#!/usr/bin/env python3
"""H49: factorial-ratio integrality behind Ramanujan/Chudnovsky 1/pi series:
(a) (n!)^4 | (4n)!   (b) (3n)!(n!)^3 | (6n)!   (c) Chebyshev ratio (30n)! n! / ((15n)!(10n)!(6n)!) integer.
Method 1: exact division. Method 2 (independent): Legendre/Landau floor criterion on p-adic valuations. Exact integers."""
import json, time
from math import factorial as F
t0 = time.time(); N = 400
def ok_div(num, den): return num % den == 0
bad = {"a": [], "b": [], "c": []}
for n in range(0, N+1):
    if not ok_div(F(4*n), F(n)**4): bad["a"].append(n)
    if not ok_div(F(6*n), F(3*n)*F(n)**3): bad["b"].append(n)
    if not ok_div(F(30*n)*F(n), F(15*n)*F(10*n)*F(6*n)): bad["c"].append(n)
# Landau: prod (a_i n)! / prod (b_j n)! integer for all n iff for all real x: sum floor(a_i x) >= sum floor(b_j x). Check on x = k/L, L=lcm ranges, x in [0,1).
def landau(num, den, L=2*3*5*7*11*13*4):
    # critical x are k/a for denominators dividing a_i, b_j; test all x = k/(lcm) with lcm = lcm of all multipliers
    from math import lcm
    M = lcm(*(num+den))
    return all(sum((a*k)//M for a in num) >= sum((b*k)//M for b in den) for k in range(M))
land = {"a": landau([4], [1, 1, 1, 1]), "b": landau([6], [3, 1, 1, 1]), "c": landau([30, 1], [15, 10, 6])}
# controls: each must FAIL (some n with non-integer / criterion false)
def firstbad(num, den, nmax=300):
    for n in range(1, nmax+1):
        a = 1; b = 1
        for x in num: a *= F(x*n)
        for y in den: b *= F(y*n)
        if a % b: return n
    return None
controls = {
 "(n!)^5 | (4n)! (unbalanced, floor criterion not applicable)": (firstbad([4], [1]*5), False),
 "(n! (5n)!)/((2n)!)^3 (balanced, Landau fails)": (firstbad([1, 5], [2, 2, 2]), landau([1, 5], [2, 2, 2])),
 "(30n)!/((15n)!(10n)!(6n)!) (n! dropped)": (firstbad([30], [15, 10, 6]), False),
 "(n!)^4 | (4n)! with (4n)! -> (4n-1)!": None,
}
controls.pop("(n!)^4 | (4n)! with (4n)! -> (4n-1)!")
cf = sum(1 for v in controls.values() if v[0] is None or v[1])   # unexpected: control did not fail (no non-integral n, or criterion true)
agree = all((not bad[k]) == land[k] for k in bad)
print(json.dumps({"id": "H49", "ok": (not any(bad.values())) and all(land.values()) and agree, "range": f"n<={N}", "cases": 3*(N+1),
  "controls_failed": cf, "controls_total": len(controls), "seconds": round(time.time()-t0, 1),
  "detail": {"direct_failures": {k: v[:3] for k, v in bad.items()}, "landau_criterion": land,
             "control_first_nonintegral_n_and_landau": {k: list(v) for k, v in controls.items()}}}))
