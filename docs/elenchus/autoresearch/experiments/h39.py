"""H39: Q(n) (partitions into distinct parts) is even for all n in the progression An+B  <=>  24B+1 is not a square modulo 24A (i.e. the AP contains no generalised pentagonal number).
Q(n) computed exactly (product of (1+q^m)) mod 2 AND mod 2^? ; the criterion is the elementary part: Q(n) odd iff n generalised pentagonal.
Methods: (A) Q(n) by exact DP (python ints) -> parity; (B) pentagonal-number membership; (C) modular-square criterion on (A,B)."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import emit
t0 = time.time()
N = 6000
Q = [0] * N; Q[0] = 1
for m in range(1, N):
    for i in range(N - 1, m - 1, -1):
        Q[i] += Q[i - m]
pent = set()
k = 0
while True:
    g1 = k * (3 * k - 1) // 2; g2 = k * (3 * k + 1) // 2
    if g1 >= N and g2 >= N: break
    pent.add(g1); pent.add(g2); k += 1
oddQ = {n for n in range(N) if Q[n] % 2}
mismatch = sorted(oddQ ^ {x for x in pent if x < N})
AMAX = 60
bad = 0; cases = 0; nz = 0
for A in range(1, AMAX + 1):
    squares = {(x * x) % (24 * A) for x in range(24 * A)}
    for B in range(A):
        cnt = (N - 1 - B) // A + 1
        if cnt < 40: continue
        direct_even = all(Q[A * n + B] % 2 == 0 for n in range(cnt))
        crit = ((24 * B + 1) % (24 * A)) not in squares
        cases += 1
        nz += direct_even
        if direct_even != crit: bad += 1
ctrl = {}
ctrl["perturbed: 24B-1 instead of 24B+1"] = False
for A in range(1, AMAX + 1):
    squares = {(x * x) % (24 * A) for x in range(24 * A)}
    for B in range(A):
        cnt = (N - 1 - B) // A + 1
        if cnt < 40: continue
        d = all(Q[A * n + B] % 2 == 0 for n in range(cnt))
        if d != (((24 * B - 1) % (24 * A)) not in squares): ctrl["perturbed: 24B-1 instead of 24B+1"] = True
ctrl["perturbed: modulus 12A"] = False
for A in range(1, AMAX + 1):
    squares = {(x * x) % (12 * A) for x in range(12 * A)}
    for B in range(A):
        cnt = (N - 1 - B) // A + 1
        if cnt < 40: continue
        d = all(Q[A * n + B] % 2 == 0 for n in range(cnt))
        if d != (((24 * B + 1) % (12 * A)) not in squares): ctrl["perturbed: modulus 12A"] = True
ctrl["perturbed: Q(n) mod 3 zero-AP criterion same"] = False
for A in range(1, AMAX + 1):
    squares = {(x * x) % (24 * A) for x in range(24 * A)}
    for B in range(A):
        cnt = (N - 1 - B) // A + 1
        if cnt < 40: continue
        d = all(Q[A * n + B] % 3 == 0 for n in range(cnt))
        if d != (((24 * B + 1) % (24 * A)) not in squares): ctrl["perturbed: Q(n) mod 3 zero-AP criterion same"] = True
emit(id="H39", ok=(not mismatch and bad == 0), range="Q(n), n<%d, A<=%d" % (N, AMAX), cases=cases + N, controls_failed=sum(1 for v in ctrl.values() if v),
     controls_total=len(ctrl), seconds=round(time.time() - t0, 2), detail=dict(parity_pentagonal_mismatch=mismatch[:5], AP_mismatch=bad, even_APs=nz, controls=ctrl))
