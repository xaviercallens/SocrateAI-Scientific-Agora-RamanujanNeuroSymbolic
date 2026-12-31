# Expériences F, G, H : étendre « le dur et le mou s'équilibrent »

Écrit le 2026-12-31 par un agent IA (Claude), à la demande de Xav (« va plus loin sur cette intuition du dur et du
mou […] essaye d'étendre l'intuition »). Texte figé AVANT tout calcul (sha256). Palier X. Non aveugle sur un point :
E2 (H176) a montré θ_CFC < θ_CC en quatre valeurs de s > 1.

## L'intuition étendue (expérience de pensée)

Un potentiel répulsif « dur » (courte portée, cœur raide) ne voit que les plus proches voisins : il préfère le réseau
le plus dense. Un potentiel « mou » (longue portée) voit le réseau dual. Le miroir θ_Λ(1/s) = s^{n/2} θ_{Λ*}(s)
(covolume 1) dit que le dur et le mou s'échangent. Posons Δ(s) = θ_Λ(s) - θ_{Λ*}(s) ; alors Δ(1/s) = -s^{n/2} Δ(s).
Tout potentiel qui est un mélange positif de gaussiennes (lois de puissance r^{-p}, Yukawa e^{-κr}/r) hérite de ce
miroir. Trois extensions testables :

- **F (lois de puissance).** La différence d'énergie de Riesz entre Λ et Λ* est proportionnelle à la transformée de
  Mellin M(z) = ∫₀^∞ Δ(s) s^{z-1} ds, avec z = p/2. Le miroir donne M(z) = -M(n/2 - z) : l'équilibre du dur et du
  mou est **exactement à p = n/2** (p = 3/2 en dimension 3). Coulomb (p = 1) est du côté mou : le cubique centré
  gagne (cristal de Wigner). Les cœurs raides (p grand) sont du côté dur : le cubique à faces centrées gagne.
- **G (Yukawa).** Pour e^{-κr}/r, l'écrantage κ règle la dureté. Il doit exister un seul κ* où cubique centré et
  cubique à faces centrées s'équilibrent ; c'est la transition observée dans les plasmas poussiéreux et les
  colloïdes chargés.
