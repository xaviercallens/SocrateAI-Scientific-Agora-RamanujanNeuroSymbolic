# Expérience K : qu'est-ce qui distingue les réseaux à second équilibre ?

Écrit le 2026-12-31 par un agent IA (Claude), à la demande de Xav (« Oui, vas-y »). Texte figé AVANT tout calcul
(sha256). Palier X. Non aveugle : H179 a été vu (24 réseaux aléatoires sur 600 ont un second équilibre : 4, 4, 16
en dimensions 3, 4, 5). Tous les réseaux ci-dessous sont neufs (nouvelles graines, nouvelle famille).

## Expérience de pensée

Pour D̃(s) = θ_Λ(s) - θ_{Λ*}(s) (covolume 1), deux signes se calculent sans balayer s.
- **Côté dur (s → ∞).** Le signe est celui de m(Λ*) - m(Λ), où m est la norme minimale : le réseau au plus court
  vecteur perd. En cas d'égalité, celui qui a le plus de vecteurs minimaux perd.
- **Côté mou (s → 1⁺).** Le miroir θ_{Λ*}(s) = s^{-n/2} θ_Λ(1/s) donne D̃'(1) = J(Λ), avec
  J(Λ) = Σ_{v∈Λ} (n/2 - 2π|v|²) e^{-π|v|²}. Calcul de l'agent, à vérifier par le témoin T-J.
Si les deux signes diffèrent, D̃ s'annule un nombre impair de fois sur s > 1 : il y a un second équilibre. S'ils
sont égaux, le nombre est pair, donc 0 sauf double croisement. **Règle proposée : second équilibre ⇔ le verdict du
dur (plus proche voisin) contredit le verdict du mou au miroir (signe de J).**

## Prédictions et seuils (figés)

Grille et critères de H179 (300 valeurs de s sur [1,02 ; 40], confirmation à 50 chiffres).
- **K1 (la règle).** Sur 800 réseaux aléatoires neufs (200 en dimension 3, 4, 5, 6 ; graines 203, 204, 205, 206), la
  règle prédit correctement la présence ou l'absence d'un second équilibre dans au moins 95 % des cas. Tient si
  ≥ 760/800 ; réfutée si < 680/800 ; non concluant entre les deux. Les cas où m(Λ) = m(Λ*) à 10^{-9} près sont
  tranchés par le nombre de vecteurs minimaux ; s'il est égal aussi, le cas compte comme une erreur.
- **K2 (la dimension).** La fréquence du second équilibre est plus grande en dimension 5 et en dimension 6 qu'en
  dimension 3. Tient si les deux inégalités sont strictes ; réfutée sinon.
- **K3 (un exemple explicite).** Dans la famille orthogonale Λ_t = tℤ × tℤ × t^{-2}ℤ (θ = ϑ₃(t²s)² ϑ₃(t^{-4}s),
  dual Λ_{1/t}), il existe un t sur la grille t = 1,05 ; 1,10 ; … ; 3,00 avec un second équilibre. Tient si ≥ 1 ;
  réfutée si 0. Attente de l'agent : oui, sans conviction.
- **K4 (doubles croisements).** Parmi les 800, moins de 1 % ont deux équilibres supplémentaires ou plus sur la
  grille. Tient si < 8 ; réfutée sinon.

## Témoins (sinon rien n'est conclu)

- T-J : pour 5 réseaux aléatoires de dimension 3 (graine 300), J(Λ) égale la dérivée numérique
  (D̃(1 + h) - D̃(1 - h))/(2h), h = 10^{-4}, à 10^{-6} près en valeur relative ; et J(Λ*) = -J(Λ) à 10^{-9} près.
- T-A3 : pour (A3, A3*), la règle prédit « pas de second équilibre » (les deux verdicts désignent A3).
- Mutant (doit échouer) : la règle avec le signe de J inversé a une exactitude < 50 %.

Limites : la grille s'arrête à s = 40 et commence à 1,02 ; un croisement en dehors compte comme une erreur de la
règle. Sommes flottantes. Budget : 300 s.

## Résultat

(à remplir après le calcul, sous cette ligne, sans toucher au texte ci-dessus)

Calcul fait le 2026-12-31 (26 s), `xp_k.py`, sortie `results_k.json`. Les témoins tiennent ; le mutant échoue (0,4 %).

- **K1 tient** : la règle est juste dans 797 cas sur 800. Les trois erreurs : deux doubles croisements (dimensions 5
  et 6) et un croisement hors de la grille (dimension 3).
- **K2 tient** : 4, 12, 18, 10 réseaux à second équilibre sur 200 en dimensions 3, 4, 5, 6. La fréquence ne croît
  pas de façon monotone (10 en dimension 6 contre 18 en dimension 5) : seule l'inégalité figée tient.
- **K3 réfutée** : aucun second équilibre dans la famille tℤ × tℤ × t^{-2}ℤ pour t de 1,05 à 3. Pas d'exemple
  explicite simple trouvé.
- **K4 tient** : 2 doubles croisements sur 800.
- Portée : la règle est, pour l'essentiel, le théorème des valeurs intermédiaires appliqué à deux signes calculables.
  Son contenu empirique est que les doubles croisements sont rares (K4). Statut proposé : « retenu », sans
  recherche de littérature.
