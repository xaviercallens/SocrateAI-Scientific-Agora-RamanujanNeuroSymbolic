"""T1 (H161) : la 3-dissection de u = H/G, vérifiée sur 300 coefficients en x = q^3."""
from series import mul, inv, prod, classes, dissection

M = 300                       # coefficients voulus en x
N = 3 * M                     # donc 3M coefficients en q

# u = H/G = prod (1-q^n), n = 1,4 mod 5  /  prod (1-q^n), n = 2,3 mod 5
u = mul(prod(classes(5, (1, 4), N), N), prod(classes(5, (2, 3), N), N, -1), N)
print("u =", u[:12])          # 1, -1, 1, 0, -1, 1, -1, 1, 0, -1, 2, -3
A0, A1, A2 = dissection(u)    # les trois piles, séries en x

def j(r):                     # j_r = (x^r, x^(15-r), x^15 ; x^15)_inf
    return prod(classes(15, (r % 15, (15 - r) % 15, 0), M), M)

j1, j2, j3, j4, j5, j6, j7 = (j(r) for r in range(1, 8))
P = mul(mul(mul(j1, j4, M), mul(j5, j5, M), M), j6, M)
P = mul(P, inv(mul(mul(j2, mul(j3, j3, M), M), j7, M), M), M)
K = [a - b for a, b in zip(j7, [0] + j2[:-1])]        # K = j7 - x j2

assert mul(A2[:M], P, M) == j3, "A2 = j3 / P"
assert mul(A0[:M], P, M) == K, "A0 = K / P"
print("A0 = K/P et A2 = j3/P : vrais sur", M, "coefficients")
