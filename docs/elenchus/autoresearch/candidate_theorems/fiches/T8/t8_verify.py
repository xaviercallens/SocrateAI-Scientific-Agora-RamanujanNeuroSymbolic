"""Fiche T8: exact verification of H14 (b)-(d) to D <= DMAX, the identities used in
the proofs, and the M24 twining-genus tests (2B, 3A, 3B, and 5A, 7A as controls).

Run:  python -I t8_verify.py [DMAX]     (default DMAX = 20000)
Index convention: a list G with G[D+1] = coefficient of X^D (so X*F(X) is stored).
"""
import sys
import time
from fractions import Fraction

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from t8_series import (mul, inv, power, euler, dilate, theta3, theta4, psi,
                       sparse_mul, sigma)

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
L = DMAX + 2            # indices 0..DMAX+1  <->  D = -1..DMAX
Ly = L // 4 + 2         # length in y = X^4
t0 = time.time()
out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


def c(G, D):
    return G[D + 1]


# ---------------------------------------------------------------- method A
# phi_{0,1} = 4 sum_i (theta_i(z)/theta_i(0))^2 ; in the D-variable X:
# X*F0 = theta3(X)/psi(X^4)^2 + 4X theta3(X)/theta3(X^2)^2 + 4X theta4(X)/theta4(X^2)^2
th3 = theta3(L)
th4 = theta4(L)
Lx2 = L // 2 + 2
ps = psi(Ly)
A1 = dilate(inv(mul(ps, ps, Ly), Ly), 4, L)
A1 = sparse_mul(th3, A1, L)
t3x = theta3(Lx2)
A2 = dilate(inv(mul(t3x, t3x, Lx2), Lx2), 2, L)
A2 = sparse_mul(th3, A2, L)
t4x = theta4(Lx2)
A3 = dilate(inv(mul(t4x, t4x, Lx2), Lx2), 2, L)
A3 = sparse_mul(th4, A3, L)
G0 = [A1[i] + 4 * ((A2[i - 1] + A3[i - 1]) if i >= 1 else 0) for i in range(L)]
say("method A (theta quotients) done, %.1fs" % (time.time() - t0))
bad = [D for D in range(-1, DMAX + 1) if D % 4 in (1, 2) and c(G0, D) != 0]
say("phi01: D = 1,2 mod 4 coefficients vanish:", not bad)
assert not bad
say("phi01 first values c(-1),c(0),c(3),c(4),c(7),c(8):",
    [c(G0, D) for D in (-1, 0, 3, 4, 7, 8)])
assert [c(G0, D) for D in (-1, 0, 3, 4, 7)] == [1, 10, -64, 108, -513]

# ---------------------------------------------------------------- method B
# phi_{-2,1} = -theta_1^2/eta^6  ->  X*F_{-2} = theta4(X) * (X^4;X^4)^{-6}
E = euler(Ly)
Gm2 = sparse_mul(th4, dilate(power(E, -6, Ly), 4, L), L)
say("phi_{-2,1} first values c(-1),c(0),c(3),c(4),c(7):",
    [c(Gm2, D) for D in (-1, 0, 3, 4, 7)])
assert [c(Gm2, D) for D in (-1, 0)] == [1, -2]
bad = [D for D in range(-1, DMAX + 1) if (c(G0, D) - c(Gm2, D)) % 12]
say("Lemma 1 check  c_{0,1}(D) = c_{-2,1}(D) mod 12 for all -1<=D<=%d:" % DMAX, not bad)
assert not bad

GZ = [2 * x for x in G0]          # Z_K3 = 2 phi_{0,1}
say("Z_K3: c(-1),c(0),c(3),c(4),c(7) =", [c(GZ, D) for D in (-1, 0, 3, 4, 7)])
say("time %.1fs" % (time.time() - t0))

# ---------------------------------------------------------------- claims (b)-(d)
def is_3m2(D):
    if D % 3:
        return False
    k = D // 3
    r = int(k ** 0.5)
    while r * r > k:
        r -= 1
    while (r + 1) * (r + 1) <= k:
        r += 1
    return r * r == k


rng = range(1, DMAX + 1)
b_cases = [D for D in rng if D % 3 == 1 and c(GZ, D) != 0 or (D % 3 == 1 and c(GZ, D) == 0)]
b_cases = [D for D in rng if D % 4 in (0, 3) and D % 3 == 1]
b_viol = [D for D in b_cases if c(GZ, D) % 3]
say("(b) D=1 mod 3, 0<D<=%d (D=0,3 mod 4): cases %d, violations %d" % (DMAX, len(b_cases), len(b_viol)))
c_cases = [D for D in rng if D % 4 in (0, 3) and D % 3 == 0]
c_viol = [D for D in c_cases if (c(GZ, D) % 3 == 0) == is_3m2(D)]
say("(c) 3|D: cases %d (of which D=3m^2: %d), violations %d"
    % (len(c_cases), sum(is_3m2(D) for D in c_cases), len(c_viol)))
