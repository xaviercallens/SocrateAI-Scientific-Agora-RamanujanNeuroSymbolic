"""H06: for a prime l>=5 and every k = -3 (mod l), k>0: p_{-k}(l n + b) == 0 (mod l) with 8 b == -1 (mod l).
p_{-k}(n) = coefficient of q^n in prod (1-q^m)^(-k). Exact integer recurrence n a_n = k sum sigma(j) a_(n-j)."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import primes_below, emit
t0 = time.time()
def pk(k, N, sig):
    a = [0] * N
    a[0] = 1
    for n in range(1, N):
        s = 0
        for j in range(1, n + 1):
            s += sig[j] * a[n - j]
        q, r = divmod(k * s, n)
        assert r == 0
        a[n] = q
    return a
N = 1300
sig = [0] * N
for d in range(1, N):
    for m in range(d, N, d):
        sig[m] += d
cases = 0
claims = {}
ctrl = {}
for l in (5, 7, 11, 13, 17, 19, 23, 29, 31):
    b = (-pow(8, -1, l)) % l
    ks = [l - 3, 2 * l - 3] + ([3 * l - 3] if l <= 7 else [])
    for k in ks:
        a = pk(k, N, sig)
        ok = all(a[l * n + b] % l == 0 for n in range((N - b + l - 1) // l) if l * n + b < N)
        cases += len(range(b, N, l))
        claims["l=%d k=%d b=%d" % (l, k, b)] = ok
    # control: k = l-3+1 (not -3 mod l) with the class 24 b' == k, must usually be refuted for l>=13
    k = l - 2
    a = pk(k, N, sig)
    b2 = (k * pow(24, -1, l)) % l
    ctrl["l=%d k=%d b=%d (k=-2)" % (l, k, b2)] = any(a[l * n + b2] % l for n in range((N - b2) // l))   # True = refuted
# exploratory scan, NOT a claim: which (k,l) have the congruence on the class 24b==k (mod l), k<=8, l in 5,7,11
scan = {}
for k in range(1, 9):
    a = pk(k, N, sig)
    for l in (5, 7, 11):
        b = (k * pow(24, -1, l)) % l
        scan["k=%d,l=%d" % (k, l)] = all(a[l * n + b] % l == 0 for n in range((N - b) // l))
refuted = sum(1 for v in ctrl.values() if v)
emit(id="H06", ok=all(claims.values()), range="n<%d, k<=%d, l<=31" % (N, 3 * 7 - 3), cases=cases,
     controls_failed=refuted, controls_total=len(ctrl), seconds=round(time.time() - t0, 2),
     detail=dict(claims=claims, controls_refuted=ctrl, exploratory_scan_class_24b_eq_k=scan))
