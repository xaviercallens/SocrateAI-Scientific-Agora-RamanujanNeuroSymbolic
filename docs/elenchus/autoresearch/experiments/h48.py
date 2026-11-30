#!/usr/bin/env python3
"""H48: tau(n) is odd iff n is an odd perfect square (n <= N). Exact integers.
tau from Delta = q*(sum (-1)^m (2m+1) q^{m(m+1)/2})^8 (Jacobi), dense*sparse products. Controls: perturbed claims."""
import json, time, math
t0 = time.time(); N = 12000
tm = []; m = 0
while m*(m+1)//2 < N:
    tm.append((m*(m+1)//2, (-1)**m*(2*m+1))); m += 1
P = [0]*N; P[0] = 1
for _ in range(8):
    Q = [0]*N
    for e, c in tm:
        for i in range(N-e):
            v = P[i]
            if v: Q[i+e] += c*v
    P = Q
tau = [0]+P[:N-1]            # tau[n], n=1..N-1
assert tau[1:8] == [1, -24, 252, -1472, 4830, -6048, -16744] and tau[11] == 534612
def sig(k, N):
    s = [0]*N
    for d in range(1, N):
        dk = d**k
        for mm in range(d, N, d): s[mm] += dk
    return s
s11 = sig(11, N)
sq = lambda n: math.isqrt(n)**2 == n
cases = N-1
claim = [n for n in range(1, N) if (tau[n] % 2 == 1) != (n % 2 == 1 and sq(n))]
# independent route 1: for ODD n, tau(n) = sigma_11(n) mod 2 (and sigma_11(n) odd iff n square for odd n); even n: tau even
ind = [n for n in range(1, N) if n % 2 == 1 and (tau[n] - s11[n]) % 2 != 0] + [n for n in range(2, N, 2) if tau[n] % 2]
# independent route 2: Hecke multiplicativity + prime-power recurrence checks the tau table itself
def fac(n):
    f = {}; p = 2
    while p*p <= n:
        while n % p == 0: f[p] = f.get(p, 0)+1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0)+1
    return f
def tpp(p, k):
    a, b = 1, tau[p]
    if k == 0: return 1
    for _ in range(k-1): a, b = b, tau[p]*b - p**11*a
    return b
hecke_bad = []
for n in range(2, N):
    v = 1
    for p, k in fac(n).items(): v *= tpp(p, k)
    if v != tau[n]: hecke_bad.append(n)
# controls (each must FAIL = have counterexamples)
c1 = [n for n in range(1, N) if (tau[n] % 2 == 1) != sq(n)]                 # 'iff n square'
c2 = [n for n in range(1, N) if (tau[n] % 2 == 1) != (n % 2 == 1)]           # 'iff n odd'
c3 = [n for n in range(1, N) if (tau[n] % 2 == 0) != (n % 2 == 1 and sq(n))] # parity flipped
c4 = [n for n in range(1, N) if (tau[n] % 4 == 1) != (n % 2 == 1 and sq(n))] # mod 4 version
ctr = {"n_square": c1[:3], "n_odd": c2[:3], "flipped": c3[:3], "mod4_eq1": c4[:3]}
cf = sum(1 for c in (c1, c2, c3, c4) if not c)
print(json.dumps({"id": "H48", "ok": not claim and not ind and not hecke_bad, "range": f"n<{N}", "cases": cases, "controls_failed": cf, "controls_total": 4,
  "seconds": round(time.time()-t0, 1), "detail": {"claim_counterexamples": claim[:5], "tau_vs_sigma11_mod2_fail": ind[:5], "hecke_table_mismatch": hecke_bad[:5],
  "odd_tau_count": sum(1 for n in range(1, N) if tau[n] % 2), "odd_squares_below_N": sum(1 for n in range(1, N) if n % 2 and sq(n)),
  "control_first_counterexamples": ctr}}))
