"""H01 round1 iterations. Exact integers only. Iter1: extend range (5^5,7^5,11^3, N=70000).
Iter2: sharpness (min valuation equals claim). Iter3: independent method (sigma recurrence mod l^k)."""
import sys, os, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _qint import partitions
def val(x, l):
    x = abs(x)
    if x == 0: return 99
    c = 0
    while x % l == 0: x //= l; c += 1
    return c
def d_k(l, k): return pow(24, -1, l ** k)
claim = lambda l, k: k if l in (5, 11) else k // 2 + 1
out = {}
t0 = time.time(); N = 70000
p = partitions(N)
res = {}; cases = 0; minv = {}
for l, K in ((5, 5), (7, 5), (11, 3)):
    for k in range(1, K + 1):
        d = d_k(l, k); m = l ** k; mv = 99; c = 0
        for n in range(0, (N - 1 - d) // m + 1):
            mv = min(mv, val(p[m * n + d], l)); c += 1
        res[f"{l}^{k}"] = dict(n_cases=c, min_val=mv, claimed=claim(l, k), holds=mv >= claim(l, k), sharp=mv == claim(l, k))
        cases += c
out["iter1_iter2"] = dict(N=N, cases=cases, res=res, seconds=round(time.time() - t0, 1))
# adversarial: other primes l=13,17 for k=1 with d=1/24: must fail
adv = {}
for l in (13, 17, 19, 23):
    d = d_k(l, 1); adv[l] = any(p[l * n + d] % l for n in range(0, (N - 1 - d) // l + 1))
out["adv_fail_expected_true"] = adv
# iter3: independent recurrence n p(n) = sum sigma(j) p(n-j), mod l^k (different method), N=4000
t1 = time.time(); M = 4000
sig = [0] * M
for a in range(1, M):
    for b in range(a, M, a): sig[b] += a
MOD = 5 ** 4 * 7 ** 4 * 11 ** 2 * 3 ** 0
# recurrence needs division by n: do exact over Python ints instead (still a different method from pentagonal)
q = [1] + [0] * (M - 1)
for n in range(1, M):
    s = sum(sig[j] * q[n - j] for j in range(1, n + 1))
    assert s % n == 0
    q[n] = s // n
out["iter3_agree_with_pentagonal"] = q == p[:M]
out["iter3_seconds"] = round(time.time() - t1, 1)
print(json.dumps(out))
