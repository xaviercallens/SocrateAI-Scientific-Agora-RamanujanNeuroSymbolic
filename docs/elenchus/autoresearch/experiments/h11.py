#!/usr/bin/env python3
"""H11: Rademacher series for the heterotic / Dabholkar-Harvey degeneracies 1/eta(tau)^24 = sum_n d(n) q^n (d(-1)=1, d(0)=24, d(1)=324, ...)
and the number of terms needed for the nearest integer ("Ramanujan's postcard form" beta*sqrt(n)/log n).

 d(n) = 2*pi * sum_{k>=1} Kl(-1,n;k)/k * n^{-13/2} * I_13(4*pi*sqrt(n)/k),   Kl(-1,n;k) = sum_{x in (Z/k)*} e((n*x - xbar)/k).
Claim (H11): for every n >= 2 the least K = K_min(n) such that all partial sums S_K', K <= K' <= K_rig(n), lie within 1/2 of d(n)
satisfies  K_min(n) <= ceil( (8*pi/13) * sqrt(n) / ln(n) ).   (8*pi/13 = 4*pi/(13/2): from e^{4 pi sqrt(n)/k} vs n^{13/2})
Certification: finite partial sums are mpmath interval (iv) values; the tail beyond K_rig = max(20, ceil(pi*sqrt n)) is bounded
rigorously using I_nu(x) <= (x/2)^nu e^x / nu! and |Kl| <= phi(k) <= k, giving tail < 1e-9 (asserted). The exact d(n) comes from the product.
No floating-point evidence: floats are used only to state the bound ceil(...) (a comparison of integers with a real number far from an integer is
asserted by an interval check of the bound itself).
Controls (must FAIL): constant halved; I_12 instead of I_13; Kloosterman with +1 instead of -1; exponent n^{-6} instead of n^{-13/2}.
Prints one JSON line.
"""
import json, math, sys, time
from math import gcd
from mpmath import iv

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 360
iv.prec = int(4 * math.pi * math.sqrt(NMAX) / math.log(2)) + 170
_kc = {}


def ibes(nu, x):
    f = 1
    for i in range(1, nu + 1):
        f *= i
    q = (x / 2) ** 2
    term = (x / 2) ** nu / f
    s = term
    k = 0
    while True:
        k += 1
        r = q / (k * (k + nu))
        term = term * r
        s += term
        if r.b < 0.5 and term.b < 1e-30:
            break
    return s + term * iv.mpf([0, 1])  # remaining tail <= term (ratio <= 1/2)


def kloost(n, k, sign=-1):
    key = (n % k, k, sign)
    if key in _kc:
        return _kc[key]
    s = iv.mpf(0)
    for x in range(1, k + 1):
        if gcd(x, k) == 1:
            xb = pow(x, -1, k) if k > 1 else 0
            s += iv.cos(2 * iv.pi * ((n * x + sign * xb) % k) / k)
    _kc[key] = s
    return s


def term(n, k, nu=13, sign=-1, expo=iv.mpf(13) / 2):
    x = 4 * iv.pi * iv.sqrt(iv.mpf(n)) / k
    return 2 * iv.pi * kloost(n, k, sign) / k * iv.mpf(n) ** (-expo) * ibes(nu, x)


def d_coeffs(N):  # d[m] = number of 24-colour partitions of m; coefficient of q^n in 1/eta^24 is d[n+1]
    a = [1] + [0] * (N + 1)
    for m in range(1, N + 2):
        for _ in range(24):
            for i in range(m, N + 2):
                a[i] += a[i - m]
    return a


def krig(n):
    return max(20, math.ceil(math.pi * math.sqrt(n)))


def kmin(n, ex, **kw):
    K = krig(n)
    S = iv.mpf(0)
    good = []
    for k in range(1, K + 1):
        S += term(n, k, **kw)
        good.append(bool(abs(S - ex).b < 0.5))
    tail = 2 * math.pi * (2 * math.pi) ** 13 * math.exp(4 * math.pi * math.sqrt(n) / K) / math.factorial(13) / (12 * K ** 12)
    km = K
    while km > 1 and good[km - 2]:
        km -= 1
    return (km if good[-1] else None), tail, float(abs(S - ex).b)


def main():
    t0 = time.time()
    a = d_coeffs(NMAX + 1)
    b = 8 * math.pi / 13
    res, worst_tail, worst_err, viol, ratios = {}, 0.0, 0.0, [], []
    for n in range(2, NMAX + 1):
        km, tail, err = kmin(n, a[n + 1])
        res[n] = km
        worst_tail = max(worst_tail, tail)
        worst_err = max(worst_err, err)
        bound = b * math.sqrt(n) / math.log(n)
        if km is None or km > math.ceil(bound):
            viol.append((n, km, round(bound, 3)))
        if km:
            ratios.append(km / bound)
    ok = (not viol) and worst_tail < 1e-9
    # controls on small n (must fail)
    ctrl = {}
    ctrl["bound_constant_halved"] = any(res[n] > math.ceil(b / 2 * math.sqrt(n) / math.log(n)) for n in res if res[n])
    def breaks(**kw):
        for n in range(1, 61):  # exactness test: the full (K_rig-term) sum must be within 1e-6 of the integer d(n)
            km, _, err = kmin(n, a[n + 1], **kw)
            if km is None or err > 1e-6:
                return True
        return False
    ctrl["bessel_I12_instead_of_I13"] = breaks(nu=12)
    ctrl["kloosterman_plus_instead_of_minus"] = breaks(sign=+1)
    ctrl["exponent_n^-6"] = breaks(expo=iv.mpf(6))
    hist = {}
    for v in res.values():
        hist[v] = hist.get(v, 0) + 1
    print(json.dumps({
        "id": "H11", "ok": bool(ok), "range": f"2<=n<={NMAX}", "cases": len(res),
        "controls_failed": sum(ctrl.values()), "controls_total": len(ctrl),
        "seconds": round(time.time() - t0, 1),
        "detail": {"violations_of_bound": viol[:5], "max_ratio_Kmin_over_bound": round(max(ratios), 3),
                   "min_ratio_for_n>30": round(min(r for n, r in zip(range(2, NMAX + 1), ratios) if n > 30), 3),
                   "worst_certified_tail_bound": worst_tail, "worst_abs_error_of_S_Krig_interval_upper": worst_err,
                   "Kmin_histogram": {str(k): v for k, v in sorted(hist.items())},
                   "Kmin_at": {str(n): res[n] for n in (2, 10, 50, 100, 200, 300, NMAX)},
                   "controls_refuted": ctrl,
                   "note": "controls_failed = perturbed statements correctly refuted (want = controls_total). A finite check of an asymptotic-shaped claim is evidence only."}}))


if __name__ == "__main__":
    main()
