"""H06 round 2 (deep test). Exact integer arithmetic only (numpy int64 with modulus small enough that no overflow
occurs: M^2*N < 9e18; checked by assert). CPU, single process.
Independent algorithm B (this file): P=1/prod(1-q^m) from Euler's pentagonal recurrence, then k-th power by
binary exponentiation (truncated convolution) modulo M. Algorithm A (round 1, sigma recurrence, exact big ints) is
re-run on a smaller range and compared coefficient by coefficient modulo l^2.
Statement S(l,k): p_{-k}(l n + b) = 0 mod l for all n, 8b = -1 mod l, k = -3 mod l (l odd prime; any integer k)."""
import json, time, sys
import numpy as np
t0 = time.time()
def conv(a, b, N, M):
    assert M * M * N < 9 * 10**18
    return np.convolve(a, b)[:N] % M
def eta_series(N, M):
    """E = prod (1-q^m) mod M via Euler pentagonal numbers."""
    e = np.zeros(N, dtype=np.int64)
    m = 0
    while True:
        done = True
        for g in sorted({(3*m*m - m)//2, (3*m*m + m)//2}):
            if g < N:
                e[g] = (e[g] + (-1) ** m) % M; done = False
        if done and m > 0: break
        m += 1
    return e
def inv_series(e, N, M):
    """inverse of series with e[0]=1 mod M by Newton-free simple recurrence over pentagonal support (O(N sqrt N))."""
    nz = [(i, int(e[i])) for i in range(1, N) if e[i]]
    p = np.zeros(N, dtype=np.int64); p[0] = 1
    for n in range(1, N):
        s = 0
        for i, c in nz:
            if i > n: break
            s -= c * int(p[n - i])
        p[n] = s % M
    return p
def power(base, k, N, M):
    r = np.zeros(N, dtype=np.int64); r[0] = 1 % M
    b = base.copy()
    while k:
        if k & 1: r = conv(r, b, N, M)
        k >>= 1
        if k: b = conv(b, b, N, M)
    return r
def pk_mod(k, N, M, cache={}):
    """coefficients of prod(1-q^m)^(-k) mod M, any integer k (k<0 means positive power of eta)."""
    key = (N, M)
    if key not in cache:
        e = eta_series(N, M); cache[key] = (e, inv_series(e, N, M))
    e, p = cache[key]
    return power(p, k, N, M) if k >= 0 else power(e, -k, N, M)
def primes_upto(n):
    s = [True] * (n + 1); out = []
    for i in range(2, n + 1):
        if s[i]:
            out.append(i)
            for j in range(i * i, n + 1, i): s[j] = False
    return out
def bcls(l): return (-pow(8, -1, l)) % l
R = {}
# ---- (1) big range, algorithm B ----
N = 6000
ncases = 0; npairs = 0; fails = []; v2 = []
Lmax = 151
for l in primes_upto(Lmax):
    if l < 3: continue
    b = bcls(l); M = l * l
    for j in range(0, 6):
        k = j * l - 3
        if k == 0: continue
        a = pk_mod(k, N, M)
        idx = a[b::l]
        ncases += len(idx); npairs += 1
        if np.any(idx % l): fails.append((l, k))
        # exact l-adic structure: how many have val>=2 (a == 0 mod l^2)
        if not np.any(idx % M): v2.append((l, k))
R["big"] = dict(N=N, primes="3..%d" % Lmax, pairs=npairs, cases=ncases, failures=fails, all_zero_mod_l2=v2,
                includes_negative_k_and_k_eq_minus3=True, seconds=round(time.time() - t0, 1))
# ---- (2) cross-check A (sigma recurrence, exact big ints) vs B mod l^2 ----
NA = 700
sig = [0] * NA
for d in range(1, NA):
    for m in range(d, NA, d): sig[m] += d
def pk_A(k):
    a = [1] + [0] * (NA - 1)
    for n in range(1, NA):
        s = sum(sig[j] * a[n - j] for j in range(1, n + 1))
        q, r = divmod(k * s, n); assert r == 0; a[n] = q
    return a
mism = 0; ncmp = 0
for (l, k) in [(5, 2), (5, 7), (7, 4), (7, 11), (11, 8), (13, 10), (13, 23), (17, 14), (19, 16), (3, 3), (3, 6), (29, 26), (5, 1), (7, 2), (23, 20), (31, 28)]:
    A = pk_A(k); Bv = pk_mod(k, NA, l * l)
    for n in range(NA):
        ncmp += 1
        if A[n] % (l * l) != int(Bv[n]): mism += 1
R["crosscheck_A_vs_B"] = dict(N=NA, pairs=16, coefficient_comparisons=ncmp, mismatches=mism)
# ---- (3) falsification (perturbations that should fail) ----
F = {}
def count_fail(arr, mod): return int(np.count_nonzero(arr % mod))
Nf = 3000
# 3a: k = -3 + d (mod l), d in +-1..+-3, on class b; expected failure (most) -- but sporadic pass possible
pert = {}; tot = 0; refuted = 0; sporadic_pass = []
for l in primes_upto(61):
    if l < 5: continue
    b = bcls(l); M = l * l
    for d in (1, 2, 3, -1, -2, -3):
        k = l - 3 + d
        if k <= 0: continue
        a = pk_mod(k, Nf, M)
        tot += 1
        if np.any(a[b::l] % l): refuted += 1
        else: sporadic_pass.append((l, k, d))
pert = dict(total=tot, refuted=refuted, sporadic_survivors=sporadic_pass)
F["k_perturbed_class_b"] = pert
# 3b: correct k, wrong class c != b: pass iff 8c+1 is a non-residue mod l (prediction), else fails (generically)
pred_ok = 0; pred_tot = 0; pred_viol = []
for l in primes_upto(61):
    if l < 5: continue
    for j in (1, 2, 3):
        k = j * l - 3; a = pk_mod(k, Nf, l)
        res = {(x * x) % l for x in range(1, l)}
        for c in range(l):
            if c == bcls(l): continue
            z = not np.any(a[c::l] % l)
            nonres = ((8 * c + 1) % l) not in res and (8 * c + 1) % l != 0
            pred_tot += 1
            if z == nonres: pred_ok += 1
            else: pred_viol.append((l, k, c, z, nonres))
F["other_classes_vs_nonresidue_prediction"] = dict(total=pred_tot, agree=pred_ok, violations=pred_viol)
# 3c: the same congruence modulo l^2 on class b (expected to fail: Jacobi factor (2m+1) has valuation exactly 1)
f2 = 0; t2 = 0
for l in primes_upto(61):
    if l < 5: continue
    b = bcls(l)
    for j in (1, 2):
        k = j * l - 3; a = pk_mod(k, Nf, l * l); t2 += 1
        if np.any(a[b::l] % (l * l)): f2 += 1
F["modulus_l_squared_class_b"] = dict(total=t2, refuted=f2)
# 3d: composite moduli. squarefree odd m = l1 l2 with k=-3 mod m, 8b=-1 mod m: predicted TRUE (CRT). m = l^2: predicted FALSE.
comp = {}
for (m, ps) in [(15, (3, 5)), (21, (3, 7)), (35, (5, 7)), (33, (3, 11)), (105, (3, 5, 7)), (55, (5, 11))]:
    b = (-pow(8, -1, m)) % m
    ok = True
    for j in (1, 2, 3):
        k = j * m - 3
        a = pk_mod(k, Nf, m)
        ok &= not np.any(a[b::m] % m)
    comp["m=%d" % m] = ok
for (m, l) in [(9, 3), (25, 5), (49, 7)]:
    b = (-pow(8, -1, m)) % m
    ok = True
    for j in (1, 2, 3):
        k = j * m - 3
        a = pk_mod(k, Nf, m)
        ok &= not np.any(a[b::m] % m)
    comp["m=%d (prime square; predicted false)" % m] = ok
F["composite_moduli_all_true_means_congruence_holds"] = comp
# 3e: l = 2 has no class b (8 not invertible); l=3 allowed (statement extends to l=3)
a = pk_mod(3, Nf, 3); F["l3_k3_b1"] = not np.any(a[1::3] % 3)
# 3f: sign error control: p_{+k} (eta^{+k}) instead of eta^{-k} at k=l-3, class b
sg = 0; sgt = 0
for l in primes_upto(61):
    if l < 7: continue
    k = l - 3; a = pk_mod(-k, Nf, l); sgt += 1
    if np.any(a[bcls(l)::l] % l): sg += 1
F["sign_flipped_eta_pos_power"] = dict(total=sgt, refuted=sg)
# 3g: mechanism test, full-series statement: for every class c, coefficient-level formula
# p_{-k}(n) = sum_{m>=0, m(m+1)/2 <= n, m(m+1)/2 = n mod l} (-1)^m (2m+1) g((n-m(m+1)/2)/l)  mod l, g from Frobenius of 1/eta(q^l)^{j}
mech_bad = 0; mech_tot = 0
Nm = 2000
for l in (5, 7, 11, 13):
    for j in (1, 2):
        k = j * l - 3
        a = pk_mod(k, Nm, l)
        # G(q) = prod(1-q^m)^(-j) mod l with N/l terms
        g = pk_mod(j, Nm // l + 1, l)
        for n in range(Nm):
            s = 0; m = 0
            while m * (m + 1) // 2 <= n:
                t = m * (m + 1) // 2
                if (n - t) % l == 0: s += (-1) ** m * (2 * m + 1) * int(g[(n - t) // l])
                m += 1
            mech_tot += 1
            if (s - int(a[n])) % l: mech_bad += 1
F["mechanism_coefficient_formula_all_n"] = dict(total=mech_tot, mismatches=mech_bad)
R["falsification"] = F
R["seconds"] = round(time.time() - t0, 1)
print(json.dumps(R))
