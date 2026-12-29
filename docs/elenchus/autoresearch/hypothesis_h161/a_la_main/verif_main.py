"""Vérifie chaque calcul « à la main » du document H161 (entiers exacts, bibliothèque standard + sympy)."""
from fractions import Fraction
import sympy as sp

NQ = 61  # termes en q

def mul(a, b, n):
    r = [0] * n
    for i, ai in enumerate(a[:n]):
        if ai:
            for j, bj in enumerate(b[: n - i]):
                r[i + j] += ai * bj
    return r

def inv(a, n):
    assert a[0] == 1
    r = [0] * n
    r[0] = 1
    for k in range(1, n):
        r[k] = -sum(a[i] * r[k - i] for i in range(1, min(k, len(a) - 1) + 1))
    return r

def poch(res, mod, n, base=1):
    """prod_{m>=1, m = res (mod)} (1 - q^(base*m)) tronqué."""
    r = [1] + [0] * (n - 1)
    for m in range(1, n):
        if m % mod in res and base * m < n:
            f = [0] * n
            f[0] = 1
            f[base * m] = -1
            r = mul(r, f, n)
    return r

def show(a, k):
    return [a[i] for i in range(k)]

# 1. u par la fraction continue 1/(1+q/(1+q^2/(1+...)))
def cf(n, depth=40):
    # valeur de 1 + q^k/(1 + q^(k+1)/...) en partant du bas
    v = [1] + [0] * (n - 1)
    for k in range(depth, 0, -1):
        qk = [0] * n
        if k < n:
            qk[k] = 1
        v = [a + b for a, b in zip([1] + [0] * (n - 1), mul(qk, inv(v, n), n))]
    return inv(v, n)

u_cf = cf(NQ)
N = poch({1, 4, 0}, 5, NQ)
T = poch({2, 3, 0}, 5, NQ)
u = mul(N, inv(T, NQ), NQ)
assert u == u_cf, "fraction continue != N/T"
print("u :", show(u, 13))
print("N :", show(N, 13))
print("T :", show(T, 13))
# N et T par Jacobi
def jac(e, n):
    r = [0] * n
    for k in range(-40, 41):
        ex = e(k)
        if 0 <= ex < n:
            r[ex] += (-1) ** (k % 2)
    return r
