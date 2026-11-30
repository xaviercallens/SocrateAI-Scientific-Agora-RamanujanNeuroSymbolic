"""H31: Frobenius for eta powers. For prime l: (q;q)^l == (q^l;q^l) mod l, hence p_{-l}(n) == p(n/l) (n=0 mod l) else 0 mod l.
Two independent methods: (A) coefficients of (q;q)^l by repeated exact multiplication; (B) p_{-l} by the exact sigma recurrence n a_n = l sum sigma(j) a_{n-j}."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import emit, mul_1m, partitions
t0 = time.time()
N = 900
def eta_power(k, N):
    a = [1] + [0] * (N - 1)
    for m in range(1, N):
        for _ in range(k):
            mul_1m(a, m)
    return a
sig = [0] * N
for d in range(1, N):
    for m in range(d, N, d):
        sig[m] += d
def pk(k):  # coefficients of prod (1-q^m)^(-k)
    a = [0] * N
    a[0] = 1
    for n in range(1, N):
        s = sum(sig[j] * a[n - j] for j in range(1, n + 1))
        q, r = divmod(k * s, n)
        assert r == 0
        a[n] = q
    return a
p = partitions(N)
cases = 0
claims = {}
ctrl = {}
pent = eta_power(1, N)
for l in (2, 3, 5, 7, 11, 13):
    A = eta_power(l, N)
    okA = all((A[n] - (pent[n // l] if n % l == 0 else 0)) % l == 0 for n in range(N))
    B = pk(l)
    okB = all((B[n] - (p[n // l] if n % l == 0 else 0)) % l == 0 for n in range(N))
    cases += 2 * N
    claims["l=%d" % l] = bool(okA and okB)
    # controls: k = l+1 (should NOT be 0 off multiples of l), k = l-1 for l>=3
    for k in (l + 1, 2 * l + 1):  # neither is a multiple of l
        C = eta_power(k, 400)
        refuted = any(C[n] % l for n in range(400) if n % l)
        ctrl["l=%d k=%d (q;q)^k nonzero off l|n" % (l, k)] = bool(refuted)
refuted = sum(1 for v in ctrl.values() if v)
emit(id="H31", ok=all(claims.values()), range="n<%d, l<=13" % N, cases=cases, controls_failed=refuted,
     controls_total=len(ctrl), seconds=round(time.time() - t0, 2), detail=dict(claims=claims, controls_refuted=ctrl))
