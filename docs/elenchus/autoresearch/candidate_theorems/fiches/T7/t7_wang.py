# T7: the level-2 route through Wang (arXiv:2612.08983, Lemma 5.1) for p = 7.
# Zwegers' vector H = (q^{-1/24} f(q), 2 q^{1/3} omega(q^{1/2}), ...); H0 has f at infinity and
# omega at the cusp 0 of Gamma_0(2).  Wang: G_p = (p+1) H0 - eps_p p T(p^2) H0 is WEAKLY
# HOLOMORPHIC on Gamma_0(2) (multiplier of 1/h_f, h_f = eta1^5/eta2^2), with coefficients
#   a_G(m/24) = -eps p a_H0(p^2 m/24) + (p+1 - (-m|p)) a_H0(m/24) - eps a_H0(m/(24p^2))   (5.4)
# at BOTH cusps, principal part -eps q^{-p^2/24} + p q^{-1/24} at infinity, none at 0.
# Here p = 7, eps_7 = (-3|7) = +1.
# Steps (exact integers):
#  1. G7 at infinity from (5.4) and the exact coefficients of f.
#  2. h_f*G7 is a weight-2 weakly holomorphic form on Gamma_0(2) with a pole of order 2 at
#     infinity only: it must be E*(A t^2 + B t + C), E = 2E2(2tau)-E2(tau), t = (eta1/eta2)^24.
#     Fit A,B,C on 3 coefficients, check all others.
#  3. Transform to the cusp 0 by hand (E|S = -E(tau/2)/2, t|S = 2^12/t(tau/2),
#     h_f|S = 2 (-i tau)^{3/2} eta(tau)^5/eta(tau/2)^2), giving
#        W(q) := q^{-2/3} G7^0(2tau) = (1/4) E(q) [A 2^24 q (q^2;q^2)^43/(q;q)^46 + B 2^12 (q^2;q^2)^19/(q;q)^22]
#     (requires C = 0, i.e. no pole at 0), and check (5.4) at the cusp 0 with
#     H1(2tau) = 2 q^{2/3} omega(q):  w(b) = 2[-7 c(49b+32) + (8-(-(12b+8)|7)) c(b) - c(b'')],
#     12b''+8 = (12b+8)/49.
#  4. Consequence mod 7 and the T7 law as a congruence for W on classes mod 56.
# Run: python -I t7_wang.py
import json
from fractions import Fraction

D = json.load(open("t7_data.json"))
c = [int(x) for x in D["c"]]
NC = len(c) - 1


def f_series(N):
    K = 0
    while (K + 1) ** 2 <= N: K += 1
    S = [0] * (N + 1); S[0] = 1
    for n in range(K, 0, -1):
        for _ in range(2):
            for i in range(n, N + 1): S[i] -= S[i - n]
        sh = 2 * n - 1
        T = [0] * (N + 1); T[0] = 1
        for i in range(sh, N + 1): T[i] += S[i - sh]
        S = T
    return S


