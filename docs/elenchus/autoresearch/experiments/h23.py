"""H23 experiment (round 3, loop A). Exact integer arithmetic only; prints one JSON line."""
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

# H23: values at q=-1 of the Schur polynomials: Fibonacci with halved index.
#  L0(-1,2m+1)=F_{m+1}; L0(-1,2m)=F_{m-1}; L1(-1,2m+1)=F_{m+2}; L1(-1,2m)=F_m.
# Formulated after looking at M<30 (post hoc); hold-out is 30<=M<=300 computed by an INDEPENDENT route
# (integer Pascal recursion with base -1, no polynomials) and polynomials for M<=70.
def pred0(M): return fib((M + 1) // 2 + 0) if M % 2 else fib(M // 2 - 1)
def pred0b(M): return fib((M - 1) // 2 + 1) if M % 2 else fib(M // 2 - 1)
def pred1(M): return fib((M - 1) // 2 + 2) if M % 2 else fib(M // 2)
MAXM = 300
b = -1
@lru_cache(None)
def gv(n, k):
    if k < 0 or k > n: return 0
    if k == 0 or k == n: return 1
    return gv(n - 1, k - 1) + b ** k * gv(n - 1, k)
def l0v(M): return sum(b ** (k*k) * gv(M - k, k) for k in range(M + 1) if M - k >= k)
def l1v(M): return sum(b ** (k*k + k) * gv(M - 1 - k, k) for k in range(M) if M - 1 - k >= k)
bad = []
for M in range(MAXM + 1):
    if l0v(M) != pred0b(M): bad.append(("L0", M))
    if M >= 1 and l1v(M) != pred1(M): bad.append(("L1", M))
polybad = [M for M in range(1, 71) if ev(L0(M), -1) != pred0b(M) or ev(L1(M), -1) != pred1(M)]
# recurrence cross-check: X_{M+2} = X_{M+1} + (-1)^{M+1} X_M
x0, x1 = 1, 1
rec_bad = 0
for M in range(0, 200):
    if x0 != pred0b(M): rec_bad += 1
    x0, x1 = x1, x1 + (-1) ** (M + 1) * x0
ctrl = {
 "L0(-1,M)=F_{ceil(M/2)}": lambda M: l0v(M) == fib((M + 1) // 2),
 "L0(-1,2m)=F_m": lambda M: M % 2 == 1 or l0v(M) == fib(M // 2),
 "L1(-1,M)=L0(-1,M-1)": lambda M: M < 1 or l1v(M) == l0v(M - 1),
 "L1(-1,2m+1)=F_{m+1}": lambda M: M % 2 == 0 or l1v(M) == fib((M - 1) // 2 + 1),
 "L0(+1) formula F_{M+1} at q=-1": lambda M: l0v(M) == fib(M + 1),
 "L0(-1,M)=F_{M/2}-ish with sign flip": lambda M: M % 2 == 1 or l0v(M) == -fib(M // 2 - 1),
}
cf = sum(any(not f(M) for M in range(3, 40)) for f in ctrl.values())
out("H23", not bad and not polybad and rec_bad == 0, "M<=%d direct integer route, M<=70 polynomial route, M<200 recurrence" % MAXM,
    2 * MAXM, cf, len(ctrl), "mismatches %d; polynomial-route mismatches %d; recurrence mismatches %d; sequence = OEIS A051792-type" % (len(bad), len(polybad), rec_bad))
