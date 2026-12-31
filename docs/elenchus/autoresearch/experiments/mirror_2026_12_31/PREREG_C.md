# Expérience C : la frustration est-elle l'écart au miroir parfait ?

Écrit le 2026-12-31 par un agent IA (Claude), à la demande de Xav (« Fais un préenregistrement et des seuils […]
fais des expérimentations pour voir si cette intuition tient ou pas »). Texte figé AVANT tout calcul (sha256 dans
PREREG_C.md.sha256). Palier X. Rien de nouveau n'est présumé : les réseaux, leurs duaux et leurs vecteurs minimaux
sont classiques (Conway–Sloane, SPLAG).

## L'intuition, rendue testable

Pour un réseau Λ de covolume 1 en dimension n, le miroir s ↦ 1/s envoie sa série thêta sur celle de son dual :
θ_Λ(1/s) = s^{n/2} θ_{Λ*}(s), avec θ_Λ(s) = Σ_{v∈Λ} e^{-π s |v|²}. Le miroir est parfait quand Λ* est isométrique
à Λ (réseau isodual, ou unimodulaire).

- Écart au miroir : D_Λ(s) = log θ_Λ(s) - log θ_{Λ*}(s) (nul en s = 1 pour tout Λ, impair en log s).
  μ(Λ) = max |D_Λ(s)| pour s ∈ {1,25 ; 1,5 ; 2 ; 3 ; 4} ; σ(Λ) = D_Λ(2) (signé).
- Frustration, définie indépendamment : graphe des plus proches voisins de Λ (arêtes = vecteurs minimaux). Un
  triangle dans ce graphe frustre l'antiferromagnétisme d'Ising. τ(Λ) = proportion des paires (u, v) de vecteurs
  minimaux distincts dont la différence u - v est encore minimale. Λ est dit frustré si τ(Λ) > 0.

Réseaux (matrices de Gram, normalisées au covolume 1, duaux calculés par G^{-1}, pas supposés) : Z², A2, Z³, A3
(cubique à faces centrées), A3* (cubique centré), Z⁴, D4, A4, A4*, A5, A5*, A6, A6*, D5, D5*, D6, D6*, E8.
Soit 18 réseaux. Thêta par énumération de Fincke–Pohst à 10^{-15} relatif ; E8 par sa propre matrice de Gram
comme les autres.

## Prédictions et seuils (figés)

- **C1, forme forte : « frustré ⇔ miroir imparfait ».** Score = nombre de réseaux, sur 18, où [τ > 0] coïncide
  avec [μ > 10^{-6}].
  - ≥ 16/18 : l'intuition tient sous cette forme.
  - ≤ 12/18 : réfutée sous cette forme.
  - 13 à 15 : non concluant.
  - Zone grise de μ : 10^{-9} < μ ≤ 10^{-6} compte comme désaccord (on ne tranche pas en faveur de l'intuition).
- **C2, forme signée : « le signe de l'écart désigne le frustré ».** Pour les 6 paires (A3, A3*), (A4, A4*),
  (A5, A5*), (A6, A6*), (D5, D5*), (D6, D6*), on regarde le signe de σ du membre frustré (τ > 0).
  - 6/6 du même signe : tient sous cette forme ;
  - ≤ 4/6 : réfutée ;
  - 5/6 : non concluant.
  - Si une paire n'a pas exactement un membre frustré, elle est exclue et cela est signalé.
- **Contrôle de confusion (obligatoire).** Même test que C2 avec la densité d'empilement à la place de τ (le
  membre le plus dense). Si la densité donne aussi 6/6, un succès de C2 ne distingue pas la frustration de la
  densité : statut « confondu », pas « tient ».

## Témoins (doivent tenir, sinon le calcul est faux et rien n'est conclu)

- T1 : μ(Zⁿ) < 10^{-9} pour n = 2, 3, 4 (Zⁿ est unimodulaire) ; μ(E8) < 10^{-9}.
- T2 : pour toute paire, μ(Λ) = μ(Λ*) à 10^{-9} près (symétrie de la définition).
- T3 : les nombres de vecteurs minimaux retrouvent les valeurs classiques : A2 6, A3 12, A3* 8, D4 24, A4 20,
  E8 240, Z^n 2n.
- T4 (mutant, doit échouer) : remplacer le dual par Λ lui-même dans D donne μ = 0 partout ; C1 doit alors
  changer de score (sinon μ ne mesure rien).

## Prédiction de l'agent (pour mémoire, non décisionnelle)

L'agent s'attend à une réfutation de C1. Expérience de pensée : en dimension 2, tout réseau de covolume 1 est
isométrique à son dual (rotation d'un quart de tour), donc μ = 0 pour Z² comme pour A2, alors que A2 est frustré ;
E8 et D4 sont des miroirs parfaits et sont frustrés. Pour C2, l'agent s'attend à un succès dû à la densité (le
membre frustré est le plus dense), donc à « confondu ».

## Limites

Une seule définition de la frustration (triangles du graphe des plus proches voisins) et une seule de l'écart au
miroir. Une réfutation ne vaut que pour ces définitions. Les autres lectures (fractions « dur » et « mou » de
H167, énergie d'Ising antiferromagnétique, frustration des empilements de T2) ne sont pas testées ici. Le réseau
de Leech est hors calcul (unimodulaire, donc μ = 0 par théorème ; τ > 0 car 4 600 de ses vecteurs minimaux font
un produit scalaire 2 avec un vecteur minimal donné) : il est cité, pas compté. Budget : 120 s.

## Résultat

(à remplir après le calcul, sous cette ligne, sans toucher au texte ci-dessus)

Calcul fait le 2026-12-31 (0,6 s), `xp_c.py`, sortie `results_c.json`.

- T1, T2, T3 tiennent (Zⁿ et E8 : μ < 10^{-15} ; μ(Λ) = μ(Λ*) ; nombres de vecteurs minimaux classiques).
- **T4 échoue.** Le mutant (dual remplacé par Λ) donne le même score que le vrai calcul, 9/18. Ce n'est pas que
  μ ne mesure rien (μ > 10^{-4} sur 12 réseaux, 0 sur 6) : les deux scores coïncident par hasard, 6 réseaux
  frustrés et imparfaits plus 3 non frustrés et parfaits d'un côté, 9 non frustrés de l'autre. **C'est une erreur
  de conception du témoin, par l'agent.** Selon la règle écrite plus haut, rien n'est conclu pour C1 ni pour C2.
- Pour mémoire seulement (non décisionnel) : score C1 9/18 ; C2 6/6 signes négatifs, densité 6/6, donc
  « confondu » si le témoin avait tenu ; D4 et E8 sont des miroirs parfaits (μ ≈ 2·10^{-16}) et frustrés.
- Observation après coup : dans les 6 paires non isoduales, exactement un membre est frustré (le réseau de racines),
  et le miroir l'échange avec un dual non frustré. Elle est testée sous un nouveau texte, PREREG_C2.md.
