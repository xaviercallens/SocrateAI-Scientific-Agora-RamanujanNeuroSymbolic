#!/usr/bin/env python3
"""H51: Ramanujan (1914) and Chudnovsky 1/pi series gain >= 8 resp. >= 14 correct digits per term.
 R: 1/pi = (2 sqrt2/9801) sum (4n)!(1103+26390n)/((n!)^4 396^(4n))
 C: 1/pi = 12 sum (-1)^n (6n)!(13591409+545140134n)/((3n)!(n!)^3 640320^(3n+3/2))
Exact: pi by Machin with integer arithmetic (rigorous truncation bound), sqrt by isqrt, partial sums Fractions.
Claim: digits(N) >= 8N-1 (R, N<=45) and >= 14N-2 (C, N<=28). Controls: changed constants give far fewer digits."""
import json, time
from fractions import Fraction as Fr
from math import factorial as F, isqrt
t0 = time.time(); D = 700; G = 10**(D+20)
def arctan_inv(x):   # integer-scaled arctan(1/x)*G, truncation error < 1 unit per term, ~D digits
    s = 0; p = G//x; k = 0; x2 = x*x
    while p:
        s += p//(2*k+1) if k % 2 == 0 else -(p//(2*k+1)); p //= x2; k += 1
    return s
PI = Fr(16*arctan_inv(5)-4*arctan_inv(239), G)     # error << 10^-(D+10) (checked below by leading digits)
assert str(int(PI*10**30)) == "3141592653589793238462643383279"
SQ2 = Fr(isqrt(2*10**(2*(D+20))), 10**(D+20))        # sqrt2 within 1e-(D+20)
def digits(err):
    if err == 0: return D
    k = 0; e10 = Fr(1, 10)
    while err < e10 and k < D: k += 1; e10 /= 10
    return k
def ram(N, c0=1103, c1=26390, base=396):
    S = sum(Fr(F(4*n)*(c0+c1*n), F(n)**4*base**(4*n)) for n in range(N))
    return Fr(9801, 2)/(SQ2*S)                       # approx pi
def chud(N, c0=13591409, c1=545140134, base=640320):
    S = sum(Fr((-1)**n*F(6*n)*(c0+c1*n), F(3*n)*F(n)**3*base**(3*n)) for n in range(N))
    # pi = 1/(12 S / base^(3/2)) = base^(3/2)/(12 S),  base^(3/2) = 640320*sqrt(640320)
    r = Fr(isqrt(base*10**(2*(D+20))), 10**(D+20))
    return base*r/(12*S)
gains_r = {N: digits(abs(ram(N)-PI)) for N in (1, 2, 5, 10, 20, 40, 45)}
gains_c = {N: digits(abs(chud(N)-PI)) for N in (1, 2, 5, 10, 20, 28)}
ok = all(g >= 8*N-1 for N, g in gains_r.items()) and all(g >= 14*N-2 for N, g in gains_c.items())
ctrl = {"R 1104": digits(abs(ram(20, c0=1104)-PI)), "R 26391": digits(abs(ram(20, c1=26391)-PI)), "R base 397": digits(abs(ram(20, base=397)-PI)),
        "C 13591410": digits(abs(chud(10, c0=13591410)-PI)), "C 545140135": digits(abs(chud(10, c1=545140135)-PI))}
cf = sum(1 for k, v in ctrl.items() if v >= (8*20-1 if k.startswith('R') else 14*10-2))   # control must fall below the claimed digit bound
print(json.dumps({"id": "H51", "ok": ok, "range": "R: N<=45 terms (<=%d digits), C: N<=28 (<=%d digits), pi to %d digits" % (gains_r[45], gains_c[28], D),
  "cases": len(gains_r)+len(gains_c), "controls_failed": cf, "controls_total": len(ctrl), "seconds": round(time.time()-t0, 1),
  "detail": {"ramanujan_digits_by_terms": gains_r, "chudnovsky_digits_by_terms": gains_c, "control_digits": ctrl}}))
