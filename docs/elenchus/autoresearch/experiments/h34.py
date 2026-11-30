"""H34: arithmetic progressions on which p(An+B) == 0 mod l identically.
Claim: for l in {5,7,11} and 1<=A<=AMAX, 0<=B<A, p(An+B)==0 (mod l) for all n with An+B<N  iff  l | A and 24B == 1 (mod l)
(i.e. the AP lies inside Ramanujan's class); for l in {2,3,13,17,19,23} no AP at all.
p(n) mod M, M=product of the primes, by Euler's pentagonal recurrence (exact integers reduced mod M)."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import emit
t0 = time.time()
L = (2, 3, 5, 7, 11, 13, 17, 19, 23)
M = 1
for l in L: M *= l
N = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
AMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 300
p = [0] * N
p[0] = 1
pent = []
k = 1
while k * (3 * k - 1) // 2 < N:
    pent.append((k * (3 * k - 1) // 2, k * (3 * k + 1) // 2, 1 if k % 2 else -1)); k += 1
for n in range(1, N):
    s = 0
    for g1, g2, sg in pent:
        if g1 > n: break
        t = p[n - g1]
        if g2 <= n: t += p[n - g2]
        s += t if sg > 0 else -t
    p[n] = s % M
found = {l: [] for l in L}
predicted = {l: [] for l in L}
cases = 0
for l in L:
    pl = [x % l for x in p]
    inv24 = pow(24, -1, l) if l > 3 else None
    for A in range(1, AMAX + 1):
        for B in range(A):
            cnt = (N - 1 - B) // A + 1
            if cnt < 100: continue
            cases += 1
            if all(pl[A * n + B] == 0 for n in range(cnt)):
                found[l].append((A, B))
            if l in (5, 7, 11) and A % l == 0 and (24 * B - 1) % l == 0:
                if cnt >= 100: predicted[l].append((A, B))
agree = {l: found[l] == predicted[l] for l in L}
# controls: (i) positive control present, (ii) perturbed function p(n)+(n%l==0) kills the Ramanujan AP, (iii) wrong class
ctrl = {}
ctrl["positive: (5,4) found"] = (5, 4) in found[5]
ctrl["positive: (7,5) found"] = (7, 5) in found[7]
ctrl["positive: (11,6) found"] = (11, 6) in found[11]
ctrl["perturbed p(n)+1 mod 5: AP (5,4) gone"] = not all(((p[5 * n + 4] + 1) % 5) == 0 for n in range(N // 5 - 1))
ctrl["wrong class (5,3) not zero"] = not all(p[5 * n + 3] % 5 == 0 for n in range(N // 5 - 1))
ctrl["wrong class (7,4) not zero"] = not all(p[7 * n + 4] % 7 == 0 for n in range(N // 7 - 1))
emit(id="H34", ok=all(agree.values()), range="p(n), n<%d, A<=%d, l<=23" % (N, AMAX), cases=cases,
     controls_failed=sum(1 for v in ctrl.values() if v), controls_total=len(ctrl), seconds=round(time.time() - t0, 2),
     detail=dict(found_counts={l: len(found[l]) for l in L}, predicted_counts={l: len(predicted[l]) for l in L}, agree=agree,
                 extra_found={l: [x for x in found[l] if x not in predicted[l]][:10] for l in L},
                 missed={l: [x for x in predicted[l] if x not in found[l]][:10] for l in L}, controls_ok=ctrl))
