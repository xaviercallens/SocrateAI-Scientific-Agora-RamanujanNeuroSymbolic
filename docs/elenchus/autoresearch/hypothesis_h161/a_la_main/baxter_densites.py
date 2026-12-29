# Hard hexagons (Baxter 1980), ordered regime z > z_c, formulas as quoted by Campbell (arXiv 2405.08425, sec. 5.1):
#   1/z = x H(x)^5/G(x)^5,
#   rho1 = H(x)Q(x) (G(x)Q(x) + x^2 H(x^9)Q(x^9)) / Q(x^3)^2,
#   rho2 = rho3 = x^2 H(x)Q(x) H(x^9)Q(x^9) / Q(x^3)^2,
#   R = rho1 - rho2 = Q(x)Q(x^5)/Q(x^3)^2.
# (1) check the transcription against the low-density-of-holes expansions (Campbell eq. 1.5):
#   rho1 = 1 - w - 5w^2 - 34w^3 - 267w^4 - 2037w^5 ..., rho2 = w^2 + 9w^3 + 80w^4 + 965w^5 ...,  w = 1/z.
# (2) test against H161: u = H/G = A0(x^3) + x A1(x^3) + x^2 A2(x^3).
from fractions import Fraction
N = 90

def mul(a, b, n=N):
    c = [0]*n
    for i, ai in enumerate(a[:n]):
        if ai:
            for k in range(n - i):
                c[i+k] += ai*b[k]
    return c

def inv(a, n=N):
    b = [Fraction(0)]*n; b[0] = Fraction(1, 1)/a[0]
    for m in range(1, n):
        b[m] = -sum(a[k]*b[m-k] for k in range(1, m+1))/a[0]
    return b

def prod_exps(exps, n=N):
    r = [0]*n; r[0] = 1
    for e in exps:
        if e < n:
            r = [r[i] - (r[i-e] if i >= e else 0) for i in range(n)]
    return r

def sub(a, k, n=N):  # a(x^k)
    r = [0]*n
    for i, c in enumerate(a):
        if i*k < n: r[i*k] += c
    return r

def shift(a, s, n=N): return ([0]*s + list(a))[:n]

Q = prod_exps(range(1, N))
Ginv = prod_exps([e for e in range(1, N) if e % 5 in (1, 4)])   # 1/G = (x,x^4;x^5)
Hinv = prod_exps([e for e in range(1, N) if e % 5 in (2, 3)])   # 1/H
G, H = inv(Ginv), inv(Hinv)
HQ, GQ = mul(H, Q), mul(G, Q)
Q3sq_inv = inv(mul(sub(Q, 3), sub(Q, 3)))
HQ9 = sub(HQ, 9)
rho1 = mul(mul(HQ, [a + b for a, b in zip(GQ, shift(HQ9, 2))]), Q3sq_inv)
rho2 = mul(mul(HQ, shift(HQ9, 2)), Q3sq_inv)
Rb = mul(mul(Q, sub(Q, 5)), Q3sq_inv)
assert all(r1 - r2 == rb for r1, r2, rb in zip(rho1, rho2, Rb)), "R = rho1 - rho2 fails"
print("check R = rho1 - rho2 = Q(x)Q(x^5)/Q(x^3)^2 : OK")

# (1) w = x u^5, invert to x(w), compose.
M = 8
u = mul(H, Ginv)
u5 = [1] + [0]*(N-1)
for _ in range(5): u5 = mul(u5, u)
w = shift(u5, 1)[:M]
# reversion: find x(w) = sum c_k w^k with w(x(w)) = w
def compose(f, g, m=M):  # f(g(w)), g[0] = 0
    res = [Fraction(0)]*m; p = [Fraction(1)] + [Fraction(0)]*(m-1)
    for k in range(m):
        if k: p = mul(p, g, m)
        res = [r + f[k]*pk for r, pk in zip(res, p)]
    return res
xw = [Fraction(0), Fraction(1)] + [Fraction(0)]*(M-2)
for _ in range(M):
    e = compose(w, xw)
    xw = [xi - (ei - (1 if i == 1 else 0)) for i, (xi, ei) in enumerate(zip(xw, e))]
print("rho1(w):", [int(c) for c in compose(rho1[:M], xw)])
print("rho2(w):", [int(c) for c in compose(rho2[:M], xw)])

# (2) components of u in x^3
A = [[u[3*n + r] for n in range(N//3)] for r in range(3)]
A0, A1, A2 = (sub(a, 3) for a in A)
lhs = mul(rho1, shift(A2, 2)); rhs = mul(rho2, A0)
L = N - 3
print("rho1 * x^2 A2(x^3) == rho2 * A0(x^3) :", lhs[:L] == rhs[:L])
# common factor C = rho2 / (x^2 A2(x^3)) ; then rho1 = C A0, rho2 = C x^2 A2
C = mul(rho2[2:] + [0, 0], inv(A2))
print("C = rho2/(x^2 A2):", [str(c) for c in C[:12]])
# compare C with f(-x,-x^4) P(x^3)/Q(x^3)^2 where P = j1 j4 j5^2 j6/(j2 j3^2 j7) in y = x^3
def j(r, n=N//3):
    return prod_exps([e for e in range(1, n) if e % 15 in (r % 15, (15 - r) % 15, 0)], n)
Ny = N//3
j1, j2, j3, j4, j5, j6, j7 = (j(r) for r in range(1, 8))
P = mul(mul(mul(mul(j1, j4, Ny), mul(j5, j5, Ny), Ny), j6, Ny), inv(mul(mul(mul(j2, j3, Ny), j3, Ny), j7, Ny), Ny), Ny)
Cth = mul(mul(HQ, sub(P, 3)), Q3sq_inv)
print("C == f(-x,-x^4) P(x^3)/Q(x^3)^2 :", [Fraction(a) for a in C[:L-3]] == [Fraction(b) for b in Cth[:L-3]])
# A1 : is x A1(x^3) times C a Baxter quantity?  print C*x*A1 for inspection
CA1 = shift(mul(C, A1), 1)
print("C x A1(x^3):", [str(c) for c in CA1[:16]])
