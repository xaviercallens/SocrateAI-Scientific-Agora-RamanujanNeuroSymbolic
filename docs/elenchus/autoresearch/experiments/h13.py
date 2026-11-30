#!/usr/bin/env python3
"""H13 (calibration, known theorem): Andrews-Dragonette formula for the third-order mock theta function f(q) = 1 + sum_{n>=1} alpha(n) q^n,
proved by Bringmann-Ono (Invent. Math. 165 (2006)):
  alpha(n) = pi (24n-1)^{-1/4} sum_{k>=1} (-1)^{floor((k+1)/2)} A_{2k}(n - k(1+(-1)^k)/4) / k * I_{1/2}( pi sqrt(24n-1) / (12k) ),
  A_c(m) = sum_{h mod c, (h,c)=1} exp(pi i s(h,c) - 2 pi i m h / c),   s = Dedekind sum (exact Fraction),  I_{1/2}(x) = sqrt(2/(pi x)) sinh x.
Claim (H13): with K = 40 terms, the interval value S_K(n) lies strictly within 1/2 of the exact integer alpha(n) for every 1 <= n <= N,
(the series converges only conditionally, so no tail bound is certified: this is a statement about the finite sum S_40, certified by mpmath
interval arithmetic; the exact alpha(n) comes from the defining q-series). Reports K_min(n) (smallest K s.t. all K'>=K up to 40 round correctly).
Controls (must FAIL): sign factor dropped; shift m=n; prefactor exponent -1/2; argument pi sqrt(24n-1)/(6k).
Prints one JSON line.
"""
import json, sys, time
from fractions import Fraction
from math import gcd, floor
from mpmath import iv

N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
KM = 40
iv.prec = 160


def f_series(M):
    def div1(a, m, s):
        b = list(a)
        for i in range(m, M):
            b[i] -= s * b[i - m]
        return b
    tot = [0] * M
    n = 0
    while n * n < M:
        a = [0] * M
        a[n * n] = 1
        for k in range(1, n + 1):
            a = div1(div1(a, k, +1), k, +1)
        tot = [x + y for x, y in zip(tot, a)]
        n += 1
    return tot


def saw(x):
    return Fraction(0) if x.denominator == 1 else x - floor(x) - Fraction(1, 2)


_ded = {}


def ded(h, k):
    if (h, k) not in _ded:
        _ded[(h, k)] = sum((saw(Fraction(r, k)) * saw(Fraction(h * r, k)) for r in range(1, k)), Fraction(0))
    return _ded[(h, k)]


_om = {}
_Ac = {}


def A(kk, m):
    key = (kk, m % kk)
    if key in _Ac:
        return _Ac[key]
    if kk not in _om:
        _om[kk] = [(h, iv.mpf(ded(h, kk).numerator) / ded(h, kk).denominator) for h in range(1, kk + 1) if gcd(h, kk) == 1]
    s = iv.mpf(0)
    for h, sd in _om[kk]:
        s += iv.cos(iv.pi * (sd - 2 * iv.mpf((m * h) % kk) / kk))
    _Ac[key] = s
    return s


def partials(n, K, variant="true"):
    tot = iv.mpf(0)
    out = []
    for k in range(1, K + 1):
        m = n - (k * (1 + (-1) ** k)) // 4 if variant != "shift" else n
        sign = (-1) ** ((k + 1) // 2) if variant != "nosign" else 1
        arg = iv.pi * iv.sqrt(iv.mpf(24 * n - 1)) / (12 * k if variant != "arg" else 6 * k)
        I = iv.sqrt(2 / (iv.pi * arg)) * ((iv.exp(arg) - iv.exp(-arg)) / 2)
        tot += sign * A(2 * k, m) / k * I
        pref = iv.pi * iv.mpf(24 * n - 1) ** (iv.mpf(-0.25) if variant != "pref" else iv.mpf(-0.5))
        out.append(pref * tot)
    return out


def main():
    t0 = time.time()
    f = f_series(N + 1)
    fails, kmins, worst = [], {}, 0.0
    for n in range(1, N + 1):
        P = partials(n, KM)
        ok = [bool(abs(P[k] - f[n]).b < 0.5) for k in range(KM)]
        worst = max(worst, float(abs(P[-1] - f[n]).b))
        if not ok[-1]:
            fails.append(n)
            continue
        km = KM
        while km > 1 and ok[km - 2]:
            km -= 1
        kmins[n] = km
    ctrl = {}
    for v in ("nosign", "shift", "pref", "arg"):
        bad = False
        for n in range(1, 61):
            if not abs(partials(n, 16, v)[-1] - f[n]).b < 0.5:
                bad = True
                break
        ctrl["variant_" + v] = bad
    hist = {}
    for v in kmins.values():
        hist[v] = hist.get(v, 0) + 1
    print(json.dumps({
        "id": "H13", "ok": not fails, "range": f"1<=n<={N}, K={KM}", "cases": N,
        "controls_failed": sum(ctrl.values()), "controls_total": len(ctrl), "seconds": round(time.time() - t0, 1),
        "detail": {"failures": fails[:10], "max_abs_error_upper_bound_at_K40": round(worst, 4),
                   "Kmin_max": max(kmins.values()), "Kmin_histogram": {str(k): v for k, v in sorted(hist.items())},
                   "controls_refuted": ctrl,
                   "note": "controls_failed = perturbed statements correctly refuted (want = controls_total). Known theorem (Bringmann-Ono 2006); "
                           "this only checks the normalisation and the partial sums."}}))


if __name__ == "__main__":
    main()
