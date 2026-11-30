"""H25 experiment (round 3, loop A). Exact integer arithmetic only; prints one JSON line."""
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

# H25: L0(q,M) = gen. function of partitions into parts differing by >=2, largest part <= M-1;
#      L1(q,M) = same with all parts >= 2.  Independent DP over part values (no binomials).
def dp_diff2(lo, hi, maxn, gap=2):
    # state: (size) with flag "previous value taken"; iterate v ascending, can take v only if v-gap+1..v-1 not taken
    # general gap g: track distance since last taken part, capped at g.
    from collections import defaultdict
    cur = {(gap, 0): 1}   # (dist since last taken capped at gap, size)
    for v in range(1, hi + 1):
        nxt = defaultdict(int)
        for (dist, s), c in cur.items():
            nd = min(dist + 1, gap)
            nxt[(nd, s)] += c
            if v >= lo and dist >= gap and s + v <= maxn:
                nxt[(1, s + v)] += c   # taking v: need previous taken part <= v-gap, i.e. dist (before step) >= gap-... see below
        cur = nxt
    res = [0] * (maxn + 1)
    for (dist, s), c in cur.items(): res[s] += c
    return res
# careful: dist = v - last_taken before processing v, after increment inside loop. We define dist before step as
# (v-1) - last, so taking v needs v - last >= gap, i.e. dist+1 >= gap. Re-implement cleanly:
def dp(lo, hi, maxn, gap):
    from collections import defaultdict
    cur = {(10**6, 0): 1}   # last taken value (huge negative sentinel as distance), size ; key = (last, size)
    cur = {(-10**6, 0): 1}
    for v in range(1, hi + 1):
        nxt = defaultdict(int)
        for (last, s), c in cur.items():
            # keep only the part of state that matters: whether v - last >= gap for future; compress last
            nxt[(last, s)] += c
            if v >= lo and v - last >= gap and s + v <= maxn:
                nxt[(v, s + v)] += c
        # compress: last only matters if > v - gap + 1
        cur = defaultdict(int)
        for (last, s), c in nxt.items():
            cur[(last if last > v - gap + 1 else -10**6, s)] += c
        cur = dict(cur)
    res = [0] * (maxn + 1)
    for (last, s), c in cur.items(): res[s] += c
    return res
MAXM = 34
bad = []
for M in range(1, MAXM + 1):
    p0 = L0(M); p1 = L1(M)
    top = len(p0) + len(p1) + M * M // 4 + 5
    a0 = dp(1, M - 1, top, 2); a1 = dp(2, M - 1, top, 2)
    q0 = p0 + [0] * (top + 1 - len(p0)); q1 = p1 + [0] * (top + 1 - len(p1))
    if a0 != q0: bad.append(("L0", M))
    if a1 != q1: bad.append(("L1", M))
ctrl = {
 "gap>=3 instead of 2": lambda: all(dp(1, M - 1, 60, 3)[:60] == (L0(M) + [0]*80)[:60] for M in range(4, 20)),
 "largest part <= M (not M-1)": lambda: all(dp(1, M, 60, 2)[:60] == (L0(M) + [0]*80)[:60] for M in range(3, 20)),
 "L1 as parts>=1": lambda: all(dp(1, M - 1, 60, 2)[:60] == (L1(M) + [0]*80)[:60] for M in range(3, 20)),
 "L0 as parts>=2": lambda: all(dp(2, M - 1, 60, 2)[:60] == (L0(M) + [0]*80)[:60] for M in range(3, 20)),
 "L1 largest <= M": lambda: all(dp(2, M, 60, 2)[:60] == (L1(M) + [0]*80)[:60] for M in range(3, 20)),
}
cf = sum(not f() for f in ctrl.values())
out("H25", not bad, "M<=%d, all coefficients (full polynomials)" % MAXM, 2 * MAXM, cf, len(ctrl), "mismatches %s" % bad[:5])
