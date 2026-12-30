"""Fiche T8: twining genera of all 2- and 3-power classes of M24, closed forms, and the
group-theoretic (Sylow / Gannon) congruences.

Run:  python -I t8_sylow.py [DMAX]   (default 20000)
Convention: list G with G[D+1] = coefficient of X^D in the D-generating series.
"""
import math
import os
import sys
import time
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t8_series import mul, inv, power, euler, dilate, theta3, theta4, psi, sparse_mul, sigma

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
L = DMAX + 2
Ly = L // 4 + 2
t0 = time.time()
out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


def c(G, D):
    return G[D + 1]


def v_p(n, p):
    if n == 0:
        return 10 ** 6
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


# base series (as in t8_verify.py)
th3, th4 = theta3(L), theta4(L)
Lx2 = L // 2 + 2
ps = psi(Ly)
A1 = sparse_mul(th3, dilate(inv(mul(ps, ps, Ly), Ly), 4, L), L)
t3x, t4x = theta3(Lx2), theta4(Lx2)
A2 = sparse_mul(th3, dilate(inv(mul(t3x, t3x, Lx2), Lx2), 2, L), L)
A3 = sparse_mul(th4, dilate(inv(mul(t4x, t4x, Lx2), Lx2), 2, L), L)
G0 = [A1[i] + 4 * ((A2[i - 1] + A3[i - 1]) if i >= 1 else 0) for i in range(L)]
Eq = euler(Ly)
Gm2 = sparse_mul(th4, dilate(power(Eq, -6, Ly), 4, L), L)
GZ = [2 * x for x in G0]
say("base series done %.1fs" % (time.time() - t0))


def Phi2(N):
    """phi_2^{(N)} = 1 + 24/(N-1) sum sigma(k)(q^k - N q^{Nk})  (Cheng 2010, App. B)"""
    s = [Fraction(0)] * Ly
    s[0] = Fraction(1)
    for k in range(1, Ly):
        s[k] += Fraction(24, N - 1) * sigma(k)
        if N * k < Ly:
            s[N * k] -= Fraction(24 * N, N - 1) * sigma(k)
    return s


def lin(*pairs):
    s = [Fraction(0)] * Ly
    for a, f in pairs:
        for i in range(Ly):
            s[i] += a * f[i]
    return s


def eta_quot(scale, exps):
    """scale * prod_m (q^m;q^m)^{e_m}  (the q-power prefactor is q^0 in all cases used)"""
    r = [1] + [0] * (Ly - 1)
    for m, e in exps:
        r = mul(r, power(dilate(Eq, m, Ly), e, Ly), Ly)
    return [Fraction(scale * x) for x in r]


P2, P3, P4, P8 = Phi2(2), Phi2(3), Phi2(4), Phi2(8)
# (chi_g, f_g): Cheng 2010 eq. (2.5), (2.12), (C.6); Gannon 2016 sec. 2 (eta quotients)
TW = {
    "2A": (8, lin((Fraction(4, 3), P2))),
    "2B": (0, eta_quot(2, [(1, 8), (2, -4)])),
    "3A": (6, lin((Fraction(3, 2), P3))),
    "3B": (0, eta_quot(2, [(1, 6), (3, -2)])),
    "4A": (0, eta_quot(2, [(2, 8), (4, -4)])),
    "4B": (4, lin((Fraction(-1, 3), P2), (Fraction(2), P4))),
    "4C": (0, eta_quot(2, [(1, 4), (2, 2), (4, -2)])),
    "8A": (2, lin((Fraction(-1, 2), P4), (Fraction(7, 3), P8))),
}
# Cheng's form of 4A must agree with Gannon's eta quotient
f4A_cheng = lin((Fraction(1, 3), P2), (Fraction(-3), P4), (Fraction(14, 3), P8))
say("4A: Cheng (C.6) == 2 eta(2t)^8/eta(4t)^4 :", f4A_cheng == TW["4A"][1])

# M24 character data (columns of the character table, GHV 2010 / Gannon 2016 Table 1),
# A_n(g) for n = 0..7 with A_n = conjugate pairs / doubled irreps as in Cheng (2010)
A = [-2, 90, 462, 1540, 4554, 11592, 27830, 61686]
An = {"2A": [-2, -6, 14, -28, 42, -56, 86, -138],
      "2B": [-2, 10, -18, 20, -38, 72, -90, 118],
      "3A": [-2, 0, -6, 10, 0, -18, 20, 0],
      "3B": [-2, 6, 0, -14, 12, 0, -16, 30],
      "4A": [-2, -6, -2, 4, -6, -8, 6, 6],
      "4B": [-2, 2, -2, -4, 2, 8, -2, -10],
      "4C": [-2, 2, 6, -4, -6, 0, 6, -2],
      "8A": [-2, -2, -2, 0, -2, 0, 2, -2]}
E3 = power(Eq, 3, 8)
for g in sorted(TW):
    chi, f = TW[g]
    h = [Fraction(An[g][n]) - Fraction(chi * A[n], 24) for n in range(8)]
    pred = [-sum(E3[j] * h[n - j] for j in range(n + 1)) for n in range(8)]
    say("%s: f_g matches character table for A_0..A_7: %s" % (g, all(f[n] == pred[n] for n in range(8))))

