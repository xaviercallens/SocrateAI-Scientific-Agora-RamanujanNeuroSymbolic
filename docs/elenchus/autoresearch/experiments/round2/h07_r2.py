"""H07 round 2. Independent algorithm: pbar == sum_{j<=6} (-2)^j x^j (mod 128), x = sum_{k>=1} (-1)^k q^(k^2)
(Horner, sparse multiplications, int32 exact arithmetic reduced mod 128). Different from round 1 (recurrence mod 2^64).
Checks: (a) vs exact big-int recurrence n<4000, (b) vs the mod-2^64 recurrence n<150000, (c) S2: pbar(n)=8 sigma(n) mod 128 for all
n=7 mod 8, n<N; prime claim; (d) perturbation controls with failure rates. Exact integer arithmetic only. Single process."""
import time, json, sys
import numpy as np
t0 = time.time(); N = int(sys.argv[1]) if len(sys.argv) > 1 else 3_000_000
K = int(N ** 0.5) + 2
sqs = [(k * k, -1 if k % 2 else 1) for k in range(1, K) if k * k < N]  # coefficient (-1)^k
def mulx(y):
    o = np.zeros(N, dtype=np.int32)
    for e, c in sqs:
        if c == 1: o[e:] += y[:N - e]
        else: o[e:] -= y[:N - e]
    return o % 128
P = np.zeros(N, dtype=np.int32); P[0] = 1
for _ in range(6):
    Q = (-2 * mulx(P)) % 128
    Q[0] = (Q[0] + 1) % 128
    P = Q
pb = P  # pbar mod 128
sec_pb = round(time.time() - t0, 1)
# (a) exact big-int
E = [1] + [0] * 3999
for n in range(1, 4000):
    s = 0; k = 1
    while k * k <= n:
        s += (1 if k % 2 else -1) * E[n - k * k]; k += 1
    E[n] = 2 * s
chk_a = all(E[n] % 128 == int(pb[n]) for n in range(4000))
# (b) recurrence mod 2^64 for n < 150000
M = 150000; sq = np.array([e for e, c in sqs if e < M], dtype=np.int64); sg = np.array([-c for e, c in sqs if e < M], dtype=np.int64)
r = np.zeros(M, dtype=np.int64); r[0] = 1
import warnings; warnings.simplefilter("ignore")
for n in range(1, M):
    k = int(np.searchsorted(sq, n, side="right"))
    r[n] = (r[n - sq[:k]] * sg[:k]).sum() * 2
chk_b = bool(np.all((r % 128) == pb[:M]))
# sigma sieve
sig = np.zeros(N, dtype=np.int64)
for d in range(1, N):
    sig[d::d] += d
idx = np.arange(7, N, 8)
pv = pb[idx].astype(np.int64); sv = sig[idx]
S2bad = idx[(pv - 8 * sv) % 128 != 0]
# primes
sieve = np.ones(N, dtype=bool); sieve[:2] = False
for i in range(2, int(N ** .5) + 1):
    if sieve[i]: sieve[i * i::i] = False
isp = sieve[idx]
pr = idx[isp]; pp = pb[pr]
A = pr % 16 == 7; B = pr % 16 == 15
primebad = int(np.sum(pp[A] != 64) + np.sum(pp[B] != 0))
# controls: (failure counts over all n = 7 mod 8 unless stated)
ctrl = {}
ctrl["mod256_8sigma_fail_rate"] = float(np.mean((pv - 8 * sv) % 256 != 0))
ctrl["wrong_mult_4sigma_fail_rate"] = float(np.mean((pv - 4 * sv) % 128 != 0))
ctrl["wrong_mult_12sigma_fail_rate"] = float(np.mean((pv - 12 * sv) % 128 != 0))
ctrl["8(n+1)_for_composites_fail_rate"] = float(np.mean(((pv - 8 * (idx + 1)) % 128 != 0)[~isp]))
ctrl["const64_all_7mod8_fail_rate"] = float(np.mean(pv != 64))
ctrl["8sigma_plus64_fail_rate"] = float(np.mean((pv - 8 * sv - 64) % 128 != 0))
ctrl["8sigma(n+8)_shift_fail_rate"] = float(np.mean((pv[:-1] - 8 * sv[1:]) % 128 != 0))
# other residue classes, same shape, EXPLORATORY (counted statements): pbar(n)=c*sigma(n) mod 128 for n in other classes
expl = {}
for m, res in [(8, 3), (8, 5), (8, 1), (4, 3), (16, 7), (16, 15)]:
    ii = np.arange(res, N, m)
    pvv = pb[ii].astype(np.int64); svv = sig[ii]
    best = [c for c in range(0, 128) if np.all((pvv[:20000] - c * svv[:20000]) % 128 == 0)]
    expl["n=%d mod %d: c with pbar=c*sigma mod 128 on first 20000" % (res, m)] = best[:5]
# (d) mod-256 tail: how does 8sigma fail mod 256?
tail = {int(v): int(c) for v, c in zip(*np.unique(((pv - 8 * sv) % 256)[:200000], return_counts=True))}
print(json.dumps(dict(N=N, seconds_pbar=sec_pb, crosscheck_exact_n_lt_4000=chk_a, crosscheck_recurrence64_n_lt_150000=chk_b,
  cases_S2=int(len(idx)), S2_counterexamples=[int(x) for x in S2bad[:10]], primes_tested=int(len(pr)), A_primes=int(A.sum()), B_primes=int(B.sum()),
  prime_claim_counterexamples=primebad, controls=ctrl, exploratory_other_classes=expl, mod256_residual_distribution_first200k=tail,
  seconds=round(time.time() - t0, 1))))
