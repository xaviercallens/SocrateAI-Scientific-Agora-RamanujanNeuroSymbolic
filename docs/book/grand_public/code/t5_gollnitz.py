"""T5 (H162) : une pile de la fraction de Göllnitz-Gordon est un produit ; vérification."""
from series import mul, inv, prod, classes, dissection

M = 200
N = 3 * M
GG = mul(prod(classes(8, (1, 7), N), N), prod(classes(8, (3, 5), N), N, -1), N)
s0, s1, s2 = dissection(GG)

E = lambda k: prod([k * n for n in range(1, M)], M)              # (x^k ; x^k)_inf
GGx = mul(prod(classes(8, (1, 7), M), M), prod(classes(8, (3, 5), M), M, -1), M)
GGx3 = mul(prod([n for n in classes(24, (3, 21), M)], M),
           prod([n for n in classes(24, (9, 15), M)], M, -1), M)   # GG(x^3)
num = mul(mul(mul(E(2), E(2), M), mul(E(3), E(4), M), M), mul(E(24), E(24), M), M)
den = mul(mul(E(1), E(6), M), mul(mul(E(8), E(8), M), mul(E(8), E(8), M), M), M)
Phi = mul(num, inv(den, M), M)

# s_2 = x * Phi * GG(x^3) / GG(x)
droite = [0] + mul(mul(Phi, GGx3, M), inv(GGx, M), M)[:M - 1]
assert s2[:M] == droite
print("s2 = x Phi GG(x^3)/GG(x) : vrai sur", M, "coefficients")