Z = {"1A": GZ}
for g in sorted(TW):
    chi, f = TW[g]
    den = 1
    for x in f:
        den = den * x.denominator // math.gcd(den, x.denominator)
    fi = [int(x * den) for x in f]
    part = mul(dilate(fi, 4, L), Gm2, L)
    tot = [Fraction(chi, 12) * G0[i] + Fraction(part[i], den) for i in range(L)]
    assert all(x.denominator == 1 for x in tot), g
    Z[g] = [int(x) for x in tot]
say("all twining genera integral; %.1fs" % (time.time() - t0))

rng = [D for D in range(1, DMAX + 1) if D % 4 in (0, 3)]

# ---- closed forms for 3A and 3B
E12 = dilate(power(euler(L // 12 + 2), -2, L // 12 + 2), 12, L)
t4_9 = dilate(theta4(L // 9 + 2), 9, L)
cf3A = mul([3 * a - b for a, b in zip(t4_9, th4)], E12, L)
cf3B = [2 * x for x in mul(th4, E12, L)]
say("3A closed form  X F_3A == (3 theta4(X^9) - theta4(X)) / (X^12;X^12)^2 :", cf3A == Z["3A"])
say("3B closed form  X F_3B == 2 theta4(X) / (X^12;X^12)^2 :", cf3B == Z["3B"])
d18 = [D for D in range(-1, DMAX + 1) if (c(GZ, D) - c(Z["3A"], D)) % 18]
say("Z - Z_3A divisible by 18 coefficientwise:", not d18)

# ---- Sylow 3: c_3A = c_3B = 0 on D = 1 mod 3  ==>  27 | c
r1 = [D for D in rng if D % 3 == 1]
say("D=1 mod 3: c_3A = c_3B = 0 for all %d cases: %s" %
    (len(r1), all(c(Z["3A"], D) == 0 and c(Z["3B"], D) == 0 for D in r1)))
say("D=1 mod 3: 27 | c_Z for all: %s ; min v_3 = %d ; #(81 | c) = %d of %d" %
    (all(c(GZ, D) % 27 == 0 for D in r1), min(v_p(c(GZ, D), 3) for D in r1),
     sum(c(GZ, D) % 81 == 0 for D in r1), len(r1)))

# ---- 2-adic: Gannon's congruence for the p=2, 1A section (valid for every virtual character)
rel = [D for D in range(-1, DMAX + 1)
       if (c(GZ, D) - (7 * c(Z["2A"], D) - 6 * c(Z["2B"], D) + 8 * c(Z["4A"], D) + 24 * c(Z["4B"], D)
                       + 32 * c(Z["4C"], D) - 64 * c(Z["8A"], D))) % 1024]
say("Gannon 1A-section congruence mod 1024 holds for all D:", not rel, rel[:5])
for cls in (3, 7, 0, 4):
    Ds = [D for D in rng if D % 8 == cls]
    row = []
    for g in ("1A", "2A", "2B", "4A", "4B", "4C", "8A"):
        zs = sum(c(Z[g], D) == 0 for D in Ds)
        mv = min(v_p(c(Z[g], D), 2) for D in Ds)
        row.append("%s: zeros %d/%d, min v2 %s" % (g, zs, len(Ds), mv if mv < 10 ** 6 else "inf"))
    say("D=%d mod 8 -> " % cls + " | ".join(row))
for cls, mod in ((3, 16), (11, 16)):
    Ds = [D for D in rng if D % mod == cls]
    row = []
    for g in ("1A", "2A", "4A", "4B", "4C", "8A"):
        zs = sum(c(Z[g], D) == 0 for D in Ds)
        mv = min(v_p(c(Z[g], D), 2) for D in Ds)
        row.append("%s: zeros %d/%d, min v2 %s" % (g, zs, len(Ds), mv if mv < 10 ** 6 else "inf"))
    say("D=%d mod %d -> " % (cls, mod) + " | ".join(row))
# ---- closed forms for 2A and 4B (Cheng (2.13): chi * theta1(z+1/N) theta1(1/N-z) / theta1(1/N)^2)
ip8 = dilate(inv(psi(L // 8 + 2), L // 8 + 2), 8, L)
say("2A closed form  X F_2A == 2 theta3(X) / psi(X^4)^2 :", [2 * x for x in A1] == Z["2A"])
say("4B closed form  X F_4B == 2 / psi(X^8) :", [2 * x for x in ip8] == Z["4B"])
say("all c_g even for g in 2A,2B,4A,4B,4C,8A,3A,3B:",
    all(x % 2 == 0 for g in TW for x in Z[g]))
D3 = [D for D in rng if D % 8 == 3]
say("D=3 mod 8: min v2(c_4A) = %d, min v2(c_4C) = %d, min v2(c_8A) = %d, min v2(8c_4A+32c_4C-64c_8A) = %d"
    % (min(v_p(c(Z["4A"], D), 2) for D in D3), min(v_p(c(Z["4C"], D), 2) for D in D3),
       min(v_p(c(Z["8A"], D), 2) for D in D3),
       min(v_p(8 * c(Z["4A"], D) + 32 * c(Z["4C"], D) - 64 * c(Z["8A"], D), 2) for D in D3)))
say("total %.1fs" % (time.time() - t0))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t8_sylow_out.txt"), "w",
          encoding="utf-8") as fo:
    fo.write("\n".join(out) + "\n")
