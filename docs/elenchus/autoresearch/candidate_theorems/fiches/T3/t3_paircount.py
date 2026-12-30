#!/usr/bin/env python3
"""T3 / H131 -- checks of the pair-count formula, of the generating function b(q), and of the 3D assembly.

(1) Geometric pair counts.  Fine lattice A2 = {(m,k)}, norm Q = m^2+mk+k^2; class c(m,k) = (m-k) mod 3.
    Honeycomb layer of type t = the points of class != t.  For every pair of types (t,u) we count, from coordinates,
    the ordered pairs (atom a of layer t in one cell of the class-0 sublattice, atom b of layer u) with Q(b-a) = e,
    divided by 2 (atoms per cell and layer).  Claim: t = u  -> R0 + R1 ;  t != u -> (R0 + 3 R1)/2.
    Here R0(e) = r_A(e/3), R1(e) = (r_A(e) - R0(e))/2, r_A from an independent enumeration.  Exact integers.
(2) sum_e (R0(e) - R1(e)) q^e = prod (1-q^j)^3/(1-q^{3j})  (Borwein b(q)), exact to e <= EMAX;
    and the identity 3 a(q^3) - a(q) = 2 b(q).
(3) Modular check (mpmath): b(e^{-2 pi t}) = c(e^{-2 pi/(3t)}) / (sqrt(3) t), c(q) = sum q^{Q(m+1/3, n+1/3)} > 0.
(4) 3D assembly: direct Gaussian lattice sums for the stackings AA, AB, ABC, ABAC (floats, mpmath 30 digits) against
    E_s = const + (b(q)/2) sum_{k>=1} rho_k(s) x^{k^2}, q = exp(-alpha a0^2), x = exp(-alpha d^2).
Run:  python -I t3_paircount.py > t3_paircount.txt
"""
from fractions import Fraction as F
from math import isqrt
import itertools
import mpmath as mp

EMAX = 3000


def Q(m, k):
    return m * m + m * k + k * k


