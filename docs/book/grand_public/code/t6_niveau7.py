"""T6 (H163) : la pile 1 de R_(7,1) est un produit de période 21 ; vérification."""
from series import mul, inv, prod, classes, dissection

M = 200
N = 3 * M
R71 = mul(prod(classes(7, (2, 5), N), N), prod(classes(7, (1, 6), N), N, -1), N)
C0, C1, C2 = dissection(R71)

def J(r):                         # J_r = (x^r, x^(21-r), x^21 ; x^21)_inf
    return prod(classes(21, (r % 21, (21 - r) % 21, 0), M), M)

def monome(haut, bas):            # produit des J_r du haut divisé par ceux du bas
    h, b = [1] + [0] * (M - 1), [1] + [0] * (M - 1)
    for r in haut:
        h = mul(h, J(r), M)
    for r in bas:
        b = mul(b, J(r), M)
    return mul(h, inv(b, M), M)

forme = monome([3, 4, 6, 6, 10], [2, 5, 7, 7, 9])     # C1 = J3 J4 J6^2 J10 / (J2 J5 J7^2 J9)
assert C1[:M] == forme
print("C1 de R_(7,1) = J3 J4 J6^2 J10 / (J2 J5 J7^2 J9) : vrai sur", M, "coefficients")