- **H (unicité de l'équilibre).** Pour une paire (Λ, Λ*), s = 1 est toujours un point d'équilibre. Est-ce le seul ?
  Un second équilibre s* ≠ 1 (et son image 1/s*) serait un équilibre « réentrant » du dur et du mou.

Recherche de l'existant (de mémoire, sources non ouvertes) : équation fonctionnelle des fonctions zêta d'Epstein
(classique) ; constantes de Madelung du plasma à une composante, cubique centré -0,895929 et faces centrées
-0,895874 en unités e²/a ; transition cubique centré / faces centrées des cristaux de Yukawa à température nulle vers
κa ≈ 1,066 (Hamaguchi, Farouki et Dubin, 1997), a = rayon de Wigner–Seitz. F et G sont donc présumées connues :
ce sont des contre-vérifications par une méthode différente (le miroir). Pour H, aucune source n'est connue de
l'agent.

## Méthode

Réseaux de covolume 1, θ par énumération (Fincke–Pohst), troncature ≤ 10^{-15} ; pour s < 1, Δ(s) = -s^{-n/2} Δ(1/s).
Intégrales par quadrature adaptative en log s (scipy `quad`, tolérance relative 10^{-11}).
- Riesz : E_p(Λ) - E_p(Λ*) = (1/2) π^{p/2}/Γ(p/2) · M(p/2) (les termes de fond s'annulent à densité égale).
- Yukawa : ΔE(κ) = (1/√π) ∫₀^∞ Δ(u²/π) exp(-κ²/(4u²)) du ; a = (3/(4π))^{1/3}.

## Prédictions et seuils (figés)

**F.** Paire (CFC, CC) = (A3, A3*), n = 3.
- F1 : |M(3/4)| < 10^{-9} · ∫|Δ(s)| s^{-1/4} ds.
- F2 : M(z) < 0 (faces centrées plus bas) pour z ∈ {1 ; 1,5 ; 2 ; 3 ; 6} ; M(z) > 0 (centré plus bas) pour
  z ∈ {0,5 ; 0,25 ; 0,1}.
- F3 (témoin positif, Coulomb) : a · (1/2) M(1/2) = 5,56·10^{-5} à ± 0,05·10^{-5} près.
- F4 (autres dimensions) : pour (A5, A5*) le zéro est en z = 5/4, pour (E7, E7*) en z = 7/4, au même seuil que F1.
- Mutants (doivent échouer) : « M(1/2) = 0 » et « M(1) = 0 » au seuil de F1 ; pour (A5, A5*), « zéro en z = 3/4 ».

**G.** Grille κa = 0,05 à 8 (200 points en progression géométrique).
- G1 : ΔE > 0 pour κa ∈ {0,2 ; 0,5 ; 0,9} ; ΔE < 0 pour κa ∈ {1,3 ; 2 ; 4}.
- G2 : un seul changement de signe sur la grille.
- G3 : la racine κ*a ∈ [1,00 ; 1,15].
- Mutant : « κ*a < 0,5 » doit être faux. Témoin : la relation Δ(s) = -s^{-3/2} Δ(1/s) est vérifiée par énumération
  directe en s = 0,5 et 0,7, à 10^{-10} près.

**H.** D̃(s) = θ_Λ(s) - θ_{Λ*}(s). Grille de 300 valeurs de s en progression géométrique sur [1,02 ; 40]. Un signe est
« déterminé » si |D̃| > 10^{-9} · (θ_Λ + θ_{Λ*} - 2). Un équilibre supplémentaire = deux signes déterminés opposés
sur la grille, confirmés par un recalcul à 50 chiffres (mpmath) aux deux points.
- H1 : pour les 22 paires nommées non isoduales (A3 à A10, D5 à D10, E6, E7 et leurs duaux), aucun équilibre
  supplémentaire. Tient si 0 ; réfuté si ≥ 1.
- H2 : parmi 600 réseaux aléatoires (200 en dimension 3, 4 et 5 ; Gram = BᵀB, B normale, graines 103, 104, 105), au
  moins un a un équilibre supplémentaire. Tient si ≥ 1 confirmé ; réfuté si 0 (alors l'unicité tient sur 600 cas).
- Attente de l'agent (non décisionnelle) : entre 2 % et 40 % des réseaux aléatoires.
- Témoins : pour Z³, Z⁴ et D4 (isoduaux), aucun signe déterminé ; en dimension 3, la paire (A3, A3*) donne D̃ < 0
  sur toute la grille.

Limites : quadratures et sommes flottantes ; rien n'est une preuve. Les faits physiques cités le sont de mémoire.
Budget : 300 s.

## Résultat

(à remplir après le calcul, sous cette ligne, sans toucher au texte ci-dessus)

Calcul fait le 2026-12-31 (22 s), `xp_fgh.py`, sortie `results_fgh.json`. Tous les témoins tiennent.
Erreur du texte figé : H1 annonce « 22 paires » ; la liste écrite en contient 16, et 16 ont été calculées.

**F tient.** M(3/4) = -2·10^{-19} (échelle 1,6·10^{-3}) : l'équilibre des lois de puissance est en p = 3/2. Faces
centrées plus bas pour p > 3/2, cubique centré plus bas pour p < 3/2. Coulomb : écart 5,5640·10^{-5} e²/a, la valeur
citée de mémoire (5,56·10^{-5}). En dimension 5 et 7, le zéro est en n/4. Les trois mutants échouent.
**G tient.** Un seul changement de signe, en κ*a = 1,06571 (valeur citée de mémoire : 1,066). Cubique centré plus
bas en dessous (mou), faces centrées au-dessus (dur).
**H1 tient** : aucun équilibre supplémentaire pour les 16 paires nommées.
**H2 tient** : 24 réseaux aléatoires sur 600 (4 %) ont un second équilibre s* > 1, confirmé à 50 chiffres :
4 sur 200 en dimension 3, 4 en dimension 4, 16 en dimension 5. L'unicité de l'équilibre n'est donc pas générale.
Statuts proposés : F et G « vrai et connu » ; H1 et H2 « retenu » (aucune source connue de l'agent, littérature
non cherchée).
