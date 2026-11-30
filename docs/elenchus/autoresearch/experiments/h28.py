"""H28 experiment (round 3, loop A). Exact integer arithmetic only; prints one JSON line."""
import json, time, sys
from functools import lru_cache
T0 = time.time()
sys.setrecursionlimit(10000)

@lru_cache(None)
def gb(n, k):
    """Gaussian binomial [n,k]_q as a tuple of int coefficients (first Pascal rule, as in the Lean file)."""
    if k < 0 or k > n:
        return (0,)
    if k == 0 or k == n:
        return (1,)
    a = gb(n - 1, k - 1); b = gb(n - 1, k)
    r = [0] * max(len(a), len(b) + k)
    for i, x in enumerate(a): r[i] += x
    for i, x in enumerate(b): r[i + k] += x
    return tuple(r)

def _add(r, p, s):
    if len(r) < len(p) + s: r.extend([0] * (len(p) + s - len(r)))
    for i, x in enumerate(p): r[i + s] += x

def L0(M):
    """sum_k q^(k^2) [M-k,k]  (Lean: L0 q M)"""
    r = []
    for k in range(M + 1):
        if M - k >= k: _add(r, gb(M - k, k), k * k)
    return r

def L1(M):
    """sum_{k<M} q^(k^2+k) [M-1-k,k]  (Lean: L1 q M)"""
    r = []
    for k in range(M):
        if M - 1 - k >= k: _add(r, gb(M - 1 - k, k), k * k + k)
    return r or [0]

def ev(p, x):
    s = 0
    for c in reversed(p): s = s * x + c
    return s

def fib(n):
    """Fibonacci for all integers n (F_0=0,F_1=1,F_-1=1)."""
    if n < 0: return (-1) ** (n + 1) * fib(-n)
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a

def prodser(res, mod, N):
    """coefficients < N of prod over parts m with m % mod in res of 1/(1-q^m)"""
    a = [1] + [0] * (N - 1)
    for m in range(1, N):
        if m % mod in res:
            for i in range(m, N): a[i] += a[i - m]
    return a

def out(id_, ok, rng, cases, cf, ct, detail):
    print(json.dumps({"id": id_, "ok": bool(ok), "range": rng, "cases": cases, "controls_failed": cf,
                      "controls_total": ct, "seconds": round(time.time() - T0, 2), "detail": detail}))

# H28: r2(n)=#partitions of n into parts = 2,3 mod 5 satisfies r2(n+1)>=r2(n) for all n>=1 (r2(0)=1,r2(1)=0).
# r1 (parts = +-1 mod 5) is nondecreasing for the trivial reason that part 1 is allowed (recorded, not scored).
N = 7000
r2 = prodser({2, 3}, 5, N); r1 = prodser({1, 4}, 5, N)
viol2 = [n for n in range(1, N - 1) if r2[n + 1] < r2[n]]
viol1 = [n for n in range(0, N - 1) if r1[n + 1] < r1[n]]
plateau = sum(1 for n in range(1, N - 1) if r2[n + 1] == r2[n])
def late(res, mod):
    a = prodser(res, mod, 2500)
    return [n for n in range(30, 2499) if a[n + 1] < a[n]]
ctrl = {
 "parts 3,4 mod 7": late({3, 4}, 7), "parts 2,5 mod 7": late({2, 5}, 7), "parts 2,3 mod 6": late({2, 3}, 6),
 "parts 4,5 mod 9": late({4, 5}, 9), "parts 3,5 mod 8": late({3, 5}, 8), "parts 2,3 mod 7": late({2, 3}, 7),
}
cf = sum(1 for v in ctrl.values() if v)
out("H28", not viol2 and not viol1, "n<%d" % N, 2 * N, cf, len(ctrl),
    "violations r2 (n>=1): %s; r1: %s; strict increases/plateaus of r2: %d plateaus; controls with decrease at n>=30: %s" % (viol2[:5], viol1[:5], plateau, {k: (v[:3] if v else None) for k, v in ctrl.items()}))
