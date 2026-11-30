"""H26 experiment (round 3, loop A). Exact integer arithmetic only; prints one JSON line."""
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

# H26: S(q)=sum_k (-1)^k q^(k^2)/(q)_k and S1(q)=sum_k (-1)^k q^(k^2+k)/(q)_k are NOT infinite products
# prod (1-q^n)^(-c_n) with eventually periodic exponents c_n (so no "signed Rogers-Ramanujan" product).
N = 420
def series(a, sgn):
    S = [0] * N
    k = 0
    while k * k + a * k < N:
        t = [1] + [0] * (N - 1)
        for m in range(1, k + 1):
            for i in range(m, N): t[i] += t[i - m]
        for i in range(N - k * k - a * k): S[i + k * k + a * k] += sgn ** k * t[i]
        k += 1
    return S
def mob(n):
    r = 1; p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            r = -r
        p += 1
    if n > 1: r = -r
    return r
def exps(f):
    n_ = len(f); b = [0] * n_
    for n in range(1, n_):
        b[n] = n * f[n] - sum(b[k] * f[n - k] for k in range(1, n))
    c = [0] * n_
    for n in range(1, n_):
        s = sum(mob(n // d) * b[d] for d in range(1, n + 1) if n % d == 0)
        assert s % n == 0, ("non-integer exponent", n)
        c[n] = s // n
    return c
def periodic(c, lo=120, maxp=100):
    hi = len(c)
    return [p for p in range(1, maxp + 1) if all(c[n] == c[n + p] for n in range(lo, hi - p))]
S0 = series(0, -1); S1_ = series(1, -1)
G = series(0, 1); H = series(1, 1)
Gm = [(-1) ** i * x for i, x in enumerate(G)]
cS0 = exps(S0); cS1 = exps(S1_)
pS0 = periodic(cS0); pS1 = periodic(cS1)
pG = periodic(exps(G)); pH = periodic(exps(H)); pGm = periodic(exps(Gm))
# controls = positive controls that MUST be periodic (periods 5, 5, 20 for G(-q)): "controls_failed" counts positive controls that wrongly fail
pos = [5 in pG, 5 in pH, bool(pGm)]
ok = (not pS0) and (not pS1)
out("H26", ok, "coefficients < %d; exponent periodicity tested for periods <=100 on n in [120,%d)" % (N, N), 2, sum(1 for x in pos if not x), 3,
    "periods found: S %s, S1 %s; controls G:%s H:%s G(-q):%s; first c_n of S: %s" % (pS0, pS1, pG[:3], pH[:3], pGm[:3], cS0[1:25]))
