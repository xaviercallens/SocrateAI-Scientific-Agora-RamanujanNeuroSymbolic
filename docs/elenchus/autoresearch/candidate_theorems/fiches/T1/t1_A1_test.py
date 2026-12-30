# T1 fiche: test of a physical reading of A1 (predictions in t1_A1_predictions.txt, written before the run).
# Exact rational arithmetic on N coefficients in Baxter's variable x.
# Run: python -I t1_A1_test.py > t1_A1_test.txt
from fractions import Fraction as F
import mpmath as mp

N = 220

def mul(a, b):
    c = [F(0)]*N
    for i in range(N):
        if a[i]:
            ai = a[i]
            for k in range(N - i):
                c[i+k] += ai*b[k]
    return c

def inv(a):
    b = [F(0)]*N; b[0] = F(1)/a[0]
    for m in range(1, N):
        b[m] = -sum(a[k]*b[m-k] for k in range(1, m+1))/a[0]
    return b

def prod(cond):
    r = [F(0)]*N; r[0] = F(1)
    for e in range(1, N):
        if cond(e):
            r = [r[i] - (r[i-e] if i >= e else 0) for i in range(N)]
    return r

def sub(a, k):
    r = [F(0)]*N
    for i in range(N):
        if i*k < N: r[i*k] += a[i]
    return r

def shift(a, s): return ([F(0)]*s + list(a))[:N]
def neg(a): return [(-1)**i*c for i, c in enumerate(a)]          # f(-x)
def add(a, b, s=1): return [p + s*q for p, q in zip(a, b)]
def scal(a, s): return [s*p for p in a]
def theta_log(f): return mul([i*c for i, c in enumerate(f)], inv(f))

Q = prod(lambda e: True)
Ginv = prod(lambda e: e % 5 in (1, 4)); Hinv = prod(lambda e: e % 5 in (2, 3))
G, H = inv(Ginv), inv(Hinv)
Q3 = sub(Q, 3); Q3sqi = inv(mul(Q3, Q3))
HQ = mul(H, Q)
# H161 components in y = x^3 (computed from u directly, no closed form used)
u = mul(H, Ginv)
NN = N
uq = None
# u to x^(3N) is needed for A_i(x^3) to x^N: we only need A_i up to index N//3 -> u to N suffices
A = [[u[3*n + r] if 3*n + r < N else F(0) for n in range(N)] for r in range(3)]
A0, A1, A2 = (sub(a, 3) for a in A)
P3 = None
def j(r):  # j_r(x^3)
    return sub(prod(lambda e: e % 15 in (r % 15, (15 - r) % 15, 0)), 3)
j1, j2, j3, j4, j5, j6, j7 = (j(r) for r in range(1, 8))
P3 = mul(mul(mul(mul(j1, j4), mul(j5, j5)), j6), inv(mul(mul(mul(j2, j3), j3), j7)))
C = mul(mul(HQ, P3), Q3sqi)
rho1 = mul(C, A0); rho2 = mul(C, shift(A2, 2)); TA1 = mul(C, shift(A1, 1))
# Baxter's own formulas (Campbell 2405.08425, sec. 5.1)
H9Q9 = sub(HQ, 9)
rho1B = mul(mul(HQ, add(mul(G, Q), shift(H9Q9, 2))), Q3sqi)
rho2B = mul(mul(HQ, shift(H9Q9, 2)), Q3sqi)
R = mul(mul(Q, sub(Q, 5)), Q3sqi)
L = N - 3
print("controls: rho1 = Baxter rho1:", rho1[:L] == rho1B[:L], "; rho2 = Baxter rho2:", rho2[:L] == rho2B[:L])
closed = scal(mul(mul(HQ, mul(mul(j2, j7), inv(j3))), Q3sqi), -1)
print("T_A1 = -x f(-x,-x^4)(j2 j7/j3)(x^3)/Q(x^3)^2 :", TA1[:L] == shift(closed, 1)[:L])
print("T_A1 first terms:", [int(c) for c in TA1[:16]])

