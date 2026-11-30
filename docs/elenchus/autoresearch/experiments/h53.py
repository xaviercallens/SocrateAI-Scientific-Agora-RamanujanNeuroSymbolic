#!/usr/bin/env python3
"""H53 (expected FALSE): tau(n) = sigma_11(n) mod 2^11 for ALL odd n. Exact integers; reports the true minimal 2-adic valuation per class of n mod 8.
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

def v2(x):
    if x == 0: return 10**6
    return (x & -x).bit_length()-1
t_odd = [n for n in range(1, N, 2)]
minv = {}
for n in t_odd:
    r = n % 8; v = v2(tau[n]-s11[n])
    if r not in minv or v < minv[r][0]: minv[r] = (v, n)
claim_fail = [n for n in t_odd if (tau[n]-s11[n]) % 2**11 != 0]
mod691 = [n for n in range(1, N) if (tau[n]-s11[n]) % 691 != 0]
# controls (positive, known): tau = sigma11 mod 691 for all n; tau(n)=sigma11(n) mod 2^8 for n = 1 mod 8
c_pos = {"mod691_all_n": not mod691, "mod2^8_for_n=1(8)": all((tau[n]-s11[n]) % 2**8 == 0 for n in range(1, N, 8))}
# perturbed claims (must fail): mod 2^9 for odd n; mod 2^11 for n = 1 mod 8 ... record whether they fail
pert = {"mod2^9_odd": any((tau[n]-s11[n]) % 2**9 for n in t_odd),
        "mod2^12_n=1(8)": any((tau[n]-s11[n]) % 2**12 for n in range(1, N, 8)),
        "mod 691 with n^1 twist (tau(n) = n*sigma11(n))": any((tau[n]-n*s11[n]) % 691 for n in range(1, N))}
cf = sum(1 for v in c_pos.values() if not v) + sum(1 for v in pert.values() if not v)
print(json.dumps({"id": "H53", "ok": False if claim_fail else True, "range": f"odd n<{N}", "cases": len(t_odd), "controls_failed": cf,
  "controls_total": len(c_pos)+len(pert), "seconds": round(time.time()-t0, 1),
  "detail": {"first_counterexamples_mod2^11": claim_fail[:6], "n_counterexamples": len(claim_fail), "min_v2_by_n_mod_8": {str(r): list(v) for r, v in sorted(minv.items())},
             "positive_controls": c_pos, "perturbed_claims_fail": pert}}))
