#!/usr/bin/env python3
"""H16: gcd_n (a_k(n) - sigma_{k-1}(n)) = numerator(|B_k/(2k)|) for k in {12,16,18,20,22,26}. Exact."""
import json, time
from math import gcd
from fractions import Fraction
from sympy import bernoulli, factorint
t0 = time.time(); N = 400

def sigma(n, s): return sum(d**s for d in range(1, n+1) if n % d == 0)
def mul(a, b):
    c = [0]*N
    for i, x in enumerate(a):
        if x:
            for j in range(N-i): c[i+j] += x*b[j]
    return c
def delta():
    # prod (1-q^n)^24 via (q;q)^3 = sum (-1)^k (2k+1) q^{k(k+1)/2}, cubed 8 times by squaring
    t = [0]*N; k = 0
    while k*(k+1)//2 < N: t[k*(k+1)//2] = (-1)**k*(2*k+1); k += 1
    t2 = mul(t, t); t4 = mul(t2, t2); t8 = mul(t4, t4)
    return [0]+t8[:N-1]          # q * prod
S = {s: [0]+[sigma(n, s) for n in range(1, N)] for s in (3, 5, 7, 9, 13)}
def E(k):
    c = {4: 240, 6: -504, 8: 480, 10: -264, 14: -24}[k]
    return [1]+[c*S[k-1][n] for n in range(1, N)]
D = delta()
sig = {}
def sg(s): 
    if s not in sig: sig[s] = [0]+[sigma(n, s) for n in range(1, N)]
    return sig[s]
rows = {}; okall = True
for k, kk in ((12, None), (16, 4), (18, 6), (20, 8), (22, 10), (26, 14)):
    a = D if kk is None else mul(D, E(kk))
    g = 0
    for n in range(1, N): g = gcd(g, a[n]-sg(k-1)[n])
    num = abs(Fraction(int(bernoulli(k).p), int(bernoulli(k).q))/(2*k)).numerator
    ok = (g == num)
    # perturbed control: sigma_{k-3} must NOT give the same modulus
    g2 = 0
    for n in range(1, N): g2 = gcd(g2, a[n]-sg(k-3)[n])
    rows[k] = {"gcd": g, "numerator": int(num), "equal": ok, "gcd_factor": {int(p): e for p, e in factorint(g).items()} if g else None,
               "control_sigma_{k-3}_gcd": g2}
    okall &= ok
ctrl_failed = sum(1 for k, r in rows.items() if r["control_sigma_{k-3}_gcd"] % rows[k]["numerator"] == 0 and r["control_sigma_{k-3}_gcd"] != 0)
print(json.dumps({"id": "H16", "ok": okall, "range": f"n<{N}, weights 12,16,18,20,22,26", "cases": 6*(N-1),
  "controls_failed": ctrl_failed, "controls_total": 6, "seconds": round(time.time()-t0, 2), "detail": rows}))