# ordered library
tlz = add(scal(theta_log(H), 5), scal(theta_log(G), -5)); tlz[0] += 1; tlz = scal(tlz, -1)   # theta log z, z = G^5/(x H^5)
Q5 = sub(Q, 5)
tlk = add(add(add(add(scal(theta_log(G), 3), scal(theta_log(Q5), 2)), scal(theta_log(H), -2)), theta_log(Q)),
          scal(theta_log(Q3), -3))
tlk[0] += F(-1, 3)   # kappa = x^(-1/3) ... (prefactor corrected, see PHYSIQUE_2026-12-29.md)
rhobar = scal(add(rho1, scal(rho2, 2)), F(1, 3))
print("L3 control (ordered): theta log kappa = rho-bar * theta log z :", tlk[:L] == mul(rhobar, tlz)[:L])

# disordered library (formal in x; physical x < 0)
Px = prod(lambda e: e % 2 == 1)                       # (x;x^2)
H6 = sub(H, 6)
rhod = scal(shift(mul(mul(mul(G, H6), sub(Px, 3)), inv(Px)), 1), -1)
tlzd = add(scal(theta_log(H), 5), scal(theta_log(G), -5)); tlzd[0] += 1        # z_d = -x H^5/G^5
num6 = prod(lambda e: e % 6 in (2, 4)); num6 = mul(num6, prod(lambda e: e % 6 == 3)); num6 = mul(num6, prod(lambda e: e % 6 == 3))
den6 = mul(prod(lambda e: e % 6 in (1, 5)), mul(prod(lambda e: e % 6 == 0), prod(lambda e: e % 6 == 0)))
kd = mul(mul(mul(mul(mul(H, H), H), mul(Q5, Q5)), inv(mul(G, G))), mul(num6, inv(den6)))
tlkd = theta_log(kd)
print("L3 control (disordered): theta log kappa_d = rho_d * theta log z_d :", tlkd[:L] == mul(rhod, tlzd)[:L])
# low-activity series of rho_d in z (Campbell (1.6) / (5.3)): invert z_d(x)
M = 7
zd = scal(shift(mul(mul(mul(mul(H, H), mul(H, H)), H), inv(mul(mul(mul(G, G), mul(G, G)), G))), 1), -1)
def compose(f, g, m=M):
    res = [F(0)]*m; p = [F(1)] + [F(0)]*(m-1)
    for k in range(m):
        if k:
            p2 = [F(0)]*m
            for i in range(m):
                for kk in range(m - i): p2[i+kk] += p[i]*g[kk]
            p = p2
        res = [r + f[k]*pk for r, pk in zip(res, p)]
    return res
xz = [F(0), F(1)] + [F(0)]*(M-2)
for _ in range(M):
    e = compose(zd[:M], xz)
    xz = [xi - (ei - (1 if i == 1 else 0))/zd[1] for i, (xi, ei) in enumerate(zip(xz, e))]
print("rho_d as a series in z:", [str(c) for c in compose(rhod[:M], xz)])

lib = {"1": [F(1)] + [F(0)]*(N-1), "rho1": rho1, "rho2": rho2, "tlz": tlz, "tlk": tlk,
       "rho_d": rhod, "tlz_d": tlzd, "tlk_d": tlkd,
       "rho_d(-x)": neg(rhod), "tlz_d(-x)": neg(tlzd), "tlk_d(-x)": neg(tlkd)}

def solve(target, names, rows_fit=40, rows_check=L):
    cols = [lib[n] for n in names]
    m = len(cols)
    Mx = [[cols[c][r] for c in range(m)] + [target[r]] for r in range(rows_fit)]
    # Gaussian elimination
    piv = []; row = 0
    for col in range(m):
        p = next((r for r in range(row, rows_fit) if Mx[r][col] != 0), None)
        if p is None: continue
        Mx[row], Mx[p] = Mx[p], Mx[row]
        pv = Mx[row][col]; Mx[row] = [v/pv for v in Mx[row]]
        for r in range(rows_fit):
            if r != row and Mx[r][col] != 0:
                f = Mx[r][col]; Mx[r] = [a - f*b for a, b in zip(Mx[r], Mx[row])]
        piv.append(col); row += 1
    if any(Mx[r][m] != 0 for r in range(row, rows_fit)):
        return None
    c = [F(0)]*m
    for r, col in enumerate(piv): c[col] = Mx[r][m]
    ok = all(sum(c[i]*cols[i][r] for i in range(m)) == target[r] for r in range(rows_check))
    return (dict(zip(names, c)), ok)

