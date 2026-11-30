#!/usr/bin/env python3
"""H11 round 2: independent algorithm via the TAIL form. By Rademacher's theorem S_K - d(n) = -sum_{k>K} term_k, so no big-precision
exact d(n) is needed. K_min(n) = least K with |T_K'|<1/2 for all K'>=K, T_K' = sum_{K'<k<=K_rig} term_k (+ rigorous tail < 1e-9).
Kl(-1,n;k) via mpf cos at 100 bits with error bound k*2^-90 added as an interval; Bessel via iv. Also K_abs(n): same with |term| (worst-case
coherent signs). Usage: h11_round2.py MODE ... ; modes: cross (compare with h11.py K_min for n<=360), scan START STOP STEP, big n1 n2 ...
Prints JSON lines. Floats only used to state ceil bounds and tail-bound sizes (asserted far from integers / far below 1e-9)."""
import json, math, sys, time
from math import gcd
from mpmath import iv, mp, mpf, cos as mcos, pi as mpi
mp.prec = 100
iv.prec = 160
_kc = {}
def kl(n, k):
    key = (n % k, k)
    if key in _kc: return _kc[key]
    s = mpf(0)
    for x in range(1, k + 1):
        if gcd(x, k) == 1:
            xb = pow(x, -1, k) if k > 1 else 0
            s += mcos(2 * mpi * ((n * x - xb) % k) / k)
    r = iv.mpf(s) + iv.mpf([-1, 1]) * (k * mpf(2) ** -90)
    _kc[key] = r
    return r
def ibes13(x):
    f = math.factorial(13); q = (x / 2) ** 2
    t = (x / 2) ** 13 / f; s = t; j = 0
    while True:
        j += 1; r = q / (j * (j + 13)); t = t * r; s += t
        if r.b < 0.5 and t.b < 1e-30: break
    return s + t * iv.mpf([0, 1])
def term(n, k):
    x = 4 * iv.pi * iv.sqrt(iv.mpf(n)) / k
    return 2 * iv.pi * kl(n, k) / k * iv.mpf(n) ** (-iv.mpf(13) / 2) * ibes13(x)
def tailb(n, K):
    e = 4 * math.pi * math.sqrt(n) / K
    if e > 700: return float('inf')
    return 2 * math.pi * (2 * math.pi) ** 13 * math.exp(e) / math.factorial(13) / (12 * K ** 12)
def krig(n):
    K = 20
    while tailb(n, K) > 1e-10: K += 1 if K < 200 else K // 100
    return K
def kmins(n):
    """returns (Kmin, Kabs, Krig); sums downward from Krig."""
    K = krig(n); assert tailb(n, K) < 1e-9
    T = iv.mpf(0); A = iv.mpf(0)
    km = None; ka = None
    for k in range(K, 0, -1):          # T after adding term_k is the tail sum_{k'>=k} = S-error of S_{k-1}
        t = term(n, k); T += t; A += abs(t)
        if km is None and abs(T).b >= 0.5:   # S_{k-1} not certified within 1/2 -> K_min = k
            km = k
        if ka is None and A.b >= 0.5:
            ka = k
        if km is not None and ka is not None: break
    return (km if km else 1), (ka if ka else 1), K
def bound(n): return math.ceil(8 * math.pi / 13 * math.sqrt(n) / math.log(n))
if __name__ == "__main__":
    mode = sys.argv[1]; t0 = time.time(); out = []
    if mode == "cross":
        for n in range(2, 361):
            km, ka, K = kmins(n); out.append((n, km, ka))
        print(json.dumps({"mode": "cross", "res": out, "seconds": round(time.time() - t0, 1)}))
    else:
        ns = list(range(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))) if mode == "scan" else [int(a) for a in sys.argv[2:]]
        for n in ns:
            km, ka, K = kmins(n); b = 8 * math.pi / 13 * math.sqrt(n) / math.log(n)
            out.append((n, km, ka, bound(n), round(km / b, 4), round(ka / b, 4)))
            if time.time() - t0 > 270: break
        print(json.dumps({"mode": mode, "res": out, "seconds": round(time.time() - t0, 1)}))
