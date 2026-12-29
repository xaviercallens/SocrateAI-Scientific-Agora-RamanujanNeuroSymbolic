# H167 (brouillon, NON figé) : les trois sous-réseaux des hexagones durs et la décomposition de la série thêta de A₂

Rédigé le 2026-12-29 par un agent IA, à la demande du propriétaire. **Ce n'est pas encore un pré-enregistrement.**
Rien n'a été calculé sur les objets de ce brouillon au-delà de ce que la section 1 dit déjà vrai. Le propriétaire
a une intuition à ajouter (section 4). Le texte sera figé, haché (SHA-256) et commité AVANT tout calcul de test ;
il ne sera plus modifié ensuite.

## 1. Ce qui est déjà établi (avant ce brouillon)

- **Hexagones durs, phase ordonnée.** Variable x de Baxter, y = x³. Le paramètre d'activité vaut
  u = H/G = (xz)^(−1/5) = A0(y) + x A1(y) + x² A2(y) (H161). Les densités des sous-réseaux sont
  ρ1 = C·A0(y) et ρ2 = ρ3 = C·x²A2(y), avec C = f(−x,−x⁴)P(y)/Q(y)². C'est vérifié sur 87 coefficients
  (`hypothesis_h161/a_la_main/baxter_densites.py`), à partir des formules de Baxter citées par Campbell
  (2405.08425). Le rapport vaut ρ1/(x^{−2}ρ2) = A0/A2 = K/j3, une fonction de y seul.
- **Réseau A₂.** A₂ = {(a,b,c) ∈ Z³ : a+b+c = 0}. Ses trois classes modulo le sous-réseau d'indice 3 sont
  données par (a − b) mod 3 : c'est le 3-coloriage « x+y+z ≡ 0 mod 3 » de FrustratedOptimality (XCHECK round 10).
  - La série thêta de la classe 0 est θ0(q) = a(q³), où a(q) = Σ q^(m²+mn+n²) est la fonction cubique de
    Borwein.
  - Les classes 1 et 2 ont la même série θ1 = θ2, faite des normes ≡ 1 (mod 3). Leur somme 2θ1 est la
    composante 1 de la 3-dissection de a(q), et la composante 2 est nulle. **[Littérature, de mémoire : identité
    a(q) = a(q³) + 2c(q³) des Borwein, avec c(q³) à exposants ≡ 1 mod 3 ; à vérifier à la première étape.]**
- **L'analogie à tester.** Les deux systèmes ont une classe distinguée et deux classes égales par symétrie
  (ρ2 = ρ3 ; θ1 = θ2). La question est de savoir si l'analogie va au-delà de cette symétrie commune.

## 2. Tests candidats (à choisir et figer)

**T0, contrôle positif (doit réussir).** Refaire ρ1 = C·A0 et ρ2 = C·x²A2 sur des coefficients jamais calculés,
de 90 à 599. Refaire aussi a(q) = a(q³) + 2c(q³) sur 600 coefficients. Si l'un des deux échoue, le test s'arrête
et l'on corrige la mise en place, pas l'hypothèse.

**T1, relation algébrique de bas degré (cœur du test).** Soient X = A0/A2 (fonction de y) et
Y = θ1/θ0 = c(y)/a(y), en variable y.
- Ce sont deux fonctions modulaires, donc une relation polynomiale P(X, Y) = 0 existe toujours.
- Le contenu du test est son degré. Avant tout calcul, on détermine les groupes de congruence de X (niveau 15,
  à établir) et de Y (Y³ est, à une constante près, un Hauptmodul de Γ0(3) : à établir). On en déduit les degrés
  minimaux attendus (d_X, d_Y), comme indices de sous-groupes, et on les fige.
- Prédiction : la relation minimale, trouvée par algèbre linéaire exacte sur 600 coefficients, a exactement les
  degrés (d_X, d_Y) prédits.
- Hypothèse « forte » de l'analogie : il existe une relation de degré ≤ 3 en X et en Y. Prédiction de base : NON,
  sauf si (d_X, d_Y) ≤ (3, 3).

**T2, chargée Z₃.** On compare le paramètre d'ordre de Baxter, η(τ)η(5τ)/η(3τ)², à la série thêta de A₂ chargée
par le caractère de Z₃, b(q) = Σ ω^(m−n) q^(m²+mn+n²) = η(τ)³/η(3τ) (de mémoire, à vérifier en T0).
- Question : leur quotient est-il un quotient êta simple, de niveau 15 ?
- Prédiction à figer, par calcul des exposants : oui, et c'est trivial, R_B/b = η(5τ)/(η(τ)²η(3τ)). C'est donc
  un **contrôle d'honnêteté**. Le test porte sur la suite : ce quotient, ou sa transformée par Fricke, est-il une
  composante de H161 (A1, B2, D ou C) ?
- Prédiction de base : NON pour A1 et B2. Contrôle : D doit sortir, au facteur de Fricke près.

## 3. Contrôles qui doivent échouer (mutants)

- On remplace A₂ par Z² (le réseau carré, avec sa 2-dissection) : aucune relation de degré ≤ 3.
- On remplace u par la fraction continue cubique : les degrés changent selon les indices prédits.
- On permute A0 et A2 dans X : la relation trouvée doit disparaître ou changer de degré.

## 4. Intuition du propriétaire (à recueillir avant de figer)

> (à compléter par le propriétaire)

Une intuition se fige comme le reste : quelle quantité, quelle égalité ou inégalité, sur quelles données, et ce
qui la réfuterait. Si elle se transforme en test, elle prend la place de T1 ou s'y ajoute.

## 5. Budget, données, protocole

- Calcul exact en entiers et fractions (Python, sympy), au plus 300 s par test, sur une seule machine.
- Coefficients 0 à 89 déjà vus pour ρ1 et ρ2 ; tous les autres sont neufs.
- Le script sera commité avec l'énoncé figé, avant toute exécution.
- Toute modification après exécution donnera un nouveau numéro d'hypothèse.
- Aucune revendication de nouveauté ; lecture par un modèle d'une autre famille avant toute promotion.
