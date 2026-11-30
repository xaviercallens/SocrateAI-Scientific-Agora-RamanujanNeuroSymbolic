"""H04 round 2 (deep).  Exact integers only, single process.
Part 1  theorem-level identity (quintuple product): for a = +-2b (mod m), f_{m,a,b}(q)*(q^m;q^m) = q^b * sum_n (-1)^n [q^(m n(3n+1)/2+3nb) + q^(m n(3n+1)/2-(3n+1)b)].
        Cross-check: product algorithm (theta_ratio) vs lacunary series, N=2500, m=5..13 family pairs; third algorithm (log-derivative recurrence) on 3 pairs N=1000.
Part 2  zero sets from the formula c(n)=sum_E eps_E p((n-E)/m) in a window far beyond the last zero; PRE-REGISTERED prediction R (see H04.md): zero set = trivial set
        {n: n < first exponent of class n mod m} plus the single near-cancellation n = E1+m when E2 = E1+m and eps2 = -eps1. Verified for all primes 5<=m<=Mmax.
Part 3  falsification: composite moduli (prediction: zero set infinite iff some residue class mod m has no exponent), perturbed identities (must fail)."""
import sys, os, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _qint import theta_ratio, mul_1m, partitions, primes_below, emit
t0 = time.time()


def a_of(m, b):
    a = (2 * b) % m
    return min(a, m - a)


def exps(m, b, Emax):
    """exponents (E, eps) of q^b * sum_n (-1)^n[...] with 0<=E<=Emax"""
    K = int((2 * Emax / (3 * m)) ** 0.5) + b + 6
    T = []
    for n in range(-K, K + 1):
        sg = -1 if n % 2 else 1
        base = m * n * (3 * n + 1) // 2
        for e in (base + 3 * n * b, base - (3 * n + 1) * b):
            E = e + b
            if 0 <= E <= Emax:
                T.append((E, sg))
    T.sort()
    return T


