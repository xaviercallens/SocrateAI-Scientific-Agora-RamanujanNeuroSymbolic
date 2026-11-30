#!/usr/bin/env python3
"""H45 round 2 (deep): seventh-order mock theta ordering a0<=a1<=a2, exact integers.
Algorithm A (term-by-term, as h45.py) to N.  Algorithm B (independent): the proof identities
  F1 - F0 = sum_{n>=1} q^(n^2+n)/(q^(n+1);q)_n       (D1)
  F2 - F1 = sum_{n>=1} q^(n^2+n)/(q^(n+2);q)_n       (D2)
computed from the right-hand sides only (no F0,F1,F2), then compared with A.  Also counts partitions
directly (brute-force multiset counting) for n<=60 as a third check.  One JSON line."""
import json, sys, time
t0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 12000

def expand(e, parts, N, tot):
    a = [0] * (N + 1)
    if e > N: return
    a[e] = 1
    for m in parts:
        for i in range(m, N + 1): a[i] += a[i - m]
    for i in range(N + 1): tot[i] += a[i]

def F(kind):
    tot = [0] * (N + 1); n = 0
    while True:
        e = n * n if kind < 2 else n * (n + 1)
        if e > N: break
        parts = range(n + 1, 2 * n + 1) if kind == 0 else (range(n, 2 * n) if kind == 1 else range(n + 1, 2 * n + 2))
        expand(e, parts, N, tot); n += 1
    return tot
A = [F(k) for k in range(3)]
tA = time.time() - t0

def Dseries(shift):  # sum_{n>=1} q^(n^2+n)/(q^(n+shift);q)_n
    tot = [0] * (N + 1); n = 1
    while n * n + n <= N:
        expand(n * n + n, range(n + shift, 2 * n + shift), N, tot); n += 1
    return tot
D1 = Dseries(1); D2 = Dseries(2)
ident1 = all(A[1][i] - A[0][i] == D1[i] for i in range(N + 1))
ident2 = all(A[2][i] - A[1][i] == D2[i] for i in range(N + 1))
supp1 = [i for i in range(N + 1) if D1[i] == 0]
supp2 = [i for i in range(N + 1) if D2[i] == 0]
nonneg = all(x >= 0 for x in D1) and all(x >= 0 for x in D2)
zero0 = [i for i in range(N + 1) if A[0][i] == 0]
pos12 = all(A[1][i] > 0 and A[2][i] > 0 for i in range(N + 1))

# brute-force multiset count for n<=60 (third method): number of multisets of parts in [lo,hi] summing to s
from functools import lru_cache
def cnt(lo, hi, s):
    @lru_cache(None)
    def f(k, s):
        if s == 0: return 1
        if k > hi: return 0
        r = 0; t = s
        while t >= 0:
            r += f(k + 1, t); t -= k
        return r
    return f(lo, s)
M = 60; brute_ok = True
for m in range(M + 1):
    for kind in range(3):
        v = 0; n = 0
        while True:
            e = n * n if kind < 2 else n * (n + 1)
            if e > m: break
            lo, hi = ((n + 1, 2 * n) if kind == 0 else ((n, 2 * n - 1) if kind == 1 else (n + 1, 2 * n + 1)))
            v += cnt(lo, hi, m - e) if hi >= lo else (1 if m == e else 0); n += 1
        if v != A[kind][m]: brute_ok = False
# a1: n=0 term is 1 (hi<lo -> empty product) : covered by the (hi>=lo) branch above.
# hand-proof support claims: D1 support complement and D2 support complement
ok = (ident1 and ident2 and nonneg and supp1 == [0, 1, 3, 5, 7, 11] and supp2 == [0, 1, 3, 4, 7, 9, 13]
      and zero0 == [2, 6] and pos12 and brute_ok)
# falsification perturbations (each must be refuted)
pert = {
 "reverse_a1<=a0": sum(1 for i in range(N + 1) if A[1][i] > A[0][i]) > 0,        # refuted if some strict -> claim reversed fails
 "a2<=a1+1": any(A[2][i] > A[1][i] + 1 for i in range(N + 1)),
 "a1<=a0+1": any(A[1][i] > A[0][i] + 1 for i in range(N + 1)),
 "strict_a0<a1_from_n=12": all(A[0][i] < A[1][i] for i in range(12, N + 1)),   # TRUE (it is the theorem content: supp complement finite) -> reported separately
 "a2(n)<=a1(n-1)": any(A[2][i] > A[1][i - 1] for i in range(1, N + 1)),
 "a1(n)<=a0(n)+a0(n-1)": any(A[1][i] > A[0][i] + A[0][i - 1] for i in range(1, N + 1)),
}
out = {"id": "H45", "ok": ok, "N": N, "secondsA": round(tA, 1), "seconds": round(time.time() - t0, 1),
       "identity_D1_holds": ident1, "identity_D2_holds": ident2, "D_nonneg": nonneg,
       "zero_set_D1": supp1, "zero_set_D2": supp2, "zeros_a0": zero0, "a1_a2_positive": pos12, "brute_force_n<=60": brute_ok,
       "perturbation_claim_is_false": {k: v for k, v in pert.items()},
       "a0_sample_tail": [A[0][N], A[1][N], A[2][N]] if False else [len(str(A[0][N])), len(str(A[2][N]))]}
print(json.dumps(out))
