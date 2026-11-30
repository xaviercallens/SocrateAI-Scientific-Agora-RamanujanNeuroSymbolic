"""H22 experiment (round 3, loop A). Exact integer arithmetic only; prints one JSON line."""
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

# H22: at q=1: L0 = F_{M+1}, L1 = F_M, Andrews sums Fa(a) = same; controls perturbed.
from math import comb
def FaOne(a, M, mod=5, sign=True):
    s = 0
    for j in range(-M - 3, M + 4):
        c = (M - a - mod * j) // 2
        if 0 <= c <= M: s += ((-1) ** (j % 2) if sign else 1) * comb(M, c)
    return s
MAX = 700
fails = 0; cases = 0
F = [fib(i) for i in range(MAX + 5)]
for M in range(MAX):
    l0 = sum(comb(M - k, k) for k in range(M + 1) if M - k >= k)
    l1 = sum(comb(M - 1 - k, k) for k in range(M) if M - 1 - k >= k)
    ok = (l0 == F[M + 1] and l1 == F[M] and FaOne(0, M) == F[M + 1] and (M == 0 or FaOne(1, M) == F[M]))
    cases += 1; fails += (not ok)
poly_fail = sum(1 for M in range(0, 45) if ev(L0(M), 1) != F[M + 1] or ev(L1(M), 1) != F[M])
ctrl = {
 "L0(1,M)=F_{M+2}": lambda M: sum(comb(M-k,k) for k in range(M+1) if M-k>=k) == F[M+2],
 "L1(1,M)=F_{M+1}": lambda M: sum(comb(M-1-k,k) for k in range(M) if M-1-k>=k) == F[M+1],
 "Fa unsigned (+1)^j": lambda M: FaOne(0, M, 5, False) == F[M+1],
 "Fa modulus 4 instead of 5": lambda M: FaOne(0, M, 4) == F[M+1],
 "Fa modulus 6 instead of 5": lambda M: FaOne(0, M, 6) == F[M+1],
 "Fa a=1 vs F_{M+1}": lambda M: FaOne(1, M) == F[M+1],
}
cf = 0
for name, f in ctrl.items():
    refuted = any(not f(M) for M in range(2, 60))
    cf += refuted
out("H22", fails == 0 and poly_fail == 0, "M<%d (direct binomial sums); polynomial route M<45" % MAX, cases + 45, cf, len(ctrl),
    "L0(1,M)=F_{M+1}, L1(1,M)=F_M, Fa(1,0,M)=F_{M+1}, Fa(1,1,M)=F_M; failures %d; polynomial-evaluated failures %d" % (fails, poly_fail))