assert jac(lambda k: (5 * k * k - 3 * k) // 2, NQ) == N
assert jac(lambda k: (5 * k * k - k) // 2, NQ) == T
# u par division longue à la main : u*T = N
print("u*T == N :", mul(u, T, NQ) == N)

# 2. composantes
NX = NQ // 3
def comp(s, i):
    return [s[3 * k + i] for k in range(NX)]
A = [comp(u, i) for i in range(3)]
ui = inv(u, NQ)
B = [comp(ui, i) for i in range(3)]
print("1/u :", show(ui, 13))
for i in range(3):
    print(f"A{i} :", show(A[i], 6), f"  B{i} :", show(B[i], 6))

# j_r en x
def j(r, n=NX):
    return poch({r, 15 - r, 0}, 15, n)
J = {r: j(r) for r in range(1, 8)}
for r in range(1, 8):
    print(f"j{r} mod x^4 :", show(J[r], 4))

def prod(num, den, n=NX):
    """num, den : listes de séries ; renvoie prod(num)/prod(den)."""
    r = [1] + [0] * (n - 1)
    for s in num:
        r = mul(r, s, n)
    for s in den:
        r = mul(r, inv(s, n), n)
    return r

X = [0, 1] + [0] * (NX - 2)
def sub(a, b):
    return [p - q for p, q in zip(a, b)]
def add(a, b):
    return [p + q for p, q in zip(a, b)]
def neg(a):
    return [-p for p in a]

M = add(J[4], mul(X, J[1], NX))
K = sub(J[7], mul(X, J[2], NX))
Pp = prod([J[1], J[4], J[5], J[5], J[6]], [J[2], J[3], J[3], J[7]])
Rr = prod([J[2], J[3], J[5], J[5], J[7]], [J[1], J[4], J[6], J[6]])
E = poch({0}, 1, NX)  # (x;x)
# section 2 : E^2 = j6 K - x j3 M
W = sub(mul(J[6], K, NX), mul(X, mul(J[3], M, NX), NX))
assert mul(E, E, NX) == W
# section 1 : N = j6 - q M, T = K - q^2 j3
def spread(s, i):
    r = [0] * NQ
    for k, c in enumerate(s):
        if 3 * k + i < NQ:
            r[3 * k + i] = c
    return r
assert N[:3*NX] == sub(spread(J[6], 0), spread(M, 1))[:3*NX]
assert T[:3*NX] == sub(spread(K, 0), spread(J[3], 2))[:3*NX]
# section 3
EE = mul(E, E, NX)
x2j33 = mul([0, 0, 1] + [0] * (NX - 3), mul(J[3], mul(J[3], J[3], NX), NX), NX)
assert sub(mul(K, mul(K, K, NX), NX), x2j33) == mul(EE, Pp, NX)
assert sub(mul(J[6], mul(J[6], J[6], NX), NX), mul(X, mul(M, mul(M, M, NX), NX), NX)) == mul(EE, Rr, NX)
# section 4
assert A[0] == mul(K, inv(Pp, NX), NX)
assert A[2] == mul(J[3], inv(Pp, NX), NX)
assert B[0] == mul(J[6], inv(Rr, NX), NX)
assert B[1] == mul(M, inv(Rr, NX), NX)
# section 5 : formes produits
A1f = neg(prod([J[2], J[2], J[3], J[7], J[7]], [J[1], J[4], J[5], J[5], J[6]]))
B2f = mul(X, prod([J[1], J[1], J[4], J[4], J[6]], [J[2], J[3], J[5], J[5], J[7]]), NX)
B1f = add(mul(B[0], prod([J[2]], [J[3]]), NX), mul(X, prod([J[1], J[6]], [J[5], J[7]]), NX))
Df = neg(prod([J[3], J[6]], [J[5], J[5]]))
assert A[1] == A1f and B[2] == B2f and B[1] == B1f
D = sub(mul(A[1], B[0], NX), mul(X, mul(A[2], B[2], NX), NX))
assert D == Df
assert mul(A[2], B[0], NX) == mul(D, D, NX)
print("D :", show(D, 6))
print("A2*B0 == D^2 : True")
# relations R1..R6 en séries
R = {
    1: sub(sub(prod([J[3], J[4], J[7]], []), prod([J[2], J[6], J[7]], [])), mul([0, 0, 1] + [0] * (NX - 3), prod([J[1], J[2], J[3]], []), NX)),
    2: sub(sub(prod([J[3], J[3], J[6]], []), prod([J[1], J[7], J[7]], [])), mul(X, prod([J[2], J[2], J[4]], []), NX)),
    3: sub(sub(prod([J[4], J[4], J[7]], []), prod([J[3], J[6], J[6]], [])), mul([0, 0, 0, 1] + [0] * (NX - 4), prod([J[1], J[1], J[2]], []), NX)),
    4: sub(sub(prod([J[2], J[4], J[6]], []), prod([J[1], J[6], J[7]], [])), mul(X, prod([J[1], J[3], J[4]], []), NX)),
    5: sub(sub(prod([J[3], J[4], J[4], J[6]], []), prod([J[1], J[6], J[6], J[7]], [])), mul(X, prod([J[2], J[3], J[3], J[5]], []), NX)),
    6: sub(sub(prod([J[3], J[5], J[5], J[6]], []), prod([J[2], J[6], J[6], J[7]], [])), mul([0, 0, 1] + [0] * (NX - 3), prod([J[1], J[3], J[3], J[4]], []), NX)),
}
for k, v in R.items():
    assert not any(v), k
print("R1..R6 nulles a x^%d" % (NX - 1))

# exposants e(r) = (r^2 - 15 r)/30 et dérivation des Ri depuis (a,b,c,d)
e = lambda r: Fraction(r * r - 15 * r, 30)
def red(r):
    """s(r) = sign * x^e(r') j_{r'} avec r' in 0..7"""
    sign = 1
    if r < 0:
        r, sign = -r, -sign
    while r > 15:
        r, sign = r - 15, -sign
    if r > 7:
        r = 15 - r  # s(15-r) = s(r)
    return sign, r
print("e(r)*30 :", {r: int(e(r) * 30) for r in range(0, 8)})
quads = {1: (6, 4, 2, 1), 2: (6, 4, 3, 1), 3: (6, 4, 1, 0), 4: (6, 5, 4, 1), 5: (6, 4, 3, 0), 6: (6, 5, 3, 0)}
xs, js = sp.symbols("x"), sp.symbols("j0:8")
def s_sym(r):
    sign, rr = red(r)
    return sign * xs ** sp.Rational(int(e(rr) * 30), 30) * js[rr]
for k, (a, b, c, d) in quads.items():
    t1 = s_sym(a + b) * s_sym(a - b) * s_sym(c + d) * s_sym(c - d)
    t2 = s_sym(a + c) * s_sym(a - c) * s_sym(b + d) * s_sym(b - d)
    t3 = s_sym(a + d) * s_sym(a - d) * s_sym(b + c) * s_sym(b - c)
    rel = sp.expand(t1 - t2 + t3)
    terms = [sp.factor(t) for t in (t1, t2, t3)]
    print(f"R{k} {a,b,c,d}: ", [str(t) for t in terms])

# identités (C1)-(C3) et section 4 en sympy
x, q = sp.symbols("x q")
j1, j2, j3, j4, j5, j6, j7 = sp.symbols("j1:8")
Ms, Ks = j4 + x * j1, j7 - x * j2
Ws = j6 * Ks - x * j3 * Ms
R1s = j3*j4*j7 - j2*j6*j7 - x**2*j1*j2*j3
R2s = j3**2*j6 - j1*j7**2 - x*j2**2*j4
R3s = j4**2*j7 - j3*j6**2 - x**3*j1**2*j2
R4s = j2*j4*j6 - j1*j6*j7 - x*j1*j3*j4
R5s = j3*j4**2*j6 - j1*j6**2*j7 - x*j2*j3**2*j5
assert sp.expand(j3*(Ms*Ks**2 - x*j6*j3**2) - j2*j7*Ws - (Ks*R1s - x*j3*R2s)) == 0
assert sp.expand(j6*(Ks*Ms**2 - j3*j6**2) - x*j1*j4*Ws - (j6*R3s - x*Ms*R4s)) == 0
assert sp.expand(Ms*j3*j4*j6 - j2*j4*j6**2 - x*j2*j3**2*j5 - (R5s - j6*R4s)) == 0
print("C1, C2, C3 : ok")

# troncatures à la main modulo x^4
NT = 4
def tr(a):
    return a[:NT]
print("A1 mod x^4 main:", tr(A[1]), " A0:", tr(A[0]), " A2:", tr(A[2]))
print("B0 mod x^4:", tr(B[0]), " B1:", tr(B[1]), " B2:", tr(B[2]), " D:", tr(D))
print("P mod x^4:", tr(Pp), " R mod x^4:", tr(Rr), " K:", tr(K), " M:", tr(M), " E2:", tr(EE))
print("ALL OK")
