"""H07 round1. Iter1: extend to all primes 7 mod 8 below N=1,500,000 via pbar mod 2^64 (exact modular arithmetic, recurrence
pbar(n)=2*sum_{k>=1}(-1)^(k+1) pbar(n-k^2), checked against exact big-int values for n<3000).
Iter2: sharpened statement S2: pbar(n) = 8*sigma(n) (mod 128) for ALL n = 7 (mod 8) (composites too); S2 reduces the prime claim to N+1 mod 16.
Iter3: mechanism: pbar(n) = -8 sigma(n) + 32 a5(n) + 64 a6(n) (mod 128) for n=7 mod 8, with a_j = #ordered j-tuples of positive squares summing to n; test a5 = 0 mod 4, a6 = 0 mod 2. Exact."""
import sys, os, time, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _qint import primes_below
t0 = time.time(); N = 1_500_000
K = int(N ** 0.5) + 2
sq = np.arange(1, K, dtype=np.int64) ** 2
sg = np.where(np.arange(1, K) % 2 == 1, 1, -1).astype(np.int64)
pb = np.zeros(N, dtype=np.int64); pb[0] = 1
import warnings; warnings.simplefilter("ignore")
for n in range(1, N):
    k = int(np.searchsorted(sq, n, side="right"))
    pb[n] = (pb[n - sq[:k]] * sg[:k]).sum() * 2
out = dict(N=N, seconds_pbar=round(time.time() - t0, 1))
# exact check n<3000
E = [1] + [0] * 2999
for n in range(1, 3000):
    s = 0; k = 1
    while k * k <= n:
        s += (1 if k % 2 else -1) * E[n - k * k]; k += 1
    E[n] = 2 * s
out["matches_exact_bigint_n_lt_3000"] = all((E[n] - int(pb[n])) % (1 << 64) == 0 for n in range(3000))
M128 = 127
P = primes_below(N)
A = [x for x in P if x % 16 == 7]; B = [x for x in P if x % 16 == 15]
bad = [x for x in A if int(pb[x]) % 128 != 64] + [x for x in B if int(pb[x]) % 128 != 0]
out.update(A_primes=len(A), B_primes=len(B), prime_claim_counterexamples=bad[:10], prime_claim_ok=not bad)
# controls on this range
out["control_mod256_fails_for_some_A"] = any(int(pb[x]) % 256 not in (64,) for x in A)
out["control_all_n_7mod8_equal_64_fails"] = any(int(pb[n]) % 128 != 64 for n in range(7, 20000, 8))
# iter2: S2
sig = np.zeros(N, dtype=np.int64)
for d in range(1, N):
    sig[d::d] += d
idx = np.arange(7, N, 8)
S2 = [int(n) for n in idx if (int(pb[n]) - 8 * int(sig[n])) % 128 != 0]
out["iter2_S2_all_n_7mod8_count"] = len(idx); out["iter2_S2_counterexamples"] = S2[:10]
# S2 control: wrong multiplier 4*sigma, 16*sigma
out["iter2_control_4sigma_fails"] = any((int(pb[n]) - 4 * int(sig[n])) % 128 for n in idx[:2000])
out["iter2_control_mod256_8sigma_fails"] = any((int(pb[n]) - 8 * int(sig[n])) % 256 for n in idx[:2000])
# iter3: mechanism on n<=20000 with exact Python ints
L = 20001
S = [0] * L; k = 1
while k * k < L: S[k * k] = (-1) ** k; k += 1
nz = [(i, c) for i, c in enumerate(S) if c]
def mulS(a):
    o = [0] * L
    for i, c in nz:
        for j in range(L - i): o[i + j] += c * a[j]
    return o
cur = [1] + [0] * (L - 1); pw = [cur]
for j in range(6): cur = mulS(cur); pw.append(cur)
mech_bad = 0; a5_bad = 0; a6_bad = 0; cnt = 0
for n in range(7, L, 8):
    cnt += 1
    a4, a5, a6 = (pw[4][n]), (pw[5][n]), (pw[6][n])   # signed counts = (-1)^n * a_j = -a_j
    red = sum((-2) ** j * pw[j][n] for j in range(0, 7))
    if (red - int(pb[n])) % 128: mech_bad += 1
    if a5 % 4: a5_bad += 1
    if a6 % 2: a6_bad += 1
out["iter3"] = dict(n_checked=cnt, reduction_mod128_fails=mech_bad, a5_not_0_mod_4=a5_bad, a6_odd=a6_bad)
out["seconds_total"] = round(time.time() - t0, 1)
print(json.dumps(out))
