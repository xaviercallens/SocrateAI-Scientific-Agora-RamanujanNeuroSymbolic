#!/usr/bin/env python3
"""H50: Apery-type continued fraction  6/zeta(3) = b_0 + K_{n>=1}( -n^6 / b_n ),  b_n = 34n^3+51n^2+27n+5.
Exact Fraction convergents f_N vs an independent rigorous enclosure of zeta(3):
zeta(3) = (5/2) sum_{k>=1} (-1)^(k-1) / (k^3 C(2k,k)) (alternating, decreasing: |remainder| <= first omitted term).
Report digits of agreement; check agreement >= 3N digits; controls change constants."""
import json, time
from fractions import Fraction as Fr
from math import comb
t0 = time.time(); M = 450
S = sum(Fr((-1)**(k-1), k**3*comb(2*k, k)) for k in range(1, M+1))
tail = Fr(1, (M+1)**3*comb(2*M+2, M+1))
z_lo = Fr(5, 2)*(S - tail); z_hi = Fr(5, 2)*(S + tail)
tgt_lo, tgt_hi = 6/z_hi, 6/z_lo      # enclosure of 6/zeta(3) (Fractions)
def conv(N, b, a):
    f = Fr(b(N))
    for n in range(N, 0, -1):
        f = b(n-1) + Fr(a(n))/f
    return f
b0 = lambda n: 34*n**3+51*n**2+27*n+5
a0 = lambda n: -n**6
def digits(f, lo, hi):
    mid = (lo+hi)/2; e = abs(f-mid) - (hi-lo)/2
    if e <= 0: return 10**9
    # floor(-log10 e)
    k = 0
    while e < Fr(1, 10**(k+1)) and k < 2000: k += 1
    return k
res = {}
Ns = [5, 10, 20, 40, 80, 85]
res["main"] = {N: digits(conv(N, b0, a0), tgt_lo, tgt_hi) for N in Ns}
ok = all(res["main"][N] >= int(3*N) for N in Ns)
# controls: each must NOT converge to 6/zeta(3) (digits at N=80 tiny or divergence)
ctrl = {
 "b0=6": digits(conv(80, lambda n: 6 if n == 0 else b0(n), a0), tgt_lo, tgt_hi),
 "a_n=-n^5": digits(conv(80, b0, lambda n: -n**5), tgt_lo, tgt_hi),
 "b_n 34n^3+51n^2+27n+6": digits(conv(80, lambda n: b0(n)+1, a0), tgt_lo, tgt_hi),
 "a_n=+n^6": digits(conv(80, b0, lambda n: n**6), tgt_lo, tgt_hi),
}
cf = sum(1 for v in ctrl.values() if v >= 20)
W = tgt_hi-tgt_lo; wl = 0
while W < Fr(1, 10**(wl+1)): wl += 1
print(json.dumps({"id": "H50", "ok": ok, "range": "N<=85 convergents; enclosure width <1e-%d" % wl,
  "cases": len(Ns), "controls_failed": cf, "controls_total": len(ctrl), "seconds": round(time.time()-t0, 1),
  "detail": {"digits_of_agreement_by_N": res["main"], "control_digits_at_N80": ctrl}}))
