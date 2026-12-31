# Expériences D et E : plus de dimensions, et une autre lecture du miroir

Écrit le 2026-12-31 par un agent IA (Claude), à la demande de Xav (« fait d'autres tentatives avec, par exemple,
plus de dimensions ou d'autres idées dans la continuité »). **Non aveugle pour D** : les résultats de C et C′
(30 réseaux, dimensions 2 à 8) ont été vus. Texte figé AVANT tout calcul sur les réseaux ci-dessous (sha256).
Palier X. Seul essai préalable : la durée de l'énumération sur Z¹⁰, hors de l'ensemble testé.

## Expérience D : la même question en dimensions 6 à 10

Définitions de μ, σ, τ : PREREG_C.md, avec une troncature des séries thêta à 10^{-12} relatif (norme ≤ 7,04).
Réseaux neufs (16, soit 8 paires) : A8, A9, A10, D8, D9, D10 et leurs duaux ; R3 (dimension 6, graine 3) et
R4 (dimension 8, graine 4), tirés comme R1 et R2, et leurs duaux.

- **D1, forme forte « frustré ⇔ miroir imparfait »** : score sur 16. ≥ 14 : tient ; ≤ 11 : réfutée ; 12–13 : non
  concluant.
- **D2, « le miroir échange frustré et non frustré »** : sur 8 paires. ≥ 7 : tient ; ≤ 5 : réfutée ; 6 : non concluant.
- **D3, forme signée**, sur les paires où D2 tient, avec le contrôle de densité (« confondu » si la densité trie
  aussi bien).
- Témoins (sinon rien n'est conclu) : μ(Z⁸) < 10^{-9} ; μ(Λ) = μ(Λ*) à 10^{-9} près ; vecteurs minimaux A8 72,
  A9 90, A10 110, D8 112, D9 144, D10 180 ; le vecteur [μ > 10^{-6}] n'est pas identiquement nul.
- Attente de l'agent : D1 réfutée (les duaux A_n*, D_n* et les génériques sont imparfaits sans triangles) ; D2 non
  concluant ou tient de justesse (6/8 : les deux paires génériques échouent) ; D3 confondu.

## Expérience E : le point fixe du miroir comme point de bascule des optimums

Expérience de pensée. C et C′ montrent que le miroir est aveugle aux triangles. Mais il dit autre chose, par un
argument d'une ligne : si Λ minimise θ(s) parmi les réseaux de covolume 1, alors Λ* minimise θ(1/s). Donc, quand
l'optimum n'est pas isodual, il doit changer de camp en traversant s = 1 : le point fixe du miroir serait le point
de bascule entre deux cristaux duaux, comme le point critique d'Ising est le point fixe de Kramers–Wannier. Quand
l'optimum est isodual, il n'y a pas de bascule. L'intuition « le dur et le mou s'équilibrent » aurait alors une
forme exacte : l'équilibre est en s = 1.

Recherche de l'existant (de mémoire, sources non ouvertes) : Montgomery (1988), A2 minimise θ pour tout s en
dimension 2 ; Sarnak et Strömbergsson (2006), conjecture que le cubique à faces centrées minimise pour s > 1 et le
cubique centré pour s < 1 en dimension 3, et D4 en dimension 4 ; Cohn, Kumar, Miller, Radchenko et Viazovska
(2019), E8 et Leech universellement optimaux. L'énoncé testé est donc présumé connu ; c'est une contre-vérification.

Définitions : E_Λ(s) = θ_Λ(s), réseaux de covolume 1. Recherche en dimension n ∈ {2, 3, 4} : N_alea Gram aléatoires
(BᵀB, B normale, graine 10 + n) et N_desc descentes de Nelder–Mead sur les coefficients de Cholesky, depuis des
départs aléatoires ; (N_alea, N_desc) = (2000, 40) pour n = 2, 3 et (500, 20) pour n = 4. Évaluation rapide sur une
grille d'entiers après réduction LLL ; tout candidat à moins de 10^{-6} de la référence est réévalué exactement
(Fincke–Pohst, troncature 10^{-13}).

Prédictions :
- **E1 (dimension 3)** : à s = 2, aucun réseau trouvé n'a θ < θ_CFC - 10^{-10} ; le meilleur trouvé égale θ_CFC à
  10^{-8} près. À s = 1/2, de même avec le cubique centré.
- **E2 (bascule)** : θ_CFC(s) < θ_CC(s) pour s ∈ {1,1 ; 1,5 ; 2 ; 4} ; θ_CFC(s) > θ_CC(s) pour s ∈ {0,9 ; 0,5 ; 0,25} ;
  |θ_CFC(1) - θ_CC(1)| < 10^{-12}.
- **E3 (dimensions 2 et 4, pas de bascule)** : à s = 2 et à s = 1/2, aucun réseau trouvé ne bat A2 (n = 2) ni D4
  (n = 4) de plus de 10^{-10}, et le meilleur trouvé les égale à 10^{-8} près.
- **E4 (l'énoncé)** : dans les trois dimensions, l'optimum trouvé à s = 2 et celui trouvé à s = 1/2 sont duaux l'un
  de l'autre, et ils coïncident exactement quand l'optimum est isodual (n = 2 et 4), pas quand il ne l'est pas
  (n = 3). Tient si E1, E2 et E3 tiennent ; réfuté si un réseau trouvé bat une référence de plus de 10^{-10}.
- Mutants (doivent échouer) : E-N1, « θ_CFC(1) < θ_CC(1) - 10^{-9} » ; E-N2, sans normaliser le covolume (Gram de
  A3 et son inverse tels quels), « égalité en s = 1 à 10^{-6} près ».
- Témoin positif : en dimension 2, la recherche retrouve A2 à s = 2 (théorème de Montgomery) : écart < 10^{-8}.
  Si ce témoin échoue, la recherche est trop faible et rien n'est conclu.

Limites : une recherche numérique ne prouve pas une optimalité ; elle peut seulement la réfuter. Budget : 300 s.

## Résultat

(à remplir après le calcul, sous cette ligne, sans toucher au texte ci-dessus)
