"""H29 experiment (round 3, loop A). Exact integer arithmetic only; prints one JSON line."""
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

# H29: [n,k]_{q=-1} = 0 if n even and k odd, else C(floor(n/2), floor(k/2)).  (Lean: gb (-1) n k, induction via Pascal.)
from math import comb
MAXN = 160
@lru_cache(None)
def g(n, k):
    if k < 0 or k > n: return 0
    if k == 0 or k == n: return 1
    return g(n - 1, k - 1) + (-1) ** k * g(n - 1, k)
bad = [(n, k) for n in range(MAXN) for k in range(n + 1)
       if g(n, k) != (0 if (n % 2 == 0 and k % 2 == 1) else comb(n // 2, k // 2))]
polybad = [(n, k) for n in range(0, 26) for k in range(n + 1) if ev(gb(n, k), -1) != g(n, k)]
cases = MAXN * (MAXN + 1) // 2
def viol(f): return sum(1 for n in range(2, 50) for k in range(n + 1) if g(n, k) != f(n, k))
ctrl = {
 "without the zero case": lambda n, k: comb(n // 2, k // 2),
 "ceil instead of floor": lambda n, k: 0 if (n % 2 == 0 and k % 2 == 1) else comb((n + 1) // 2, (k + 1) // 2),
 "zero case n odd,k even": lambda n, k: 0 if (n % 2 == 1 and k % 2 == 0) else comb(n // 2, k // 2),
 "zero case k odd (any n)": lambda n, k: 0 if k % 2 == 1 else comb(n // 2, k // 2),
 "binomial C(n,k)": lambda n, k: comb(n, k),
}
cf = sum(viol(f) > 0 for f in ctrl.values())
out("H29", not bad and not polybad, "n<%d, all k; polynomial route n<26" % MAXN, cases, cf, len(ctrl), "mismatches %s; poly mismatches %s" % (bad[:3], polybad[:3]))
