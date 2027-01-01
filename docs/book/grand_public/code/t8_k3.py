"""T8 : les nombres c(D) du genre elliptique de K3, et leurs diviseurs 3 et 8."""
from series import mul, inv

L = 2002                                     # coefficients de X^(D+1), donc D <= 2000

def theta3(N):                               # sum_s X^(s^2)
    t = [0] * N
    s = 0
    while s * s < N:
        t[s * s] += 1 if s == 0 else 2
        s += 1
    return t

def theta4(N):                               # sum_s (-1)^s X^(s^2)
    return [c * (-1) ** int(round(n ** 0.5)) if c else 0 for n, c in enumerate(theta3(N))]

def psi(N):                                  # sum_k X^(k(k+1)/2)
    t = [0] * N
    k = 0
    while k * (k + 1) // 2 < N:
        t[k * (k + 1) // 2] += 1
        k += 1
    return t

def dilate(a, d, N):                         # a(X) -> a(X^d)
    b = [0] * N
    for i, x in enumerate(a):
        if i * d < N:
            b[i * d] = x
    return b

h = L // 2 + 2
p = psi(L // 4 + 2)
A1 = dilate(inv(mul(p, p, len(p)), len(p)), 4, L)
A1 = mul(theta3(L), A1, L)
A2 = mul(theta3(L), dilate(inv(mul(theta3(h), theta3(h), h), h), 2, L), L)
A3 = mul(theta4(L), dilate(inv(mul(theta4(h), theta4(h), h), h), 2, L), L)
F = [A1[i] + 4 * (A2[i - 1] + A3[i - 1] if i else 0) for i in range(L)]
c = lambda D: 2 * F[D + 1]                   # Z_K3 = 2 phi_{0,1}

print([c(D) for D in (-1, 0, 3, 4, 7, 8)])   # 2, 20, -128, 216, -1026, 1616
assert all(c(D) % 3 == 0 for D in range(1, 2000) if D % 3 == 1)
assert all(c(D) % 8 == 0 for D in range(1, 2000) if D % 8 in (0, 3, 4))
carres = {3 * m * m for m in range(1, 30)}
assert all((c(D) % 3 == 0) == (D not in carres) for D in range(3, 2000, 3))
print("3 | c(D) si D = 1 mod 3 ; 8 | c(D) si D = 0,3,4 mod 8 ; loi 3m^2 : vrais pour D < 2000")