print()
print("L2 controls:")
lib["R"] = R; lib["rhobar"] = rhobar
print("  R in span(1, rho1, rho2):", solve(R, ["1", "rho1", "rho2"]))
print("  rho-bar in span(1, rho1, rho2):", solve(rhobar, ["1", "rho1", "rho2"]))
del lib["R"], lib["rhobar"]
print()
print("L1: T_A1 in the span of the whole library (11 functions, rational constants)?")
names = list(lib)
res = solve(TA1, names)
print("  result:", "inconsistent on the first 40 coefficients (no relation)" if res is None else res)

# also with x-shifts of the ordered quantities (x^k rho, k = -2..2) -- larger library
ext = {}
for n in ["rho1", "rho2", "tlz", "tlk", "rho_d", "rho_d(-x)"]:
    for k in (1, 2):
        ext[f"x^{k} {n}"] = shift(lib[n], k)
lib.update(ext)
res = solve(TA1, list(lib), rows_fit=60)
print(f"L1': with x and x^2 times the main quantities ({len(lib)} functions):",
      "no relation" if res is None else res)

print()
print("C2: (T_A1 - T_c)/R_B as s -> 0 (mpmath, 60 digits)")
mp.mp.dps = 60
Tc = -(1 + mp.sqrt(5))/10; rc = (5 - mp.sqrt(5))/10
def jr(r, y): return mp.qp(y**r, y**15)*mp.qp(y**(15-r), y**15)*mp.qp(y**15, y**15)
for inv_s in (40, 80, 120, 160):
    s = mp.mpf(1)/inv_s; x = mp.exp(-2*mp.pi*s); y = x**3
    jj = {r: jr(r, y) for r in (2, 3, 7)}
    Qy = mp.qp(y, y); HQx = mp.qp(x, x**5)*mp.qp(x**4, x**5)*mp.qp(x**5, x**5)
    TA = -x*HQx*jj[2]*jj[7]/jj[3]/Qy**2
    r1 = HQx*(jr(7, y) - y*jj[2])/Qy**2; r2 = x**2*HQx*jj[3]/Qy**2
    RB = mp.qp(x, x)*mp.qp(x**5, x**5)/Qy**2
    print(f"  1/s={inv_s}: (T_A1-T_c)/R_B = {mp.nstr((TA - Tc)/RB, 15)}, (rho1-rho_c)/R_B = {mp.nstr((r1-rc)/RB, 12)},"
          f" (rho2-rho_c)/R_B = {mp.nstr((r2-rc)/RB, 12)}")
phi = (1 + mp.sqrt(5))/2
lam = -1/(3*mp.sqrt(5)*phi**2)
print(f"  candidate closed form lambda = -1/(3 sqrt5 phi^2) = {mp.nstr(lam, 15)} (fitted after seeing the numbers;"
      f" |diff| at 1/s=160: {mp.nstr(abs((TA - Tc)/RB - lam), 3)})")
print(f"  equivalently T_A1/rho2 = -phi^2/sqrt5 - phi*R_B + ... : (T_A1/rho2 + phi^2/sqrt5)/R_B at 1/s=160 ="
      f" {mp.nstr((TA/r2 + phi**2/mp.sqrt(5))/RB, 12)}, -phi = {mp.nstr(-phi, 12)}")
print(f"  critical values: T_c = -(1+sqrt5)/10 = -phi/5 = {mp.nstr(-phi/5, 15)}; rho_c = 1/(sqrt5 phi) = {mp.nstr(1/(mp.sqrt(5)*phi), 15)}")
