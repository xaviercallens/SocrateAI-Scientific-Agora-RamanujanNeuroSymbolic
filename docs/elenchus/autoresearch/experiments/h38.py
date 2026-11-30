"""H38: zero coefficients of (q;q)^k for odd k, 5<=k<=31. Pre-registered claim: for every odd k with 5<=k<=31, a_k(n) != 0 for all 1<=n<=N (no zero coefficient).
(q;q)^k by repeated exact multiplication with the sparse pentagonal series. Controls: k=1,3 (lacunary: must have many zeros) and even k in {2,4,6,8,10,14,26} (Serre lacunary)."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import emit
t0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
P = []
k = 1
P.append((0, 1))
while k * (3 * k - 1) // 2 < N:
    sg = -1 if k % 2 else 1
    P.append((k * (3 * k - 1) // 2, sg))
    if k * (3 * k + 1) // 2 < N: P.append((k * (3 * k + 1) // 2, sg))
    k += 1
cur = [1] + [0] * (N - 1)
zeros = {}
for e in range(1, 33):
    new = [0] * N
    for i, c in enumerate(cur):
        if c:
            for g, sg in P:
                if i + g >= N: break
                new[i + g] += sg * c
    cur = new
    zeros[e] = [n for n in range(1, N) if cur[n] == 0]
odd = [e for e in range(5, 32, 2)]
viol = {e: zeros[e][:12] for e in odd if zeros[e]}
ctrl = {}
for e in (1, 3):
    ctrl["k=%d lacunary has many zeros" % e] = len(zeros[e]) > N // 2
for e in (2, 4, 6, 8, 10, 14, 26):
    ctrl["k=%d (Serre lacunary) has zeros" % e] = len(zeros[e]) > 0
# independent check of the k=5 zeros: (q;q)^5 = (q;q)^3 * (q;q)^2 with Jacobi's sparse eta^3 and an exact dense (q;q)^2
def indep5(ns):
    p1 = [0] * N
    for g, sg in P: p1[g] = sg
    p2 = [0] * N
    for i, c in enumerate(p1):
        if c:
            for j in range(N - i):
                if p1[j]: p2[i + j] += c * p1[j]
    j3 = {}
    m = 0
    while m * (m + 1) // 2 < N:
        j3[m * (m + 1) // 2] = (-1) ** m * (2 * m + 1); m += 1
    return {n: sum(v * p2[n - t] for t, v in j3.items() if t <= n) for n in ns}
indep = indep5(zeros[5][:5]) if zeros[5] else {}
emit(id="H38", ok=(not viol), range="n<%d, odd k 5..31" % N, cases=len(odd) * (N - 1), controls_failed=sum(1 for v in ctrl.values() if v),
     controls_total=len(ctrl), seconds=round(time.time() - t0, 2),
     detail=dict(indep_check_k5_zeros=indep, zero_counts={e: len(zeros[e]) for e in range(1, 33)}, first_zeros_odd=viol, first_zeros_even={e: zeros[e][:8] for e in range(2, 33, 2)}, controls=ctrl))
