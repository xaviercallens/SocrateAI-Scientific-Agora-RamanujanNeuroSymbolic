"""H30 experiment (round 3, loop A). Exact integer arithmetic only; prints one JSON line."""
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

# H30: for every M, the coefficient sequences of L0(q,M) and L1(q,M) are unimodal.
# (Written knowing nothing about M>=11; the first scratch look at M<30 suggested failure, so this is a
# falsification target, not a belief.)  Controls: Gaussian binomials ARE unimodal (Sylvester); must pass.
def unimodal(p):
    i = 0
    while i + 1 < len(p) and p[i] <= p[i + 1]: i += 1
    while i + 1 < len(p) and p[i] >= p[i + 1]: i += 1
    return i + 1 >= len(p)
bad0 = [M for M in range(1, 61) if not unimodal(L0(M))]
bad1 = [M for M in range(1, 61) if not unimodal(L1(M))]
gb_bad = [(n, k) for n in range(0, 41) for k in range(n + 1) if not unimodal(gb(n, k))]
# shapes of the counterexamples
ex0 = L0(bad0[0]) if bad0 else None
# control 2: L0 with all coefficients sorted would be unimodal trivially (sanity of the test function)
ctrl_ok = unimodal([1, 2, 3, 2, 1]) and not unimodal([1, 2, 1, 2, 1])
out("H30", not bad0 and not bad1, "M<=60", 120 + 41 * 21, (1 if gb_bad else 0) + (0 if ctrl_ok else 1), 2,
    "non-unimodal L0 at M=%s (first %s); non-unimodal L1 at M=%s; Gaussian binomials non-unimodal: %s; first counterexample coefficients: %s" % (bad0[:6], bad0[:1], bad1[:6], gb_bad[:2], ex0))
