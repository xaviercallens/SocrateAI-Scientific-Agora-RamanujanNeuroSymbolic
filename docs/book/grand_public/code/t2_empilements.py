"""T2 : l'énergie d'un empilement ABC... est coincée entre le cubique et l'hexagonal."""
from fractions import Fraction

def rho(mot, k):
    """Fraction des couches i telles que s_i = s_{i+k} (mot périodique)."""
    L = len(mot)
    return Fraction(sum(mot[i] == mot[(i + k) % L] for i in range(L)), L)

def D(mot, x, kmax=60):
    """D_s(x) = sum_k (rho_k - [3 | k]) x^(k^2) : l'excès d'énergie sur le cubique."""
    return sum((rho(mot, k) - (k % 3 == 0)) * x ** (k * k) for k in range(1, kmax))

polytypes = {"3C (cubique)": "ABC", "6H": "ABCACB", "4H (dhcp)": "ABAC", "2H (hexagonal)": "AB"}
for x in (Fraction(1, 2), Fraction(9, 10)):
    print("x =", x)
    for nom, mot in polytypes.items():
        print("  %-15s D = %.6f" % (nom, float(D(mot, x))))
# Le théorème : 0 = D(ABC) <= D(s) <= D(AB) pour tout mot sans couches voisines égales.
x = Fraction(4, 5)
haut = D("AB", x)
for mot in ("ABCB", "ABCBCB", "ABABCACB", "ABCABACBCB"):
    assert 0 < D(mot, x) < haut, mot
print("encadrement vérifié à x = 4/5")
