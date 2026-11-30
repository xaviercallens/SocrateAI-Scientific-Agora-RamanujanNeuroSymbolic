#!/usr/bin/env python3
"""H20: Ramanujan-Machine-style search. GCF  b0 + K_{n>=1} a_n/b_n, b_n=c0+c1 n, a_n=-(d2 n^2+d1 n+d0). Exact integer convergents.
Detect rational limits (denominator<=1000) and square roots of rationals, at tolerance 1e-40, after convergence test."""
import json, time
from fractions import Fraction
t0 = time.time(); NSTEP = 160; TOL = Fraction(1, 10**40)
def convergent(c0, c1, d2, d1, d0, N):
    p2, q2 = 1, 0; p1, q1 = c0, 1          # b_0 = c0 (value of b at n=0)
    out = {}
    for n in range(1, N+1):
        a = -(d2*n*n+d1*n+d0)
        if a == 0: return None
        b = c0+c1*n
        p2, p1 = p1, b*p1+a*p2
        q2, q1 = q1, b*q1+a*q2
        if n in (N-20, N): out[n] = (p1, q1)
    return out
def val(pq): return Fraction(pq[0], pq[1]) if pq[1] else None
def detect(x):
    r = x.limit_denominator(1000)
    if abs(x-r) < TOL: return ("rational", str(r))
    y = (x*x).limit_denominator(1000)
    if abs(x*x-y) < TOL and y > 0: return ("sqrt_of_rational", str(y))
    return None
hits = []; conv = 0; tried = 0; dets = {}
for c1 in (1, 2, 3, 4):
  for c0 in range(0, 5):
    for d2 in range(0, 5):
      for d1 in range(-4, 5):
        for d0 in range(-3, 4):
            if d2 == 0 and d1 == 0 and d0 == 0: continue
            tried += 1
            o = convergent(c0, c1, d2, d1, d0, NSTEP)
            if o is None: continue
            x1, x2 = val(o[NSTEP-20]), val(o[NSTEP])
            if x1 is None or x2 is None or abs(x1-x2) > TOL: continue
            conv += 1
            d = detect(x2)
            if d: hits.append({"c": [c0, c1], "a": [-d2, -d1, -d0], "limit": d})
# control 1: random-ish perturbation of each hit (d0 -> d0+7) should destroy detection
perturbed_survivors = 0
for h in hits:
    c0, c1 = h["c"]; d2, d1, d0 = [-x for x in h["a"]]
    o = convergent(c0, c1, d2, d1, d0+7, NSTEP)
    if o:
        x1, x2 = val(o[NSTEP-20]), val(o[NSTEP])
        if x1 and x2 and abs(x1-x2) <= TOL and detect(x2): perturbed_survivors += 1
# control 2: detector false-positive rate on exact non-rational constants: sqrt(2)+small rational offsets via Fraction approximations at 10^-50 granularity
from math import isqrt
fp = 0
for m in (2, 3, 5, 7, 11):
    approx = Fraction(isqrt(m*10**120), 10**60)       # rigorous floor approximation of sqrt(m)
    x = approx + Fraction(1, 10**9)                   # shifted, must be rejected
    if detect(x): fp += 1
print(json.dumps({"id": "H20", "ok": (perturbed_survivors + fp) == 0, "range": f"b_n=c0+c1 n (c1 1..4,c0 0..4), a_n=-(d2 n^2+d1 n+d0) (d2 0..4,d1 -4..4,d0 -3..3), n<={NSTEP}",
  "cases": tried, "controls_failed": perturbed_survivors + fp, "controls_total": len(hits)+5, "seconds": round(time.time()-t0, 1),
  "detail": {"converged": conv, "hits": len(hits), "perturbed_survivors": perturbed_survivors, "false_positives_on_sqrt_shift": fp,
   "hits_quadratic_a_nonzero_limit": [h for h in hits if h["a"][0] != 0 and h["limit"][1] != "0"][:40]}}))
