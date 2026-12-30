#!/usr/bin/env python3
"""T3 -- physics test computations (mpmath, 30 digits).

Coupling of the stacking problem for honeycomb layers (fine lattice A2 of spacing a0 = C-C distance, layers at spacing d):
    E_s = const + sum_{k>=1} rho_k(s) J_k,   J_k = (1/2) T(k d),   T(z) = sum_{v in A2} omega^{c(v)} V(sqrt(|v|^2 + z^2)).
Poisson summation: T(z) = (1/A0) sum_{K in K-coset} g_z^(|K|),  A0 = (sqrt3/2) a0^2,  g_z^(kappa) = 2 pi int rho J0(kappa rho) V(sqrt(rho^2+z^2)) drho,
with K-coset norms |K|^2 = (16 pi^2/(3 a0^2)) * Q(m+1/3, n+1/3).  For V = r^(-2s): g^ = 2 pi (kappa/(2z))^(s-1) K_{s-1}(kappa z)/Gamma(s) > 0;
for V = exp(-alpha r^2): g^ = (pi/alpha) exp(-alpha z^2 - kappa^2/(4 alpha)) > 0.
 (P1) check of the Poisson form against the real-space sum (Gaussian, and r^-6 at z = a0).
 (P2) Lennard-Jones V = 4 eps ((sig/r)^12 - (sig/r)^6): sign of T(z), zero z*, couplings J_1, J_2, J_3 and the resulting
      E(AA)-E(AB), E(ABC)-E(AB) for a0 = 1.42 A, d = 3.35 A and ILLUSTRATIVE parameters sig in {3.3, 3.4, 3.5} A, eps = 2.4 meV.
 (P3) continuous shift of a Gaussian bilayer: ratio (E_SP - E_AB)/(E_AA - E_AB) as a function of alpha a0^2
      (independent of d for a single Gaussian); first-harmonic value 1/9.
Run:  python -I t3_physics.py > t3_physics.txt
"""
import mpmath as mp

mp.mp.dps = 30
PI = mp.pi


def Qf(m, k):
    return m * m + m * k + k * k


def kcoset(a0, nmax=12):
    """list of |K| for the coset vectors, with multiplicity (all vectors listed)."""
    out = []
    third = mp.mpf(1) / 3
    for m in range(-nmax, nmax + 1):
        for n in range(-nmax, nmax + 1):
            q = Qf(m + third, n + third)
            out.append(mp.sqrt(16 * PI ** 2 / (3 * a0 ** 2) * q))
    out.sort()
    return out


def T_fourier(ghat, a0, z, nmax=12):
    A0 = mp.sqrt(3) / 2 * a0 ** 2
    return sum(ghat(k, z) for k in kcoset(a0, nmax)) / A0


def ghat_pow(s):
    return lambda kap, z: 2 * PI * (kap / (2 * z)) ** (s - 1) * mp.besselk(s - 1, kap * z) / mp.gamma(s)


def ghat_gauss(alpha):
    return lambda kap, z: PI / alpha * mp.exp(-alpha * z * z - kap * kap / (4 * alpha))


