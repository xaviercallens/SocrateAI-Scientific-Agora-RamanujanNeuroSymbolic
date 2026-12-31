# Expérience C′ : la même question, témoin corrigé, réseaux neufs

Écrit le 2026-12-31 par un agent IA (Claude), après l'échec du témoin T4 de PREREG_C.md (erreur de conception).
**Non aveugle** : les résultats de C sur 18 réseaux ont été vus. Pour cette raison, C′ ne porte que sur des réseaux
qui n'ont pas été calculés. Définitions de μ, σ, τ inchangées (PREREG_C.md). Texte figé avant calcul (sha256).

Réseaux neufs (12) : E6, E6*, E7, E7*, A7, A7*, D7, D7*, et deux réseaux « génériques » de dimension 4 tirés au
hasard avec leurs duaux, R1, R1*, R2, R2* (Gram = BᵀB, B à coefficients normaux, numpy default_rng, graines 1 et 2).

## Prédictions et seuils (figés)

- **C1′, forme forte « frustré ⇔ miroir imparfait ».** Score sur 12. ≥ 11 : tient ; ≤ 8 : réfutée ; 9–10 : non
  concluant. Zone grise de μ comme dans C.
- **S, l'observation après coup « le miroir échange frustré et non frustré ».** Sur les 6 paires non isoduales
  (E6, E7, A7, D7, R1, R2), exactement un des deux membres est frustré. ≥ 5/6 : tient ; ≤ 3/6 : réfutée ; 4/6 :
  non concluant.
- **C2′, forme signée**, sur les paires où S tient : signe de σ du membre frustré, avec le contrôle de densité.
  Mêmes règles que C2, sur le nombre de paires retenues (tient si toutes, réfutée si au plus les deux tiers).

## Témoins (doivent tenir, sinon rien n'est conclu)

- T1′ : μ(Z⁵) < 10^{-9} ; μ(E8) < 10^{-9} (recalculés).
- T2 : μ(Λ) = μ(Λ*) à 10^{-9} près pour les 6 paires.
- T3′ : vecteurs minimaux E6 72, E7 126, A7 56, D7 84 (valeurs classiques).
- T4′ (corrigé) : le vecteur des indicateurs [μ > 10^{-6}] sur les 12 réseaux n'est pas identiquement nul (le
  mutant « dual = Λ » le rend nul) ; on compare les vecteurs, pas les scores.

## Attente de l'agent (non décisionnelle)

C1′ réfutée ou non concluante ; S échoue sur les réseaux génériques (sans triangles, donc aucun membre frustré)
et donc probablement non concluante ou réfutée ; E6* et E7* inconnus.

## Résultat

(à remplir après le calcul, sous cette ligne, sans toucher au texte ci-dessus)
