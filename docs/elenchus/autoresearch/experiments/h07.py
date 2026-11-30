"""H07: overpartitions at primes N == 7 (mod 8): pbar(N) == 64 (mod 128) if N == 7 (mod 16), == 0 (mod 128) if N == 15 (mod 16).
Found on primes < 2400 (discovery), tested on primes 2400 <= N < NN (holdout). Also the known congruences as calibration."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import primes_below, emit, v2
t0 = time.time()
NN = 30000
# pbar GF = 1/theta4, theta4 = 1 + 2 sum (-1)^n q^(n^2)
sq = []
n = 1
while n * n < NN:
    sq.append((n * n, 2 * (-1) ** n)); n += 1
a = [0] * NN
a[0] = 1
for i in range(1, NN):
    s = 0
    for e, c in sq:
        if e > i:
            break
        s += c * a[i - e]
    a[i] = -s
assert a[:6] == [1, 2, 4, 8, 14, 24]
pr = [p for p in primes_below(NN) if p % 8 == 7]
A = [p for p in pr if p % 16 == 7]
B = [p for p in pr if p % 16 == 15]
okA = all(a[p] % 128 == 64 for p in A)
okB = all(a[p] % 128 == 0 for p in B)
disc = [p for p in pr if p < 2400]
okdisc = all((a[p] % 128 == 64) == (p % 16 == 7) and (a[p] % 128 in (0, 64)) for p in disc)
known64 = all(a[N] % 64 == 0 for N in range(7, NN, 8))
known40 = all(a[N] % 40 == 0 for N in range(35, NN, 40))
allN = list(range(7, NN, 8))
# controls: the same claims applied to ALL N == 7, 15 (mod 16) (composites included) or with modulus 256
cA = all(a[N] % 128 == 64 for N in allN if N % 16 == 7)
cB = all(a[N] % 128 == 0 for N in allN if N % 16 == 15)
c256 = all(a[p] % 256 == 64 for p in A)
cmix = all(a[p] % 128 == 64 for p in pr)
ctrl = dict(claimA_for_all_N_incl_composite=cA, claimB_for_all_N_incl_composite=cB, mod256_version=c256,
            same_value_for_all_primes_7_mod_8=cmix)
bad = [p for p in A if a[p] % 128 != 64][:5], [p for p in B if a[p] % 128 != 0][:5]
emit(id="H07", ok=okA and okB and known64 and known40 and not any(ctrl.values()), range="N<%d" % NN,
     cases=len(pr) + len(allN), controls_failed=sum(1 for x in ctrl.values() if not x), controls_total=len(ctrl),
     seconds=round(time.time() - t0, 2),
     detail=dict(primes_tested=len(pr), A_count=len(A), B_count=len(B), claimA=okA, claimB=okB, discovery_ok=okdisc,
                 known_pbar_8n7_mod64=known64, known_pbar_40n35_mod40=known40, counterexamples=bad, controls=ctrl))
