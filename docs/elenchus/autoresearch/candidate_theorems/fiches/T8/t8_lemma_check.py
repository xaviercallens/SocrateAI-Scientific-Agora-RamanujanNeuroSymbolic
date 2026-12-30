"""Fiche T8: two-variable checks of the inputs of the proofs (exact integers).

1. phi_{-2,1} = (y-2+1/y) prod (1-q^n y)^2 (1-q^n/y)^2/(1-q^n)^4 has coefficients
   depending only on D = 4n-r^2, equal to [X^D] theta4(X)/(X (X^4;X^4)^6).
2. phi_{-2,1}*(1+12P), P = y/(1-y)^2 + sum_{n>=1} sum_{d|n} d (y^d-2+y^-d) q^n,
   has coefficients c_{0,1}(D) (computed independently by t8_verify method A).
3. classical q-series identities used in the proofs, checked to x^N.
Run:  python -I t8_lemma_check.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t8_series import mul, inv, power, euler, dilate, theta3, theta4, psi, sparse_mul

M = 40                  # q-order for 2D checks
R = 2 * int(M ** 0.5) + 6
out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


# 2D series: dict (n, r) -> int, n <= M
def m2(a, b):
    c = {}
    for (n1, r1), v1 in a.items():
        for (n2, r2), v2 in b.items():
            n = n1 + n2
            if n <= M:
                c[(n, r1 + r2)] = c.get((n, r1 + r2), 0) + v1 * v2
    return {k: v for k, v in c.items() if v}


def one():
    return {(0, 0): 1}


prod = one()
for n in range(1, M + 1):
    f = {(0, 0): 1, (n, 1): -1}
    g = {(0, 0): 1, (n, -1): -1}
    for _ in range(2):
        prod = m2(prod, f)
        prod = m2(prod, g)
E = euler(M + 1)
Einv4 = power(E, -4, M + 1)
prod = m2(prod, {(k, 0): Einv4[k] for k in range(M + 1) if Einv4[k]})
phim2 = m2({(0, 1): 1, (0, 0): -2, (0, -1): 1}, prod)

L = 4 * M + 2
Gm2 = sparse_mul(theta4(L), dilate(power(euler(M + 2), -6, M + 2), 4, L), L)
ok1 = True
for (n, r), v in phim2.items():
    D = 4 * n - r * r
    if n <= M - 1 and abs(r) <= R and Gm2[D + 1] != v:
        ok1 = False
for n in range(M):
    for r in range(-R, R + 1):
        D = 4 * n - r * r
        if D >= -1 and phim2.get((n, r), 0) != Gm2[D + 1]:
            ok1 = False
say("1. product phi_{-2,1} == theta4(X)/(X(X^4;X^4)^6) on all (n,r), n<%d:" % M, ok1)

# 2. phi_{-2,1}(1+12P) ; phi_{-2,1} * y/(1-y)^2 = prod  (exactly)
S = {}
for n in range(1, M + 1):
    for d in range(1, n + 1):
        if n % d == 0:
            for (r, w) in ((d, 1), (0, -2), (-d, 1)):
                S[(n, r)] = S.get((n, r), 0) + d * w
phi0 = dict(phim2)
for k, v in prod.items():
    phi0[k] = phi0.get(k, 0) + 12 * v
for k, v in m2(phim2, S).items():
    phi0[k] = phi0.get(k, 0) + 12 * v
# method A for c_{0,1}
th3 = theta3(L); th4 = theta4(L)
Ly = L // 4 + 2; Lx2 = L // 2 + 2
ps = psi(Ly)
A1 = sparse_mul(th3, dilate(inv(mul(ps, ps, Ly), Ly), 4, L), L)
t3x = theta3(Lx2); t4x = theta4(Lx2)
A2 = sparse_mul(th3, dilate(inv(mul(t3x, t3x, Lx2), Lx2), 2, L), L)
A3 = sparse_mul(th4, dilate(inv(mul(t4x, t4x, Lx2), Lx2), 2, L), L)
G0 = [A1[i] + 4 * ((A2[i - 1] + A3[i - 1]) if i >= 1 else 0) for i in range(L)]
ok2 = True
for n in range(M):
    for r in range(-R, R + 1):
        D = 4 * n - r * r
        if D >= -1 and phi0.get((n, r), 0) != G0[D + 1]:
            ok2 = False
        if D < -1 and phi0.get((n, r), 0) != 0:
            ok2 = False
say("2. phi_{-2,1}(1+12P) == phi_{0,1} (theta quotients) on all (n,r), n<%d:" % M, ok2)

# 3. classical identities to x^N
N = 3000
e = lambda m: dilate(euler(N // m + 2), m, N)
t3 = theta3(N); t4 = theta4(N)
lhs = mul(t3, mul(power(e(1), 2, N), power(e(4), 2, N), N), N)
say("3a. theta3 (x;x)^2 (x^4;x^4)^2 == (x^2;x^2)^5 :", lhs == power(e(2), 5, N))
say("3b. theta3(x) theta4(x) == theta4(x^2)^2 :",
    mul(t3, t4, N) == power(dilate(theta4(N // 2 + 2), 2, N), 2, N))
s = [0] * N
n = -60
while n <= 60:
    ex = 3 * n * n + 2 * n
    if 0 <= ex < N:
        s[ex] += (-1) ** (n % 2)
    n += 1
rhs = mul(mul(e(1), power(e(6), 2, N), N), inv(mul(e(2), e(3), N), N), N)
say("3c. sum (-1)^n x^(3n^2+2n) == (x;x)(x^6;x^6)^2/((x^2;x^2)(x^3;x^3)) :", s == rhs)
say("3d. psi(x) (x;x) == (x^2;x^2)^2 :", mul(psi(N), e(1), N) == power(e(2), 2, N))
# 3e. theta4(x) = (x;x)^2/(x^2;x^2)
say("3e. theta4(x) (x^2;x^2) == (x;x)^2 :", mul(t4, e(2), N) == power(e(1), 2, N))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t8_lemma_check_out.txt"), "w",
          encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