def classes(m, b, Emax):
    cl = {r: [] for r in range(m)}
    for E, s in exps(m, b, Emax):
        cl[E % m].append((E // m, s))
    return cl


def class_zeros(cl_r, J, p):
    """zero j in 0..J-1 of c_j = sum eps p(j - j_t)"""
    Z = []
    for j in range(J):
        s = 0
        for (jt, e) in cl_r:
            if jt > j:
                break
            s += e * p[j - jt]
        if s == 0:
            Z.append(j)
    return Z


def predicted(cl_r, J):
    """pre-registered rule R: zero iff j < j1, or (j == j1+1, j2 == j1+1, eps2 == -eps1)."""
    j1, e1 = cl_r[0]
    Z = set(range(min(j1, J)))
    if len(cl_r) > 1:
        j2, e2 = cl_r[1]
        if j2 == j1 + 1 and e2 == -e1 and j1 + 1 < J:
            Z.add(j1 + 1)
    return Z


out = {}
# ---------------- Part 1
fam_ok = {}
N1 = 2500
for m in (5, 7, 11, 13):
    for b in range(1, (m - 1) // 2 + 1):
        a = a_of(m, b)
        s = theta_ratio(N1, m, a, b)
        g = s[:]
        for k in range(m, N1, m):
            mul_1m(g, k)
        L = [0] * N1
        for E, e in exps(m, b, N1 - 1):
            L[E] += e
        # and c(n) from partitions
        fam_ok["%d:%d/%d" % (m, a, b)] = (g == L)
out["identity_checked_pairs"] = len(fam_ok)
out["identity_all_true"] = all(fam_ok.values())


def logderiv(N, m, a, b):
    """third algorithm: n c_n = - sum_{k=1}^n g(k) c_{n-k}, g(k)=sum_{d|k} e_d d, e_d=+1 (d=+-a mod m), -1 (d=+-b mod m)"""
    gk = [0] * (N + 1)
    for d in range(1, N + 1):
        r = d % m
        e = 1 if r in (a, m - a) else (-1 if r in (b, m - b) else 0)
        if e:
            for k in range(d, N + 1, d):
                gk[k] += e * d
    c = [0] * N
    c[0] = 1
    for n in range(1, N):
        s = 0
        for k in range(1, n + 1):
            if gk[k]:
                s += gk[k] * c[n - k]
        assert s % n == 0
        c[n] = -s // n
    return c


ld = {}
for (m, a, b) in ((11, 1, 5), (13, 1, 6), (7, 2, 1)):
    c3 = logderiv(1000, m, a, b)
    ld["%d:%d/%d" % (m, a, b)] = (c3 == theta_ratio(1000, m, a, b))
out["logderiv_agrees"] = ld
out["t_part1"] = round(time.time() - t0, 1)

# ---------------- Part 2
Mmax = 71
pmax = 3 * Mmax * Mmax // 5 + 400
p = partitions(pmax)
summary = {}
mismatch = []
nonexp = 0
for m in primes_below(Mmax + 1):
    if m < 5:
        continue
    worst = (-1, None)
    for b in range(1, (m - 1) // 2 + 1):
        Emax_guess = m * m * m // 4 + 5 * m * m + 2000
        cl = classes(m, b, Emax_guess * 2)
        last = -1
        for r in range(m):
            J = (Emax_guess * 2) // m
            J = min(J, pmax)
            zs = class_zeros(cl[r], min(J, 3 * m * m // 5 + 300), p)
            pr = predicted(cl[r], min(J, 3 * m * m // 5 + 300))
            if set(zs) != pr:
                mismatch.append((m, b, r, sorted(set(zs) ^ pr)[:5]))
            if zs:
                last = max(last, m * zs[-1] + r)
        if last > worst[0]:
            worst = (last, a_of(m, b), b)
    summary[m] = worst
out["max_zero_by_m"] = {str(k): v for k, v in summary.items()}
out["rule_R_mismatches"] = mismatch[:20]
out["rule_R_n_mismatch"] = len(mismatch)
out["primes_tested"] = len(summary)
out["t_part2"] = round(time.time() - t0, 1)

# ---------------- Part 3: composite moduli and perturbations
comp = {}
Ncomp = 1500
for m in (6, 8, 9, 10, 12, 14, 15):
    for b in range(1, m // 2 + 1):
        if (2 * b) % m == 0:
            continue
        a = a_of(m, b)
        if a == b or a == 0:
            continue
        hit = {E % m for E, e in exps(m, b, 10 * 10 ** 6 // 10 // 1)} if False else {E % m for E, e in exps(m, b, 60 * m * m)}
        pred_infinite = len(hit) < m
        s = theta_ratio(Ncomp, m, a, b)
        late = [n for n in range(Ncomp // 2, Ncomp) if s[n] == 0]
        obs_infinite = len(late) > 0
        comp["%d:%d/%d" % (m, a, b)] = (pred_infinite, obs_infinite)
out["composite_pred_vs_obs"] = comp
out["composite_all_agree"] = all(x == y for x, y in comp.values())
# perturbations of the identity: must FAIL (return False = perturbation is detected)
pert = {}
m, b = 11, 5
a = a_of(m, b)
Np = 600
s = theta_ratio(Np, m, a, b)
g = s[:]
for k in range(m, Np, m):
    mul_1m(g, k)
def lac(sign_fn=lambda n: -1 if n % 2 else 1, shift=0, plus=True):
    L = [0] * Np
    K = 60
    for n in range(-K, K + 1):
        sg = sign_fn(n)
        base = m * n * (3 * n + 1) // 2
        for e in (base + 3 * n * b, base - (3 * n + 1) * b):
            E = e + b + shift
            if 0 <= E < Np:
                L[E] += sg
    return L
pert["unperturbed"] = (g == lac())
pert["drop_sign"] = (g == lac(lambda n: 1))
pert["shift_exponent_by_1"] = (g == lac(shift=1))
pert["wrong_b_(b=4,a=1)"] = (theta_ratio(Np, 11, 1, 4)[:Np] == lac())
g2 = s[:]
for k in range(1, Np):
    mul_1m(g2, k)
pert["multiply_by_(q;q)_instead"] = (g2 == lac())
out["perturbations_equal_to_lacunary"] = pert
out["perturbations_ok"] = pert["unperturbed"] and not any(v for k, v in pert.items() if k != "unperturbed")
out["seconds"] = round(time.time() - t0, 1)
emit(id="H04", round=2, ok=bool(out["identity_all_true"] and not mismatch and out["composite_all_agree"] and out["perturbations_ok"]), **out)
