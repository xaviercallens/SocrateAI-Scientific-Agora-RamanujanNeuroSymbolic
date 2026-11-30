"""H37: t_4(n) = number of ordered 4-tuples of triangular numbers (T_a, a>=0) summing to n equals sigma(2n+1) (Legendre); corollary t_4(n) odd iff 2n+1 is a perfect square.
Also t_2(n) = d_{1,4}(4n+1) - d_{3,4}(4n+1). Exact: psi(q)=sum q^{T_a}, psi^2, psi^4 by integer convolution."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import emit
from math import isqrt
t0 = time.time()
N = 6000
psi = [0] * N
a = 0
while a * (a + 1) // 2 < N:
    psi[a * (a + 1) // 2] = 1; a += 1
Ts = [i for i in range(N) if psi[i]]
def sq(x):
    out = [0] * N
    for i in Ts:
        for j in range(N - i):
            if x[j]: out[i + j] += x[j]
    return out
def mul_dense(x, y):
    out = [0] * N
    for i, xi in enumerate(x):
        if xi:
            for j in range(N - i):
                out[i + j] += xi * y[j]
    return out
psi2 = sq(psi)
t3 = sq(psi2)       # psi^3
t4 = [0] * N
t4 = mul_dense(psi2, psi2)
M = 2 * N + 2
sig = [0] * (4 * N + 8)
for d in range(1, 4 * N + 8):
    for m in range(d, 4 * N + 8, d): sig[m] += d
d1 = [0] * (4 * N + 8); d3 = [0] * (4 * N + 8)
for d in range(1, 4 * N + 8, 2):
    for m in range(d, 4 * N + 8, d):
        if d % 4 == 1: d1[m] += 1
        else: d3[m] += 1
bad4 = [n for n in range(N) if t4[n] != sig[2 * n + 1]]
bad2 = [n for n in range(N) if psi2[n] != d1[4 * n + 1] - d3[4 * n + 1]]
oddbad = [n for n in range(N) if (t4[n] % 2 == 1) != (isqrt(2 * n + 1) ** 2 == 2 * n + 1)]
ctrl = {}
ctrl["t4 == sigma(2n)"] = any(t4[n] != sig[2 * n] for n in range(1, N))
ctrl["t4 == sigma(2n+3)"] = any(t4[n] != sig[2 * n + 3] for n in range(N))
ctrl["t4 == sigma(2n+1)+1"] = any(t4[n] != sig[2 * n + 1] + 1 for n in range(N))
ctrl["t3 == sigma(2n+1)"] = any(t3[n] != sig[2 * n + 1] for n in range(N))
ctrl["t2 == d1-d3 of 4n+3"] = any(psi2[n] != d1[4 * n + 3] - d3[4 * n + 3] for n in range(N))
ctrl["t4 odd iff 2n+1 square: perturbed 'iff n square'"] = any((t4[n] % 2 == 1) != (isqrt(n) ** 2 == n) for n in range(N))
emit(id="H37", ok=not (bad4 or bad2 or oddbad), range="n<%d" % N, cases=3 * N, controls_failed=sum(1 for v in ctrl.values() if v),
     controls_total=len(ctrl), seconds=round(time.time() - t0, 2), detail=dict(bad4=bad4[:5], bad2=bad2[:5], oddbad=oddbad[:5], controls=ctrl))