def leg(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def euler_pow(N, step, e):
    """(q^step;q^step)_inf^e truncated to degree N (e may be negative), exact."""
    s = [0] * (N + 1); s[0] = 1
    if e >= 0:
        for _ in range(e):
            for k in range(1, N // step + 1):           # multiply by prod (1 - q^{step k})
                a = step * k
                for i in range(N, a - 1, -1): s[i] -= s[i - a]
    else:
        for _ in range(-e):
            for k in range(1, N // step + 1):
                a = step * k
                for i in range(a, N + 1): s[i] += s[i - a]
    return s


def mul(a, b, N):
    out = [0] * (N + 1)
    for i in range(N + 1):
        if a[i]:
            ai = a[i]
            for j in range(N + 1 - i): out[i + j] += ai * b[j]
    return out


MF = 30000
af = f_series(MF)
aH0 = lambda m: af[(m + 1) // 24] if (m + 1) % 24 == 0 and m >= -1 else 0
# 1. G7 at infinity: exponents m/24, m = 23 mod 24, m >= -49.  index j: m = 24 j - 49
JMAX = (24 * MF // 49 + 49) // 24 - 2
g = []
for j in range(JMAX + 1):
    m = 24 * j - 49
    val = -7 * aH0(49 * m) + (8 - leg(-m, 7)) * aH0(m)
    if m % 49 == 0: val -= aH0(m // 49)
    g.append(val)
print("1. G7 at infinity, first coefficients (q^{-49/24}, q^{-25/24}, q^{-1/24}, ...):", g[:8])

# 2. h_f*G7 = q^{-2} * (q;q)^5/(q^2;q^2)^2 * sum_j g_j q^j
L = JMAX
hf = mul(euler_pow(L, 1, 5), euler_pow(L, 2, -2), L)
HG = mul(hf, g, L)                         # coefficient k <-> q^{k-2}
sig = [0] * (L + 1)
for d in range(1, L + 1, 2):
    for n in range(d, L + 1, d): sig[n] += d
E = [1] + [24 * sig[n] for n in range(1, L + 1)]
tser = mul(euler_pow(L, 1, 24), euler_pow(L, 2, -24), L)   # t = q^{-1} * tser
t2ser = mul(tser, tser, L)                                    # t^2 = q^{-2} * t2ser
# E*(A t^2 + B t + C) as q^{-2} * series: A*E*t2ser + B*q*E*tser + C*q^2*E
Et2 = mul(E, t2ser, L); Et = [0] + mul(E, tser, L)[:L]; E2 = [0, 0] + E[:L - 1]
A = Fraction(HG[0], Et2[0])
B = Fraction(HG[1] - A * Et2[1], Et[1])
C = Fraction(HG[2] - A * Et2[2] - B * Et[2], E2[2])
ok2 = all(HG[k] == A * Et2[k] + B * Et[k] + C * E2[k] for k in range(L + 1))
print("2. h_f*G7 = E*(A t^2 + B t + C) with A, B, C =", A, B, C, "; checked on", L + 1, "coefficients:", ok2)

# 3. cusp 0
NB = min(NC, 400 * 49)  # need c(49b+32) for b <= BMAX
BMAX = (NC - 32) // 49
Lw = BMAX + 1
part1 = [0] + mul(euler_pow(Lw, 2, 43), euler_pow(Lw, 1, -46), Lw)[:Lw]
part2 = mul(euler_pow(Lw, 2, 19), euler_pow(Lw, 1, -22), Lw)
Ew = E[:Lw + 1] if len(E) > Lw else None
sig2 = [0] * (Lw + 1)
for d in range(1, Lw + 1, 2):
    for n in range(d, Lw + 1, d): sig2[n] += d
Ew = [1] + [24 * sig2[n] for n in range(1, Lw + 1)]
inner = [A * 2**24 * part1[k] + B * 2**12 * part2[k] for k in range(Lw + 1)]
W = [x / 4 for x in mul(Ew, inner, Lw)]
ok3 = True; bad = []
for b in range(BMAX + 1):
    m = 12 * b + 8
    rhs = -7 * c[49 * b + 32] + (8 - leg(-m, 7)) * c[b]
    if m % 49 == 0 and (m // 49 - 8) % 12 == 0 and m // 49 >= 8:
        rhs -= c[(m // 49 - 8) // 12]
    rhs *= 2
    if W[b] != rhs:
        ok3 = False; bad.append(b)
print("3. W(q) = q^{-2/3} G7^0(2 tau): first coefficients", [str(x) for x in W[:6]])
print("   (5.4) at the cusp 0 holds exactly for b <=", BMAX, ":", ok3, bad[:5])

# 4. mod 7
print("4. integrality of W:", all(Fraction(x).denominator == 1 for x in W))
Wi = [int(x) for x in W]
cls_auto = [r for r in range(7, 56, 8) if leg(3 * r + 2, 7) == -1]
cls_t7 = [r for r in range(7, 56, 8) if leg(3 * r + 2, 7) == 1]
print("   classes b mod 56 with b = 7 mod 8: automatic (sign -1):", cls_auto, " T7 (sign +1):", cls_t7)
for name, cl in (("automatic", cls_auto), ("T7", cls_t7)):
    tot = sum(1 for b in range(BMAX + 1) if b % 56 in cl)
    z = sum(1 for b in range(BMAX + 1) if b % 56 in cl and Wi[b] % 7 == 0)
    print(f"   w(b) = 0 mod 7 on {name} classes: {z}/{tot}")
# all classes mod 56: which are identically 0 mod 7 on the computed range?
zero_classes = [r for r in range(56) if all(Wi[b] % 7 == 0 for b in range(r, BMAX + 1, 56))]
print("   classes r mod 56 with w(56n+r) = 0 mod 7 for all computed n:", zero_classes)
json.dump({"A": str(A), "B": str(B), "C": str(C)}, open("t7_wang_constants.json", "w"))