d_cases = [D for D in rng if D % 8 in (0, 3, 4)]
d_viol = [D for D in d_cases if c(GZ, D) % 8]
say("(d) D=0,3,4 mod 8: cases %d, violations %d" % (len(d_cases), len(d_viol)))
assert not b_viol and not c_viol and not d_viol

# sharper forms proved in the fiche
v = [D for D in c_cases if is_3m2(D) and c(GZ, D) % 3 != 1]
say("Thm: c_Z(3m^2) = 1 mod 3 for m>=1: violations", len(v))
assert not v
# c_Z(8k+7) = 2 [x^{k+1}] 1/psi(x) mod 8
ip = inv(psi(DMAX // 8 + 3), DMAX // 8 + 3)
v = [D for D in rng if D % 8 == 7 and (c(GZ, D) - 2 * ip[(D + 1) // 8]) % 8]
say("Thm: c_Z(8k+7) = 2[x^(k+1)](1/psi) mod 8: violations", len(v))
assert not v
# D = 2 mod 3 explicit:  c_Z(D) = 2 [X^(D+1)] theta4(X^9) (X^12;X^12)^-2  mod 3
Lz = L
w = sparse_mul(dilate(theta4(L // 9 + 2), 9, L), dilate(power(euler(L // 12 + 2), -2, L // 12 + 2), 12, L), L)
v = [D for D in range(-1, DMAX + 1) if D % 3 == 2 and (c(GZ, D) - 2 * w[D + 1]) % 3]
say("Thm: c_Z(D) mod 3 for D=2 mod 3 via theta4(X^9)/eta(12tau)^2: violations", len(v))
assert not v


def v_p(n, p):
    if n == 0:
        return 99
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


say("post hoc valuations of c_Z on 0<D<=%d:" % DMAX)
say("  min v_3 on D=1 mod 3:", min(v_p(c(GZ, D), 3) for D in b_cases))
for cls, mod in ((0, 8), (4, 8), (3, 8), (7, 8), (8, 16), (12, 16), (28, 32)):
    vals = [v_p(c(GZ, D), 2) for D in rng if D % mod == cls]
    say("  min v_2 on D=%d mod %d: %d" % (cls, mod, min(vals)))

# ---------------------------------------------------------------- twining genera
# Z_g = chi(g)/12 phi_{0,1} + T_g(tau) phi_{-2,1};  in X:  X*Z_g = chi/12 X*F0 + T_g(X^4) X*F_{-2}
say("")
say("Twining genera (M24).  T_g candidates from Cheng 2010 (2.5),(C.6) and an eta quotient for 3B:")
Lq = Ly


def Lambda_series(N, scale):
    """scale * phi_2^{(N)} with phi_2^{(N)} = 1 + 24/(N-1) sum sigma(k)(q^k - N q^{Nk})"""
    s = [Fraction(0)] * Lq
    s[0] = Fraction(1)
    for k in range(1, Lq):
        s[k] += Fraction(24, N - 1) * sigma(k)
        if N * k < Lq:
            s[N * k] -= Fraction(24, N - 1) * N * sigma(k)
    return [scale * x for x in s]


Eq = euler(Lq)
T = {}
T["3B"] = (0, [2 * x for x in mul(power(Eq, 6, Lq), power(dilate(Eq, 3, Lq), -2, Lq), Lq)])
t4q = theta4(Lq)
T["2B"] = (0, [2 * x for x in power(t4q, 4, Lq)])
T["3A"] = (6, Lambda_series(3, Fraction(3, 2)))    # (2p/(p+1)) phi_2^(p), p=3
T["5A"] = (4, Lambda_series(5, Fraction(5, 3)))
T["7A"] = (3, Lambda_series(7, Fraction(7, 4)))

# check 2B against Cheng (C.6): 16 q d/dq log(eta(t) eta(4t)^2 / eta(2t)^3)
chk = [Fraction(0)] * 60
chk[0] = Fraction(16 * 3, 24)
for k in range(1, 60):
    # q d/dq log eta(m tau) = m/24 - m * sum sigma(j) q^{mj}
    val = 0
    for m, e in ((1, 1), (4, 2), (2, -3)):
        if k % m == 0:
            val += -e * m * sigma(k // m)
    chk[k] = Fraction(16 * val)
say("2B: 2*theta4^4 equals 16 q dlog(eta eta(4)^2/eta(2)^3) to q^59:",
    all(chk[k] == T["2B"][1][k] for k in range(60)))

# check each T_g against M24 character data (GHV 2010 Table 1; decompositions of A_1..A_7)
# T_g = -(q;q)^3 * sum_n (A_n(g) - chi(g) A_n / 24) q^n
A = [-2, 90, 462, 1540, 4554, 11592, 27830, 61686]
An = {"3A": [-2, 0, -6, 10, 0, -18, 20, 0],
      "3B": [-2, 6, 0, -14, 12, 0, -16, 30],
      "2B": [-2, 10, -18, 20, -38, 72, -90, 118]}
E3 = power(Eq, 3, 8)
for g in ("3A", "3B", "2B"):
    chi = T[g][0]
    h = [Fraction(An[g][n]) - Fraction(chi * A[n], 24) for n in range(8)]
    pred = [-sum(E3[j] * h[n - j] for j in range(n + 1)) for n in range(8)]
    ok = all(Fraction(T[g][1][n]) == pred[n] for n in range(8))
    say("%s: T_g matches M24 character values for A_0..A_7: %s" % (g, ok))

say("")
for g in ("3B", "3A", "2B", "5A", "7A"):
    chi, Tg = T[g]
    if isinstance(Tg[0], Fraction):
        den = 1
        for x in Tg:
            den = den * x.denominator // __import__("math").gcd(den, x.denominator)
        Ti = [int(x * den) for x in Tg]
    else:
        den, Ti = 1, Tg
    part = sparse_mul(Ti, [0] * 0 + Gm2, L) if False else mul(dilate(Ti, 4, L), Gm2, L)
    tot = [Fraction(chi, 12) * G0[i] + Fraction(part[i], den) for i in range(L)]
    assert all(x.denominator == 1 for x in tot), g
    Gg = [int(x) for x in tot]
    T[g] = (chi, Tg, Gg)
    say("%s (chi=%d): c_g(-1),c_g(0),c_g(3),c_g(4),c_g(7) = %s; all integer"
        % (g, chi, [c(Gg, D) for D in (-1, 0, 3, 4, 7)]))

say("")
say("PHYSICS.md test: c_g(D) = 0 mod 3 on D = 1 mod 3 (0<D<=%d, D=0,3 mod 4):" % DMAX)
for g in ("3A", "3B"):
    Gg = T[g][2]
    nz = sum(1 for D in b_cases if c(Gg, D) != 0)
    v3 = [D for D in b_cases if c(Gg, D) % 3]
    cong = [D for D in range(-1, DMAX + 1) if (c(Gg, D) - c(GZ, D)) % 3]
    pat = [D for D in c_cases if (c(Gg, D) % 3 == 0) == is_3m2(D)]
    say("  %s: violations of 3|c_g: %d ; nonzero c_g among %d cases: %d ; "
        "c_g = c mod 3 everywhere: %s ; 3m^2 law for c_g violations: %d"
        % (g, len(v3), len(b_cases), nz, not cong, len(pat)))
say("Mod 8 analogue with 2B:")
G2 = T["2B"][2]
cong8 = [D for D in range(-1, DMAX + 1) if (c(G2, D) - c(GZ, D)) % 8]
cong16 = [D for D in range(-1, DMAX + 1) if (c(G2, D) - c(GZ, D)) % 16]
z3 = [D for D in rng if D % 8 == 3 and c(G2, D) != 0]
say("  c_2B = c mod 8 everywhere: %s ; mod 16: %s (first failures %s)" % (not cong8, not cong16, cong16[:5]))
say("  c_2B(D) = 0 exactly for all D = 3 mod 8: %s" % (not z3))
for cls in (0, 4, 7):
    vals = [v_p(c(G2, D), 2) for D in rng if D % 8 == cls]
    say("  min v_2(c_2B) on D=%d mod 8: %d" % (cls, min(vals)))
say("Controls 5A, 7A:")
G5 = T["5A"][2]
say("  5A: c_5A = c mod 5 everywhere:", all((c(G5, D) - c(GZ, D)) % 5 == 0 for D in range(-1, DMAX + 1)),
    "; c_5A(D)=0 for all 5|D>0:", all(c(G5, D) == 0 for D in rng if D % 5 == 0 and D % 4 in (0, 3)),
    "; 5|c_5A for 5|D:", all(c(G5, D) % 5 == 0 for D in rng if D % 5 == 0))
G7 = T["7A"][2]
say("  7A: c_7A = c mod 7 everywhere:", all((c(G7, D) - c(GZ, D)) % 7 == 0 for D in range(-1, DMAX + 1)))
for r in range(7):
    zs = [D for D in rng if D % 7 == r and D % 4 in (0, 3)]
    say("    D=%d mod 7: #zero c_7A = %d of %d ; #(7|c) = %d" %
        (r, sum(c(G7, D) == 0 for D in zs), len(zs), sum(c(G7, D) % 7 == 0 for D in zs)))
say("3B zero pattern by class mod 3 and mod 4:")
G3 = T["3B"][2]
for r3 in range(3):
    for r4 in (0, 3):
        zs = [D for D in rng if D % 3 == r3 and D % 4 == r4]
        say("    D=%d mod 3, D=%d mod 4: zeros %d of %d" % (r3, r4, sum(c(G3, D) == 0 for D in zs), len(zs)))
say("total time %.1fs" % (time.time() - t0))

with open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),
                                     "t8_verify_out.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
