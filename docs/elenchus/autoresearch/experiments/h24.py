"""H24 experiment (round 3, loop A). Exact integer arithmetic only; prints one JSON line."""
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

# H24: stability range. Claim: first index n where [q^n]L0(q,M) differs from [q^n] prod_{m=+-1 (5)} 1/(1-q^m)
# is exactly M (M>=1); for L1 vs prod_{m=+-2 (5)}: exactly M for M>=2 (and 2 for M=1).
N = 260
r1 = prodser({1, 4}, 5, N); r2 = prodser({2, 3}, 5, N)
def first_diff(p, r):
    p = list(p) + [0] * (len(r) - len(p))
    for n in range(len(r)):
        if p[n] != r[n]: return n
    return None
bad = []
MAXM = 80
for M in range(1, MAXM + 1):
    d0 = first_diff(L0(M), r1); d1 = first_diff(L1(M), r2)
    if d0 != M: bad.append(("L0", M, d0))
    if d1 != max(M, 2): bad.append(("L1", M, d1))
ctrl = {
 "first diff L0 = M+1": lambda: all(first_diff(L0(M), r1) == M + 1 for M in range(1, 40)),
 "first diff L0 = 2M": lambda: all(first_diff(L0(M), r1) == 2 * M for M in range(1, 40)),
 "L0 vs the RR2 product agrees to M": lambda: all(first_diff(L0(M), r2) == M for M in range(2, 40)),
 "L1 vs the RR1 product agrees to M": lambda: all(first_diff(L1(M), r1) == M for M in range(2, 40)),
 "first diff L1 = M+1 (M>=2)": lambda: all(first_diff(L1(M), r2) == M + 1 for M in range(2, 40)),
}
cf = sum(not f() for f in ctrl.values())
out("H24", not bad, "M<=%d, series compared to q^%d" % (MAXM, N), 2 * MAXM, cf, len(ctrl), "violations %s" % bad[:5])
