# T7 (H12 mod 7): exact computation of omega(q), f(q) and the Watson/Ramanujan
# identity  f(q^8) + 2 q omega(q) + 2 q^3 omega(-q^4) = th3(q) th3(q^2)^2 / (q^4;q^4)^2,
# then the mod-7 law and its splitting  c(8N-1) = (R(8N) - a_f(N)) / 2.
# Exact integer arithmetic throughout.  Run:  python -I t7_verify.py [NMAX]
import sys, json, time

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20000


def omega_series(N):
    """c(0..N) of omega(q) = sum q^{2k(k+1)}/(q;q^2)_{k+1}^2, by Horner nesting."""
    K = 0
    while 2 * (K + 1) * (K + 2) <= N:
        K += 1
    S = [0] * (N + 1)
    first = True
    for k in range(K, -1, -1):
        if first:
            S = [0] * (N + 1); S[0] = 1; first = False
        else:
            sh = 4 * (k + 1)
            T = [0] * (N + 1); T[0] = 1
            for i in range(sh, N + 1):
                T[i] += S[i - sh]
            S = T
        a = 2 * k + 1
        for _ in range(2):              # divide by (1 - q^a)
            for i in range(a, N + 1):
                S[i] += S[i - a]
    return S


def f_series(N):
    """a_f(0..N) of f(q) = sum q^{n^2}/(-q;q)_n^2."""
    K = 0
    while (K + 1) ** 2 <= N:
        K += 1
    S = [0] * (N + 1); S[0] = 1
    for n in range(K, 0, -1):
        # S <- 1 + q^{2n-1} * S / (1+q^n)^2   (nesting step for level n)
        for _ in range(2):
            for i in range(n, N + 1):
                S[i] -= S[i - n]
        sh = 2 * n - 1
        T = [0] * (N + 1); T[0] = 1
        for i in range(sh, N + 1):
            T[i] += S[i - sh]
        S = T
    return S


def theta3(N, step=1):
    t = [0] * (N + 1)
    k = 0
    while step * k * k <= N:
        t[step * k * k] += 1 if k == 0 else 2
        k += 1
    return t


def mul_sparse(a, b, N):
    nz = [(i, v) for i, v in enumerate(a) if v]
    out = [0] * (N + 1)
    for i, v in nz:
        for j in range(0, N + 1 - i):
            if b[j]:
                out[i + j] += v * b[j]
    return out


def div_euler(S, N, step):
    """S / (q^step; q^step)_inf via pentagonal recurrence (exact)."""
    pent = []
    k = 1
    while True:
        g1 = k * (3 * k - 1) // 2; g2 = k * (3 * k + 1) // 2
        if step * g1 > N:
            break
        sgn = -1 if k % 2 else 1      # (q;q) = 1 - q - q^2 + q^5 + ...
        pent.append((step * g1, sgn))
        if step * g2 <= N:
            pent.append((step * g2, sgn))
        k += 1
    out = [0] * (N + 1)
    for i in range(N + 1):
        v = S[i]
        for d, s in pent:
            if d > i:
                break
            v -= s * out[i - d]
        out[i] = v
    return out


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


t0 = time.time()
c = omega_series(NMAX)
t1 = time.time()
res = {"NMAX": NMAX, "time_omega_s": round(t1 - t0, 1)}
res["first_c"] = c[:16]

# --- the mod-7 law on n < NMAX
cases = viol = 0
for n in range(7, NMAX + 1, 8):
    if legendre(3 * n + 2, 7) == 1:
        cases += 1
        if c[n] % 7:
            viol += 1
res["law_mod7"] = {"cases": cases, "violations": viol}
# controls: other residues mod 8 / other sign
ctrl = {}
for r in range(8):
    for eps in (1, -1):
        tot = div = 0
        for n in range(r, NMAX + 1, 8):
            if legendre(3 * n + 2, 7) == eps:
                tot += 1; div += (c[n] % 7 == 0)
        ctrl[f"r{r}_eps{eps}"] = [div, tot]
res["controls_mod7_divisible_over_total"] = ctrl

# --- f(q) and the identity
M = NMAX // 4 + 2
a = f_series(NMAX // 8 + 2)
Nid = NMAX
lhs = [0] * (Nid + 1)
for i, v in enumerate(a):
    if 8 * i <= Nid:
        lhs[8 * i] += v
for i in range(Nid):
    if i + 1 <= Nid:
        lhs[i + 1] += 2 * c[i]
for i in range(Nid):
    e = 3 + 4 * i
    if e > Nid:
        break
    lhs[e] += 2 * c[i] * (-1) ** i
th = mul_sparse(theta3(Nid, 1), mul_sparse(theta3(Nid, 2), theta3(Nid, 2), Nid), Nid)
R = div_euler(div_euler(th, Nid, 4), Nid, 4)
mism = [i for i in range(Nid + 1) if lhs[i] != R[i]]
res["identity_checked_up_to_degree"] = Nid
res["identity_mismatches"] = len(mism)
res["identity_first_mismatch"] = mism[:5]

# --- splitting c(8N-1) = (R(8N) - a_f(N))/2 and mod 7 behaviour on N = 1,3,4 mod 7
split_ok = all(2 * c[8 * N - 1] == R[8 * N] - a[N] for N in range(1, NMAX // 8 + 1))
res["splitting_exact"] = split_ok
stat = {"N_in_class": 0, "af_zero_mod7": 0, "R_zero_mod7": 0, "both_zero": 0}
residues = {}
for N in range(1, NMAX // 8 + 1):
    if legendre(24 * N - 1, 7) == 1:
        stat["N_in_class"] += 1
        za = a[N] % 7 == 0; zr = R[8 * N] % 7 == 0
        stat["af_zero_mod7"] += za; stat["R_zero_mod7"] += zr; stat["both_zero"] += za and zr
        residues[a[N] % 7] = residues.get(a[N] % 7, 0) + 1
res["mod7_on_class_24N-1_square"] = stat
res["distribution_af_mod7_on_class"] = dict(sorted(residues.items()))
res["N_mod7_of_class"] = sorted({N % 7 for N in range(1, 200) if legendre(24 * N - 1, 7) == 1})
res["first_f"] = a[:16]
res["time_total_s"] = round(time.time() - t0, 1)
print(json.dumps(res, indent=1))

# save mod-7 / mod-big data for later scripts
with open("t7_data.json", "w") as fh:
    json.dump({"c": [str(x) for x in c], "af": [str(x) for x in a],
               "R": [str(x) for x in R]}, fh)
