"""H32: n is a sum of two triangular numbers <=> 4n+1 is a sum of two squares <=> every prime = 3 mod 4 divides 4n+1 to an even power.
Independent methods: direct enumeration of T_a+T_b; direct enumeration of x^2+y^2; factorisation by smallest-prime-factor sieve."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import emit
from math import isqrt
t0 = time.time()
N = 150000
M = 4 * N + 4
tri = bytearray(N)
a = 0
Ts = []
while a * (a + 1) // 2 < N:
    Ts.append(a * (a + 1) // 2); a += 1
for i, x in enumerate(Ts):
    for y in Ts[i:]:
        if x + y < N:
            tri[x + y] = 1
        else:
            break
sq = bytearray(M)
r = isqrt(M)
for x in range(r + 1):
    for y in range(x, r + 1):
        s = x * x + y * y
        if s < M:
            sq[s] = 1
        else:
            break
spf = list(range(M))
for i in range(2, isqrt(M) + 1):
    if spf[i] == i:
        for j in range(i * i, M, i):
            if spf[j] == j:
                spf[j] = i
def crit(m):
    while m > 1:
        p = spf[m]; e = 0
        while m % p == 0:
            m //= p; e += 1
        if p % 4 == 3 and e % 2:
            return False
    return True
bad = [n for n in range(N) if not (tri[n] == sq[4 * n + 1] == crit(4 * n + 1))]
ctrl = {}
# perturbed statements: each must disagree somewhere
for name, f in (("4n+3 sum of 2 squares", lambda n: sq[4 * n + 3]), ("4n sum of 2 squares", lambda n: sq[4 * n]),
                ("4n+2 sum of 2 squares", lambda n: sq[4 * n + 2]), ("2n+1 sum of 2 squares", lambda n: sq[2 * n + 1]),
                ("8n+1 sum of 2 squares", lambda n: sq[8 * n + 1] if 8 * n + 1 < M else 0)):
    ctrl[name] = any(bool(tri[n]) != bool(f(n)) for n in range(N))
refuted = sum(1 for v in ctrl.values() if v)
emit(id="H32", ok=not bad, range="n<%d" % N, cases=N, controls_failed=refuted, controls_total=len(ctrl),
     seconds=round(time.time() - t0, 2), detail=dict(mismatches=bad[:5], controls_refuted=ctrl, zero_count=N - sum(tri)))
