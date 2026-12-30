#!/usr/bin/env python3
"""PHYSICS.md test for T4: does C(x) [A0(y) +- A0(-y)]/2 equal [rho1(x) +- rho1(-x)]/2 times a single product?
Hard hexagons, ordered regime, Baxter's variable x (formulas as in hypothesis_h161/a_la_main/baxter_densites.py):
   rho1 = H(x)Q(x) (G(x)Q(x) + x^2 H(x^9)Q(x^9)) / Q(x^3)^2,  rho2 = x^2 H(x)Q(x) H(x^9)Q(x^9) / Q(x^3)^2,
   C = f(-x,-x^4) P(x^3) / Q(x^3)^2,  y = x^3,  rho1 = C A0(y),  rho2 = C x^2 A2(y)   (H161, checked again here).
For each sign, the ratio  Rt = [rho(x) +- rho(-x)]/2 / (C(x) [A(y) +- A(-y)]/2)  is computed exactly to x^(L-1),
normalized to 1 + O(x), and written as prod (1 - x^n)^(a_n) (a_n determined uniquely by the log-derivative).
"Single product" (eta-type, as in the project) means: a_n integers and periodic in n.  Also the same test for rho2 / A2.
Run:  python -I t4_test_physique.py"""
from fractions import Fraction as F

L = 400


def mul(a, b, n=L):
    c = [0] * n
    for i, ai in enumerate(a[:n]):
        if ai:
            for k in range(n - i):
                c[i + k] += ai * b[k]
    return c


def inv(a, n=L):
    b = [F(0)] * n
    b[0] = F(1) / a[0]
    for m in range(1, n):
        b[m] = -sum(a[k] * b[m - k] for k in range(1, m + 1)) / a[0]
    return b


def prod_exps(exps, n=L):
    r = [0] * n
    r[0] = 1
    for e in exps:
        if e < n:
            r = [r[i] - (r[i - e] if i >= e else 0) for i in range(n)]
    return r


def sub(a, k, n=L):
    r = [0] * n
    for i, c in enumerate(a):
        if i * k < n:
            r[i * k] += c
    return r


def shift(a, s, n=L):
    return ([0] * s + list(a))[:n]


def flip(a):  # a(-x)
    return [c if i % 2 == 0 else -c for i, c in enumerate(a)]


Q = prod_exps(range(1, L))
Ginv = prod_exps([e for e in range(1, L) if e % 5 in (1, 4)])
Hinv = prod_exps([e for e in range(1, L) if e % 5 in (2, 3)])
G, H = inv(Ginv), inv(Hinv)
HQ, GQ = mul(H, Q), mul(G, Q)
Q3sq_inv = inv(mul(sub(Q, 3), sub(Q, 3)))
HQ9 = sub(HQ, 9)
rho1 = mul(mul(HQ, [a + b for a, b in zip(GQ, shift(HQ9, 2))]), Q3sq_inv)
rho2 = mul(mul(HQ, shift(HQ9, 2)), Q3sq_inv)

u = mul(H, Ginv)
Ly = L // 3 + 1
A = [[u[3 * n + r] if 3 * n + r < L else 0 for n in range(Ly)] for r in range(3)]
A0, A2 = A[0], A[2]

def j(r, n=Ly):
    return prod_exps([e for e in range(1, n) if e % 15 in (r % 15, (15 - r) % 15, 0)], n)

j1, j2, j3, j4, j5, j6, j7 = (j(r) for r in range(1, 8))
Pn = mul(mul(mul(mul(j1, j4, Ly), mul(j5, j5, Ly), Ly), j6, Ly), inv(mul(mul(mul(j2, j3, Ly), j3, Ly), j7, Ly), Ly), Ly)
f14 = prod_exps([e for e in range(1, L) if e % 5 in (1, 4, 0)])
C = mul(mul(f14, sub(Pn, 3)), Q3sq_inv)
A0x, A2x = sub(A0, 3), sub(A2, 3)
ok1 = mul(C, A0x)[:L - 3] == rho1[:L - 3]
ok2 = mul(C, shift(A2x, 2))[:L - 3] == rho2[:L - 3]
out = [f"check rho1 = C A0(x^3): {ok1};  rho2 = C x^2 A2(x^3): {ok2}  (to x^{L - 4})"]


def exps_of(f, n):
    """f = c x^k (1 + ...) -> (c, k, [a_1..a_{n-1}]) with f/(c x^k) = prod (1-x^m)^(a_m)."""
    k = next(i for i, v in enumerate(f) if v != 0)
    c = F(f[k])
    g = [F(v) / c for v in f[k:k + n]]
    # x g'/g = sum cm x^m
    gi = inv(g, n)
    dg = [m * g[m] for m in range(n)]
    cm = mul(dg, gi, n)
    a = [F(0)] * n
    for m in range(1, n):
        s = cm[m] + sum(d * a[d] for d in range(1, m) if m % d == 0)
        a[m] = -F(s) / m
    return c, k, a


def period(a):
    n = len(a) - 1
    for p in range(1, n // 3 + 1):
        if all(a[i] == a[i + p] for i in range(1, n - p + 1)):
            return p
    return None


for name, rho, Ax, pre in (("rho1 / A0", rho1, A0x, 0), ("rho2 / A2", rho2, A2x, 2)):
    for sgn, lab in ((1, "+"), (-1, "-")):
        D = [(a + sgn * b) * F(1, 2) for a, b in zip(rho, flip(rho))]
        Ay = shift(Ax, pre)
        E = mul(C, [(a + sgn * b) * F(1, 2) for a, b in zip(Ay, flip(Ay))])
        n = L - 10
        cD, kD, aD = exps_of(D, n - 20)
        cE, kE, aE = exps_of(E, n - 20)
        ratio = [x - y for x, y in zip(aD, aE)]
        integral = all(v.denominator == 1 for v in ratio[1:])
        p = period(ratio)
        out.append(f"{name}, sign {lab}: [rho(x){lab}rho(-x)]/2 = {cD} x^{kD} (...), C [A(y){lab}A(-y)]/2 = {cE} x^{kE} (...)")
        out.append(f"   exponents of the ratio, a_1..a_30: {[str(v) for v in ratio[1:31]]}")
        out.append(f"   all integers to n = {len(ratio) - 1}: {integral};  periodic: {p}")
        out.append(f"   max |a_n| for n <= {len(ratio) - 1}: {max(abs(v) for v in ratio[1:])}")
print("\n".join(out))


