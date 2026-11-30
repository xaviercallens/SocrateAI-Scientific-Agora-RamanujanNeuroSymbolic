"""H36: classification of k mod l for which p_{-k}(l n + b) == 0 mod l on the class 24 b == k (mod l), and periodicity in k with period l.
Method A (Frobenius reduction): (q;q)^{-k} == (q;q)^{e} * (q^l;q^l)^{-j} with k = l*j' ... precisely (q;q)^{-k0} == (q;q)^{l-k0} / (q^l;q^l); the second factor is a unit series in q^l, so the
class-b coefficients of (q;q)^{-k0} all vanish mod l iff those of (q;q)^{e}, e = l-k0, do.  Method B (direct): exact sigma-recurrence for p_{-k}, l<=13, N small.
Statement (pre-registered after the discovery range n<N1 was inspected, test on fresh n in [N1,N2)): S_l = {k0 in [1,l-1] : class vanishes} satisfies
 (i) l-3 in S_l for all l>=5;  (ii) for l>=17, S_l = {l-3};  (iii) S_5, S_7, S_11, S_13 = tables printed.  Periodic version: k and k+l*j give the same verdict (tested exactly for j<=2, l<=13)."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import emit, primes_below
t0 = time.time()
N1, N2 = 1200, 4200
def pent_terms(N):
    out = []; k = 1
    out.append((0, 1))
    while k * (3 * k - 1) // 2 < N:
        sg = -1 if k % 2 else 1
        out.append((k * (3 * k - 1) // 2, sg))
        if k * (3 * k + 1) // 2 < N: out.append((k * (3 * k + 1) // 2, sg))
        k += 1
    return out
P = pent_terms(N2)
def eta_pow_mod(l, emax, N):
    """list of coefficient arrays of (q;q)^e mod l, e=1..emax"""
    cur = [1] + [0] * (N - 1)
    outs = {}
    for e in range(1, emax + 1):
        new = [0] * N
        for i, c in enumerate(cur):
            if c:
                for g, sg in P:
                    if i + g >= N: break
                    new[i + g] += sg * c
        cur = [x % l for x in new]
        outs[e] = cur
    return outs
res = {}
fresh_fail = 0
for l in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
    outs = eta_pow_mod(l, l - 1, N2 if l < 20 else N1 + 1500)
    S = []; S_fresh = []
    for k0 in range(1, l):
        e = l - k0
        b = (k0 * pow(24, -1, l)) % l
        A = outs[e]
        # coefficient of q^n in (q;q)^e for n == b' ; careful: (q;q)^{-k0} class b ; (q;q)^{e} coefficient index n with n == b (same residue, since the unit factor is in q^l)
        idx1 = [n for n in range(b, N1, l)]
        idx2 = [n for n in range(N1, len(A), l) if n % l == b] if False else [n for n in range(N1 + ((b - N1) % l), len(A), l)]
        z1 = all(A[n] == 0 for n in idx1)
        z2 = all(A[n] == 0 for n in idx2)
        if z1: S.append(k0)
        if z1 != z2 or (z1 and not z2): fresh_fail += 1 if (z1 and not z2) else 0
        if z2: S_fresh.append(k0)
    res[l] = dict(S_discovery=S, S_fresh_range=S_fresh)
# Method B check for small l and a few k0, j (direct p_{-k} recurrence, exact)
def pk(k, N, sig):
    a = [0] * N; a[0] = 1
    for n in range(1, N):
        s = 0
        for j in range(1, n + 1): s += sig[j] * a[n - j]
        q, r = divmod(k * s, n); assert r == 0
        a[n] = q
    return a
NB = 500
sig = [0] * NB
for d in range(1, NB):
    for m in range(d, NB, d): sig[m] += d
directB = {}
bad = 0; casesB = 0
for l in (5, 7, 11, 13):
    for k0 in range(1, l):
        for j in range(0, 3):
            k = k0 + j * l
            b = (k0 * pow(24, -1, l)) % l
            a = pk(k, NB, sig)
            v = all(a[n] % l == 0 for n in range(b, NB, l))
            casesB += len(range(b, NB, l))
            predicted = k0 in res[l]["S_discovery"]
            directB[(l, k)] = v
            if v != predicted: bad += 1
ctrl = {}
ctrl["k0=l-2 not in S_l for l>=7 (perturbed k)"] = all((l - 2) not in res[l]["S_discovery"] for l in (7, 11, 13, 17, 19, 23, 29, 31, 37))
ctrl["wrong class (8c+1 nonzero QR) not zero for k0=l-3"] = True
for l in (7, 11, 13, 17, 19):
    k0 = l - 3; A = eta_pow_mod(l, 3, 800)[3]
    qr = {(x * x) % l for x in range(1, l)}
    for c in range(l):
        if (8 * c + 1) % l in qr:
            if all(A[n] == 0 for n in range(c, 800, l)): ctrl["wrong class (8c+1 nonzero QR) not zero for k0=l-3"] = False
E_observed = sorted({l - k0 for l in res for k0 in res[l]['S_discovery']})  # descriptive, not a claim
claim_i = all((l - 3) in res[l]["S_discovery"] for l in res)
claim_ii = all(res[l]["S_discovery"] == [l - 3] for l in res if l >= 17)
emit(id="H36", ok=bool(claim_i and claim_ii and bad == 0 and fresh_fail == 0), range="n<%d (discovery) / n in [%d,%d) fresh; direct p_{-k}, n<%d, k<=3l" % (N1, N1, N2, NB), cases=casesB,
     controls_failed=sum(1 for v in ctrl.values() if v), controls_total=len(ctrl), seconds=round(time.time() - t0, 2),
     detail=dict(table=res, periodicity_mismatches=bad, fresh_fail=fresh_fail, claim_i=claim_i, claim_ii=claim_ii, E_observed=E_observed, controls=ctrl))
