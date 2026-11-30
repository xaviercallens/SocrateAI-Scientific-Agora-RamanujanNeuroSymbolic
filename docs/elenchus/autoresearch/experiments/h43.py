#!/usr/bin/env python3
"""H43: crank equidistribution on Ramanujan progressions beyond the primes 5, 7, 11.
Claim (EXPECTED FALSE, pre-registered as a stress test of the Garvan / Dyson picture): for t in {25, 35, 49, 55, 77, 121}, with d_t the
inverse of 24 mod t, the crank classes are equidistributed: M(r,t,t*n+d_t) = p(t*n+d_t)/t for all r mod t and all n >= 0
(M(r,t,n) = number of partitions of n with crank = r mod t).
Calibration (must hold): t = 5, 7, 11. Calibration (must fail): t = 13, 17, 19.
Also: the same statement for Dyson rank, t = 5, 7 (holds: Atkin-Swinnerton-Dyer), t = 11 (fails), t = 25 (fails).
Crank via (1/(q)_inf) sum_k (-1)^(k-1) q^(k(k-1)/2 + k|m|)(1-q^k) (n >= 2); rank similarly with q^(k(3k-1)/2). Exact integers. One JSON line."""
import json, sys, time
from math import gcd
t0 = time.time()
N = 900
p = [0] * (N + 1); p[0] = 1
for n in range(1, N + 1):
    s = 0; k = 1
    while True:
        g = k * (3 * k - 1) // 2
        if g > n: break
        sg = 1 if k % 2 else -1
        s += sg * p[n - g]
        g2 = k * (3 * k + 1) // 2
        if g2 <= n: s += sg * p[n - g2]
        k += 1
    p[n] = s

def row(n, kind):
    r = []
    for m in range(0, n + 1):
        s = 0; k = 1
        while True:
            e = (k * (3 * k - 1) // 2 if kind == 'r' else k * (k - 1) // 2) + k * m
            if e > n: break
            s += (-1) ** (k - 1) * (p[n - e] - (p[n - e - k] if n - e - k >= 0 else 0))
            k += 1
        r.append(s)
    return r

def dist(n, t, kind):
    r = row(n, kind); cnt = [0] * t
    for m, v in enumerate(r):
        cnt[m % t] += v
        if m: cnt[(-m) % t] += v
    return cnt

def equid(n, t, kind):
    c = dist(n, t, kind)
    assert sum(c) == p[n]
    return len(set(c)) == 1

def test(t, kind, nmax_terms=3):
    d = pow(24, -1, t)
    out = []
    j = 0
    while len(out) < nmax_terms:
        n = d + t * j; j += 1
        if n < 2: continue
        if n > N: break
        out.append((n, equid(n, t, kind)))
    return out

claims = {}
for t in (25, 35, 49, 55, 77, 121):
    claims[t] = test(t, 'c')
calib_hold = {t: test(t, 'c') for t in (5, 7, 11)}
calib_fail = {t: test(t, 'c') for t in (13, 17, 19)}
rank_res = {t: test(t, 'r') for t in (5, 7, 11, 25)}
# first counterexample, exact
n0 = 24; c24 = dist(24, 25, 'c')
cases = sum(len(v) for d_ in (claims, calib_hold, calib_fail, rank_res) for v in d_.values())
claim_false = all(not all(b for _, b in v) for v in claims.values())
calib_ok = all(all(b for _, b in v) for v in calib_hold.values()) and all(not all(b for _, b in v) for v in calib_fail.values())
rank_ok = all(b for _, b in rank_res[5]) and all(b for _, b in rank_res[7]) and not all(b for _, b in rank_res[11]) and not all(b for _, b in rank_res[25])
# independent check of crank counts for n = 24 by brute-force enumeration
def parts(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    for f in range(min(n, mx), 0, -1):
        for r in parts(n - f, f): yield (f,) + r
def crank(l):
    w = sum(1 for x in l if x == 1)
    if w == 0: return l[0]
    return sum(1 for x in l if x > w) - w
cc = [0] * 25
for l in parts(24): cc[crank(l) % 25] += 1
bf = cc == c24
ctrl_expected_fail = [not all(bb for _, bb in calib_fail[t]) for t in (13, 17, 19)] + [not all(bb for _, bb in rank_res[t]) for t in (11, 25)]
out = {"id": "H43", "ok": claim_false and calib_ok and rank_ok and bf, "range": "n<=%d" % N, "cases": cases,
       "controls_failed": sum(ctrl_expected_fail), "controls_total": len(ctrl_expected_fail), "seconds": round(time.time() - t0, 1),
       "detail": {"claim_equidistributed_per_t": {t: [bb for _, bb in v] for t, v in claims.items()},
                  "calibration_hold_5_7_11_must_be_true": {t: [bb for _, bb in v] for t, v in calib_hold.items()},
                  "control_fail_13_17_19": {t: [bb for _, bb in v] for t, v in calib_fail.items()},
                  "rank_5_7_must_hold_11_25_must_fail": {t: [bb for _, bb in v] for t, v in rank_res.items()},
                  "counterexample_n24_t25_class_counts": c24, "p24": p[24], "p24_over_25": p[24] // 25,
                  "bruteforce_enumeration_agrees": bf}}
print(json.dumps(out))