def rA_list(n):
    r = [0] * (n + 1)
    M = isqrt(4 * n // 3) + 2
    for a in range(-M, M + 1):
        for b in range(-M, M + 1):
            e = Q(a, b)
            if e <= n:
                r[e] += 1
    return r


rA = rA_list(EMAX)
R0 = [rA[e // 3] if e % 3 == 0 else 0 for e in range(EMAX + 1)]
R1 = [F(rA[e] - R0[e], 2) for e in range(EMAX + 1)]

# (1) geometric counts for each ordered pair of types
reps = [(0, 0), (1, 0), (2, 0)]          # one point of each class: classes 0, 1, 2
M = isqrt(4 * EMAX // 3) + 6
ok1 = True
for t in range(3):
    for u in range(3):
        cnt = [0] * (EMAX + 1)
        for (am, ak) in reps:
            if (am - ak) % 3 == t:
                continue                 # a must be an atom of layer t
            for bm in range(am - M, am + M + 1):
                for bk in range(ak - M, ak + M + 1):
                    if (bm - bk) % 3 == u:
                        continue         # b must be an atom of layer u
                    e = Q(bm - am, bk - ak)
                    if e <= EMAX:
                        cnt[e] += 1
        for e in range(EMAX + 1):
            want = R0[e] + R1[e] if t == u else (R0[e] + 3 * R1[e]) / 2
            if F(cnt[e], 2) != want:
                ok1 = False
                print("MISMATCH", t, u, e, cnt[e], want)
print(f"(1) per-type-pair counts = R0+R1 (same) / (R0+3R1)/2 (different), all 9 pairs, e <= {EMAX}: {ok1}")

# word formula (consequence of (1) by averaging) checked for all words of length <= 6 at e <= 60
ok_w, nw = True, 0
for L in range(1, 7):
    for s in itertools.product(range(3), repeat=L):
        nw += 1
        for k in range(L):
            rho = F(sum(s[i] == s[(i + k) % L] for i in range(L)), L)
            for e in range(61):
                P = sum((R0[e] + R1[e]) if s[i] == s[(i + k) % L] else (R0[e] + 3 * R1[e]) / 2 for i in range(L)) / L
                if P != R0[e] + R1[e] + (1 - rho) * (R1[e] - R0[e]) / 2:
                    ok_w = False
print(f"    word formula P_s(k,e) = R0+R1+(1-rho_k)(R1-R0)/2 for all {nw} words of length <= 6, all k, e <= 60: {ok_w}")

# (2) generating function
b = [1] + [0] * EMAX
for j in range(1, EMAX + 1):
    for _ in range(3):
        for i in range(EMAX, j - 1, -1):
            b[i] -= b[i - j]
for j in range(3, EMAX + 1, 3):
    for i in range(j, EMAX + 1):
        b[i] += b[i - j]
ok2 = all(R0[e] - R1[e] == b[e] for e in range(EMAX + 1))
a3 = [rA[e // 3] if e % 3 == 0 else 0 for e in range(EMAX + 1)]
ok2b = all(3 * a3[e] - rA[e] == 2 * b[e] for e in range(EMAX + 1))
print(f"(2) R0 - R1 = coefficients of (q;q)^3/(q^3;q^3), e <= {EMAX}: {ok2};  3a(q^3) - a(q) = 2b(q): {ok2b}")
print("    first coefficients of b:", b[:16])

# (3) modular transformation (numerical, 30 digits)
mp.mp.dps = 30


def b_num(q, N=40):
    s = mp.mpf(0)
    w = mp.exp(2j * mp.pi / 3)
    for m in range(-N, N + 1):
        for n in range(-N, N + 1):
            s += (w ** ((m - n) % 3)) * q ** Q(m, n)
    return mp.re(s)


def c_num(q, N=40):
    s = mp.mpf(0)
    third = mp.mpf(1) / 3
    for m in range(-N, N + 1):
        for n in range(-N, N + 1):
            mm, nn = m + third, n + third
            s += q ** (mm * mm + mm * nn + nn * nn)
    return s


def b_prod(q, N=400):
    p = mp.mpf(1)
    for j in range(1, N):
        p *= (1 - q ** j) ** 3 / (1 - q ** (3 * j))
    return p


for t in (mp.mpf("0.4"), mp.mpf("0.8"), mp.mpf("1.5")):
    q = mp.exp(-2 * mp.pi * t)
    lhs = b_num(q)
    rhs = c_num(mp.exp(-2 * mp.pi / (3 * t))) / (mp.sqrt(3) * t)
    print(f"(3) t={t}: b(q) lattice = {mp.nstr(lhs, 20)}, product = {mp.nstr(b_prod(q), 20)}, c(q')/(sqrt3 t) = {mp.nstr(rhs, 20)}")

# (4) 3D assembly: direct sums
mp.mp.dps = 20


def word_rho(s, k):
    L = len(s)
    return F(sum(s[i] == s[(i + k) % L] for i in range(L)), L)


def energy_direct(s, alpha, a0, d, NM=14, KZ=12):
    """energy per atom (1/2 sum over other atoms) by direct enumeration, layers at z = j d."""
    L = len(s)
    tot = mp.mpf(0)
    natoms = 0
    for i in range(L):
        for (am, ak) in reps:
            if (am - ak) % 3 == s[i]:
                continue
            natoms += 1
            for dz in range(-KZ, KZ + 1):
                u = s[(i + dz) % L]
                zz = (dz * d) ** 2
                for bm in range(am - NM, am + NM + 1):
                    for bk in range(ak - NM, ak + NM + 1):
                        if (bm - bk) % 3 == u:
                            continue
                        if dz == 0 and bm == am and bk == ak:
                            continue
                        r2 = a0 * a0 * Q(bm - am, bk - ak) + zz
                        tot += mp.exp(-alpha * r2)
    return tot / (2 * natoms)


words = {"AA": (0,), "AB": (0, 1), "ABC": (0, 1, 2), "ABAC": (0, 1, 0, 2)}
for alpha, a0, d in ((mp.mpf("1.0"), mp.mpf(1), mp.mpf("1.2")), (mp.mpf("0.6"), mp.mpf(1), mp.mpf("1.0"))):
    q = mp.exp(-alpha * a0 * a0)
    x = mp.exp(-alpha * d * d)
    bq = b_prod(q)
    E = {w: energy_direct(s, alpha, a0, d) for w, s in words.items()}
    print(f"(4) alpha={alpha}, a0={a0}, d={d}: b(q)={mp.nstr(bq, 12)}")
    for w in ("AB", "ABC", "ABAC"):
        pred = bq / 2 * sum((word_rho(words[w], k) - 1) * x ** (k * k) for k in range(1, 13))
        print(f"    E({w}) - E(AA): direct {mp.nstr(E[w] - E['AA'], 15)}   formula {mp.nstr(pred, 15)}")
    print(f"    order E(ABC) < E(ABAC) < E(AB) < E(AA): {E['ABC'] < E['ABAC'] < E['AB'] < E['AA']}")
