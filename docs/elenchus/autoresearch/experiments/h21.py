#!/usr/bin/env python3
"""H21 (expected FALSE for l=11,13,...): exists (a,b) with tau(n) = n^a sigma_b(n) mod l for all n<=N.
Positive controls l=2,3,5,7,691 (known). Exact integers."""
import json, time
t0 = time.time(); N = 1500
def mul(x, y):
    c = [0]*N
    for i, u in enumerate(x):
        if u:
            for j in range(N-i): c[i+j] += u*y[j]
    return c
t = [0]*N; k = 0
while k*(k+1)//2 < N: t[k*(k+1)//2] = (-1)**k*(2*k+1); k += 1
t2 = mul(t, t); t4 = mul(t2, t2); t8 = mul(t4, t4)
tau = [0]+t8[:N-1]
assert tau[1:7] == [1, -24, 252, -1472, 4830, -6048] and tau[11] == 534612
def sig(b):
    s = [0]*N
    for d in range(1, N):
        db = d**b
        for m in range(d, N, d): s[m] += db
    return s
SIG = {b: sig(b) for b in range(0, 36)}
def search(l, amax, bset):
    found = []
    for b in bset:
        sb = SIG[b]
        for a in range(0, amax+1):
            if all((tau[n]-pow(n, a, l)*sb[n]) % l == 0 for n in range(1, N)): found.append((a, b))
    return found
res = {}
for l in (2, 3, 5, 7):
    res[l] = search(l, l-1 if l > 2 else 2, range(0, 36))
res[691] = search(691, 3, [11, 1, 3, 5, 7, 9, 13])
for l in (11, 13, 17, 19, 23, 29, 31):
    res[l] = search(l, l-1, range(0, 36))
pos_ok = all(res[l] for l in (2, 3, 5, 7, 691))
H21_claim_true_for = [l for l in (11, 13, 17, 19, 23, 29, 31) if res[l]]
# control: perturb a known congruence (tau(n) -> tau(n)+[n==1 mod 7]) must break
l = 7; a, b = res[7][0]
broken = any((tau[n]+(1 if n % 7 == 1 else 0)-pow(n, a, l)*SIG[b][n]) % l for n in range(1, N))
print(json.dumps({"id": "H21", "ok": False if not H21_claim_true_for else True, "range": f"n<{N}; b in 0..35, a in 0..l-1", "cases": N-1,
  "controls_failed": (0 if pos_ok else 1)+(0 if broken else 1), "controls_total": 2, "seconds": round(time.time()-t0, 1),
  "detail": {"found": {str(l): v for l, v in res.items()}, "claim_true_for_l": H21_claim_true_for}}))