# b_e coefficients (R0 - R1) by enumeration with the character
def b_coeffs(E):
    from math import isqrt
    b = [0] * (E + 1)
    M = isqrt(4 * E // 3) + 2
    for m in range(-M, M + 1):
        for k in range(-M, M + 1):
            e = Qf(m, k)
            if e <= E:
                b[e] += 1 if (m - k) % 3 == 0 else -mp.mpf(1) / 2
    return b


def T_real(V, a0, z, E=6000):
    b = b_coeffs(E)
    return sum(b[e] * V(mp.sqrt(a0 * a0 * e + z * z)) for e in range(E + 1) if b[e] != 0)


print("(P1) Poisson form vs real-space sum")
a0 = mp.mpf(1)
for alpha, z in ((mp.mpf("0.7"), mp.mpf("0.8")), (mp.mpf("0.3"), mp.mpf("1.5"))):
    tr = T_real(lambda r: mp.exp(-alpha * r * r), a0, z, 1500)
    tf = T_fourier(ghat_gauss(alpha), a0, z)
    print(f"  Gaussian alpha={alpha}, z={z}: real {mp.nstr(tr, 15)}  Fourier {mp.nstr(tf, 15)}")
z = mp.mpf(1)
tr = T_real(lambda r: r ** -6, a0, z, 6000)
tf = T_fourier(ghat_pow(3), a0, z)
print(f"  r^-6, z={z}: real (e<=6000, truncated) {mp.nstr(tr, 12)}  Fourier {mp.nstr(tf, 12)}")

print("(P2) Lennard-Jones couplings (illustrative parameters), a0 = 1.42 A, d = 3.35 A, eps = 2.4 meV")
a0 = mp.mpf("1.42")
d = mp.mpf("3.35")
eps = mp.mpf("2.4")
for sig in (mp.mpf("3.3"), mp.mpf("3.4"), mp.mpf("3.5")):
    def T_LJ(zz, sig=sig):
        return 4 * eps * (sig ** 12 * T_fourier(ghat_pow(6), a0, zz, 4) - sig ** 6 * T_fourier(ghat_pow(3), a0, zz, 4))
    def lr(zz, sig=sig):           # log of (repulsive / attractive) Fourier weights; T_LJ = 0 <=> lr = 0
        return mp.log(sig ** 6 * T_fourier(ghat_pow(6), a0, zz, 4) / T_fourier(ghat_pow(3), a0, zz, 4))
    lo, hi = mp.mpf("1.0"), mp.mpf("10.0")
    assert lr(lo) > 0 > lr(hi)
    for _ in range(50):            # bisection, interval 9 * 2^-50 A
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lr(mid) > 0 else (lo, mid)
    zstar = (lo + hi) / 2
    J = [None] + [T_LJ(k * d) / 2 for k in range(1, 5)]
    dAA = J[1] + J[3]            # rho: AA all 1; AB even k; difference over k=1..4: J1 + J3
    dABC = -J[2] + J[3] - J[4]   # ABC: k=3 ; AB: k=2,4
    print(f"  sigma={sig}: T(z) changes sign at z* = {mp.nstr(zstar, 6)} A (T>0 below);"
          f" J1={mp.nstr(J[1], 5)} J2={mp.nstr(J[2], 5)} J3={mp.nstr(J[3], 5)} meV;"
          f" E(AA)-E(AB)={mp.nstr(dAA, 5)} meV/atom, E(ABC)-E(AB)={mp.nstr(dABC, 5)} meV/atom")
# Gaussian / repulsive power for comparison: always positive
print("  repulsive r^-12 alone at z = d, 2d:", [mp.nstr(T_fourier(ghat_pow(6), a0, k * d, 6), 5) for k in (1, 2)],
      " attractive part -r^-6:", [mp.nstr(-T_fourier(ghat_pow(3), a0, k * d, 6), 5) for k in (1, 2)])

print("(P3) Gaussian bilayer, continuous shift: R = (E_SP - E_AB)/(E_AA - E_AB)")
# graphene Bravais lattice a = sqrt3 a0, basis 0 and delta = (a0, 0) ... use the fine-lattice picture:
# E(tau) - const  proportional to  sum_{G != 0} |S(G)|^2 exp(-|G|^2/(4 alpha)) cos(G.tau)
a0 = mp.mpf(1)
a = mp.sqrt(3) * a0
b1 = (2 * PI / a * 1, 2 * PI / a * (-1 / mp.sqrt(3)))
b2 = (0, 2 * PI / a * (2 / mp.sqrt(3)))
A1 = (a, 0)
A2 = (a / 2, a * mp.sqrt(3) / 2)
delta = ((A1[0] + A2[0]) / 3, (A1[1] + A2[1]) / 3)       # second basis atom of the honeycomb
assert abs(delta[0] ** 2 + delta[1] ** 2 - a0 ** 2) < mp.mpf("1e-30")


def E_shift(tau, alpha, N=10):
    s = mp.mpf(0)
    for i in range(-N, N + 1):
        for j in range(-N, N + 1):
            if i == 0 and j == 0:
                continue
            G = (i * b1[0] + j * b2[0], i * b1[1] + j * b2[1])
            ph = G[0] * delta[0] + G[1] * delta[1]
            S2 = 2 + 2 * mp.cos(ph)
            s += S2 * mp.exp(-(G[0] ** 2 + G[1] ** 2) / (4 * alpha)) * mp.cos(G[0] * tau[0] + G[1] * tau[1])
    return s


for aa in ("0.3", "0.6", "1.0", "1.5", "2.0", "3.0", "5.0", "8.0"):
    alpha = mp.mpf(aa)
    eAA = E_shift((0, 0), alpha)
    eAB = E_shift(delta, alpha)
    eSP = E_shift((3 * delta[0] / 2, 3 * delta[1] / 2), alpha)   # saddle: midway between AB (delta) and BA (2 delta)
    print(f"  alpha a0^2 = {aa}: (E_SP-E_AB)/(E_AA-E_AB) = {mp.nstr((eSP - eAB) / (eAA - eAB), 6)};  E_AA > E_SP > E_AB: {eAA > eSP > eAB}")
print("  DFT/RPA values quoted in Nery-Calandra-Mauri Table II: SP 1.58 / AA 9.7 (LDA) =", mp.nstr(mp.mpf('1.58') / mp.mpf('9.7'), 4),
      "; 1.53 / 8.8 (RPA) =", mp.nstr(mp.mpf('1.53') / mp.mpf('8.8'), 4))



