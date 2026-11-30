"""H27 experiment (round 3, loop A). Exact integer arithmetic only; prints one JSON line."""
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

# H27: cyclotomic factors Phi_d (d <= 2M+2) of L0(q,M), L1(q,M).
# A priori prediction (made from M<=30,d<=60 exploration; hold-out = M in 31..60 and d up to 2M+2):
#   D0(M) = {M} if M%5 in (2,3) else {} ; plus {d : d | M+1, 5 | d} if M%5==4
#   D1(M) = {M+1} if M%5 in (0,3) ; plus {d : d | M, 5 | d} if M%5==0
from sympy import cyclotomic_poly, Poly, symbols
x = symbols("x")
@lru_cache(None)
def cyc(d): return [int(c) for c in Poly(cyclotomic_poly(d, x), x).all_coeffs()[::-1]]
def divides(d, p):
    r = [0] * d
    for i, c in enumerate(p): r[i % d] += c          # reduce mod x^d - 1, a multiple of Phi_d
    c = cyc(d); dd = len(c) - 1
    for i in range(d - 1, dd - 1, -1):
        t = r[i]
        if t:
            for j in range(dd + 1): r[i - dd + j] -= t * c[j]
    return not any(r[:dd])
def D0(M):
    s = set()
    if M % 5 in (2, 3): s.add(M)
    if M % 5 == 4: s |= {d for d in range(1, M + 2) if (M + 1) % d == 0 and d % 5 == 0}
    return s
def D1(M):
    s = set()
    if M % 5 in (0, 3): s.add(M + 1)
    if M % 5 == 0: s |= {d for d in range(1, M + 1) if M % d == 0 and d % 5 == 0}
    return s
MAXM = 120
bad = []; act0 = {}; act1 = {}
for M in range(2, MAXM + 1):
    if time.time() - T0 > 240: MAXM = M - 1; break
    p0 = L0(M); p1 = L1(M)
    a0 = {d for d in range(1, 2 * M + 3) if divides(d, p0)}
    a1 = {d for d in range(1, 2 * M + 3) if divides(d, p1)}
    act0[M] = a0; act1[M] = a1
    if a0 != D0(M): bad.append(("L0", M, sorted(a0), sorted(D0(M))))
    if a1 != D1(M) and M >= 2: bad.append(("L1", M, sorted(a1), sorted(D1(M))))
# controls: perturbed predictions must mismatch somewhere
def mism(pred, act): return any(act[M] != pred(M) for M in act)
ctrl = [
 mism(lambda M: {M} if M % 5 in (1, 4) else set(), act0),
 mism(lambda M: {M + 1} if M % 5 in (2, 3) else set(), act0),
 mism(lambda M: {M - 1} if M % 5 in (2, 3) else set(), act0),
 mism(lambda M: {M + 1} if M % 5 in (1, 2) else set(), act1),
 mism(lambda M: {M} if M % 5 in (0, 3) else set(), act1),
 mism(lambda M: {d for d in range(1, M + 2) if (M + 1) % d == 0}, act0),
]
out("H27", not bad, "2<=M<=%d, all d<=2M+2" % MAXM, 2 * (MAXM - 1), sum(ctrl), len(ctrl), "mismatches %s" % bad[:4])
