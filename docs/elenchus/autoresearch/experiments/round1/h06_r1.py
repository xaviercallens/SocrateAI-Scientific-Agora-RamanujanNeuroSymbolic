"""H06 round1. Iter1: l in primes 3..47, k = j*l-3 (k>0), j=1..4, N=1000. Iter2: other residue classes (controls) and exact valuation (does l^2 occur?).
Iter3: the elementary proof's mechanism checked exactly: coefficient identity p_{-k} * (q;q)^(k+3) = (q;q)^3 truncated, i.e.
(q;q)^3 = sum (-1)^m (2m+1) q^{m(m+1)/2} (Jacobi) verified to q^3000 and (1-x)^l = 1-x^l mod l. Exact ints."""
import sys, os, time, json
t0 = time.time(); N = 1000
sig = [0] * N
for a in range(1, N):
    for b in range(a, N, a): sig[b] += a
def pk(k):
    a = [1] + [0] * (N - 1)
    for n in range(1, N):
        s = 0
        for j in range(1, n + 1): s += sig[j] * a[n - j]
        a[n] = k * s // n
        assert (k * s) % n == 0
    return a
def val(x, l):
    if x == 0: return 99
    x = abs(x); c = 0
    while x % l == 0: x //= l; c += 1
    return c
primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
out = dict(rows=[]); fails = 0; cases = 0; other_pass = 0; other_tot = 0; l2 = 0
for l in primes:
    b = (-pow(8, -1, l)) % l
    for j in range(1, 5):
        k = j * l - 3
        if k <= 0: continue
        a = pk(k)
        idx = list(range(b, N, l)); cases += len(idx)
        ok = all(a[n] % l == 0 for n in idx)
        mv = min(val(a[n], l) for n in idx)
        fails += (not ok); l2 += (mv >= 2)
        for bb in range(l):
            if bb == b: continue
            other_tot += 1
            if all(a[n] % l == 0 for n in range(bb, N, l)): other_pass += 1
        out["rows"].append((l, k, b, ok, mv))
out.update(pairs=len(out["rows"]), cases=cases, failures=fails, pairs_with_val_ge2=l2, other_classes_tested=other_tot, other_classes_passing=other_pass,
           seconds=round(time.time() - t0, 1))
# iter3: Jacobi identity to q^3000 and the Frobenius step
M = 3000
c = [1] + [0] * (M - 1)
for k in range(1, M):
    for t in range(3):
        for i in range(M - 1, k - 1, -1): c[i] -= c[i - k]
jac = [0] * M
m = 0
while m * (m + 1) // 2 < M:
    jac[m * (m + 1) // 2] += (-1) ** m * (2 * m + 1); m += 1
out["jacobi_eta3_ok_to_q3000"] = c == jac
from math import comb
out["frobenius_binom_ok"] = all(comb(l, i) % l == 0 for l in primes for i in range(1, l))
print(json.dumps(out))
