# Deux expériences sur le miroir modulaire (q = e^{-2πs}, s ↦ 1/s)

Écrit le 2026-12-31 par un agent IA (Claude), à la demande de Xav (« fait des expériences de pensée et des
expérimentations »), après lecture du livre « À la recherche du théorème oublié ? » (chap. 12) et de H167, H168
du registre. Texte figé AVANT tout calcul (empreinte sha256 ci-dessous). Rien ici n'est une découverte. Palier X.

Recherche de l'existant : H168 (registre) donne déjà les vitesses 2π/45 (dur) et 2π/9 (mou), rapport 5, statut
`known`. Le comportement des quotients de produits de Jacobi à la pointe 0 relève de la formule de Poisson
(classique). Les valeurs aux points CM des fonctions modulaires à coefficients rationnels sont algébriques
(Shimura, classique). Ce qui suit n'est donc pas présumé nouveau.

## Expérience A : le point fixe du miroir (s = 1, τ = i)

Expérience de pensée. Le miroir s ↦ 1/s a un point fixe, s = 1. Chez Ising (Kramers–Wannier) le point critique
est au point fixe de la dualité ; chez les hexagones durs, le point critique est à la pointe s → 0. Que vaut le
gaz de Baxter au point fixe ? La valeur que Ramanujan envoya à Hardy, R(e^{-2π}), est prise exactement là.

Définitions : x = e^{-2πs} ; R(q) = q^{1/5} (q, q⁴; q⁵)∞ / (q², q³; q⁵)∞ ; activité z = R(x)^{-5} ;
paramètre d'ordre P(s) = ∏ (1 - xⁿ)(1 - x^{5n}) / (1 - x^{3n})² (Baxter, = η(τ)η(5τ)/η(3τ)²).

Prédictions :
- A0 (témoin positif) : R(e^{-2π}) = √((5+√5)/2) - (1+√5)/2 à 10^{-390} près (calcul à 400 chiffres).
- A1 : z* = R(e^{-2π})^{-5} est algébrique de degré ≤ 4 ; `mpmath.findpoly` (degré ≤ 4, coefficients ≤ 10^12)
  le trouve à 400 chiffres, et le polynôme s'annule à < 10^{-380} près.
- A2 (la question) : P(1) est algébrique de degré ≤ 16 ; `findpoly` (degré ≤ 16, coefficients ≤ 10^15) le trouve
  à 600 chiffres, et le polynôme trouvé s'annule à < 10^{-550} près quand on le réévalue à 1000 chiffres.
- A3 : z* > 100 · z_c, avec z_c = φ⁵ : le point fixe du miroir est loin du point critique, dans la phase ordonnée.
- Mutant A-N1 (doit échouer) : `findpoly` sur P(1) + 10^{-60} ne trouve aucun polynôme dans les mêmes bornes.
- Mutant A-N2 (doit échouer) : idem sur z* + 10^{-60}.

## Expérience B : la vitesse 2π/ℓ comme signature du niveau

Expérience de pensée. Le livre lit le « 5 » de H168 dans le niveau des fonctions de Rogers–Ramanujan. Par la
formule de Poisson, un quotient normalisé F = q^κ θ_a/θ_b de produits de Jacobi de niveau ℓ,
θ_a = (q^a, q^{ℓ-a}, q^ℓ; q^ℓ)∞, devrait tendre vers sa valeur à la pointe avec un écart en exp(-2π/(ℓ s)),
sans puissance de s, si κ = ((a - ℓ/2)² - (b - ℓ/2)²)/(2ℓ). Prédiction de l'agent, à tester sur trois niveaux :

| cas | ℓ | (a, b) | κ | limite prédite | vitesse prédite |
|---|---|---|---|---|---|
| Rogers–Ramanujan R(q) | 5 | (1, 2) | 1/5 | 1/φ = sin(π/5)/sin(2π/5) | 2π/5 |
| Mc Laughlin R(7,1) normalisée | 7 | (2, 1) | -2/7 | 2cos(π/7) | 2π/7 |
| Göllnitz–Gordon normalisée | 8 | (1, 3) | 1/2 | tan(π/8) = √2 - 1 | 2π/8 |

Méthode : comme H168. g(s) = -log|F(s) - L| ; vitesse locale c(s1, s2) = (g(s2) - g(s1))/(1/s2 - 1/s1) ;
points 1/s = 80, 100, 120, 140, 160 ; mpmath à 120 chiffres, contrôle à 90 chiffres (accord à 10^{-40} relatif).

Prédictions :
- B0 : pour les trois cas, |F - L| > 0 aux cinq points ; contrôle de précision tenu ; les quatre vitesses locales
  constantes à 10^{-6} près (pas de puissance de s devant l'exponentielle).
- B1 : |c - 2π/ℓ| < 10^{-6} sur la dernière paire, pour ℓ = 5, 7, 8.
- B2 : la limite L du tableau est atteinte : |F(1/160) - L| < 10^{-5}.
- Témoin positif B-P : la fraction molle de H168 (A2, trois classes) redonne 2π/9 (reproduction de H168).
- Mutants (doivent échouer) : vitesse 2π/(ℓ+1) ; vitesse 2π/(ℓ-1) ; pour ℓ = 7, limite 2cos(2π/7).

## Limites

Des nombres, pas des preuves. Une identification par `findpoly` est une identification numérique (palier X), à
démontrer ensuite (théorie de la multiplication complexe). Budget : 120 s par expérience.

## Résultat

(à remplir après le calcul, sous cette ligne, sans toucher au texte ci-dessus)
