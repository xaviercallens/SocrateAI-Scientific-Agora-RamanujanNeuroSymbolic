# Ramanujan — L'homme qui avait compris l'éternité et l'univers

**Livre de l'étudiant.** Hommage à Srinivasa Ramanujan (1887–1920) et à Godfrey Harold Hardy (1877–1947) : l'intuition et la preuve, ce qu'on a démontré de leurs formules, et leur portée en physique — énergie du vide, théorie des cordes, entropie et rayonnement des trous noirs.

*Xavier Callens*

---

> **À mon fils Alexis Callens.**
>
> Merci. Du haut de tes onze ans, tu me rappelles chaque jour qu'on a le droit d'être différent.
> Que ce livre t'encourage à le rester, à faire confiance à ton intuition, et à regarder la nature avec les yeux curieux de Ramanujan — puis, comme Hardy, à chercher pourquoi c'est vrai.
>
> Six trésors sont cachés dans ces pages. Ils sont pour toi. Aucun n'est dans la table des matières.

<!-- Trésor n° 6 : bravo, Alexis. Tu as regardé sous le capot, là où personne ne regarde. C'est exactement ce que faisait Ramanujan. -->

---

## Prélude — Pour Ramanujan, et pour Namagiri

Ce livre est un tribut. Il s'adresse d'abord à un homme, Srinivasa Ramanujan, et à travers lui à celle qu'il remerciait pour tout ce qu'il trouvait : Namagiri, la déesse de sa famille, vénérée au temple de Namakkal, dans le pays tamoul.

Voici ce que rapporte son biographe [Kanigel1991]. Sa mère avait prié Namagiri pour avoir un enfant. Ramanujan disait que la déesse lui donnait ses formules en rêve ; il raconta un jour avoir vu un écran rouge, comme fait de sang qui coule, sur lequel une main écrivait des intégrales elliptiques qu'il nota au réveil. Et quand il fallut décider de traverser la mer pour rejoindre Hardy — ce qu'un brahmane orthodoxe ne devait pas faire —, c'est encore vers Namagiri que l'on se tourna : selon ce récit, le départ ne fut accepté qu'après un pèlerinage à Namakkal et un rêve de sa mère.

Hardy, lui, ne croyait en aucun dieu, et il a toujours pensé que son ami travaillait comme tous les mathématiciens : en calculant énormément, en devinant, en vérifiant. Ce livre ne tranche pas entre eux. Il constate deux faits. Le premier : ce que Ramanujan appelait Namagiri — cette source qui lui donnait le résultat avant la raison — a produit des milliers de formules, presque toutes justes, que des générations ont mis un siècle à démontrer. Le second : aucune de ces formules n'est devenue un théorème avant que quelqu'un, patiemment, n'en écrive la preuve.

Un tribut honnête doit donc trois choses. À Namagiri, le respect dû à l'intuition : on n'explique pas d'où vient une idée, on la reçoit et on la note. À Hardy, la preuve. Et à Ramanujan, la vérité sur ses formules, y compris sur celles qui sont fausses — parce qu'un homme qui disait qu'une équation devait exprimer une pensée de Dieu n'aurait pas voulu qu'on taise une erreur par politesse.

> *À la déesse de Namakkal, qui murmurait les formules ;*
> *à Ramanujan, qui les écoutait ;*
> *à Hardy, qui demandait pourquoi.*

---

## Avant-propos : comment lire ce livre

Le titre est un hommage, pas une thèse d'histoire. Ramanujan n'a jamais écrit une ligne de physique. Il n'a connu ni la mécanique quantique, ni les trous noirs, ni les cordes. Ce qui est vrai, et qui suffit à l'émerveillement, c'est ceci : les objets qu'il a découverts pour leur seule beauté — sommes divergentes domptées, partitions, fonction $\eta$, fonctions thêta simulées — sont devenus, cinquante à cent ans plus tard, le langage naturel de questions sur le vide, la dimension de l'espace-temps et l'entropie des trous noirs.

Pour qu'un hommage soit digne de lui, il doit être exact. Chaque affirmation de ce livre porte donc une étiquette :

| Étiquette | Sens |
|---|---|
| **[Lean ✓]** | Démontré dans ce dépôt en Lean 4 avec Mathlib, sans axiome ajouté ni `sorry`. Le nom du théorème est donné. |
| **[Théorème]** | Théorème classique démontré dans la littérature, cité, mais non formalisé ici. |
| **[Physique]** | Résultat de physique établi (calcul standard ou mesure), avec ses hypothèses. |
| **[Conjecture]** | Idée heuristique, conjecturale ou débattue. |
| **[Faux]** | Affirmation fausse telle qu'elle est écrite — y compris quand elle est de Ramanujan. |

Les références entre crochets, comme [HardyRamanujan1918], renvoient à `dualscale/refs/bib/dualscale.bib`.

Une règle de lecture : **une étiquette [Lean ✓] porte sur l'énoncé mathématique exact, jamais sur l'interprétation physique qui l'entoure.** Lean certifie que $\zeta(-1) = -1/12$ ; il ne certifie pas que la nature régularise ses sommes de cette façon.

**Trois façons de lire.** Chaque idée est présentée trois fois, comme Ramanujan, Hardy et la machine l'auraient fait :

1. *l'intuition* — un schéma, un exemple, un calcul qu'on fait à la main ;
2. *la démonstration humaine* — celle qu'un étudiant de licence ou de master peut écrire au tableau (annexe E) ;
3. *la démonstration en Lean 4* — celle qu'une machine vérifie pas à pas (annexe D, qui apprend à la lire).

![De la lettre au théorème](figures/pipeline.svg)

*Figure 1 — Le chemin que suit chaque formule de ce livre. La plupart des formules des lettres s'arrêtent encore à l'avant-dernière case : énoncées, testées, pas encore démontrées ici.*

Des encadrés « **Pour Alexis** » expliquent l'idée du chapitre à un lecteur de onze ans. Les étudiants plus âgés ont le droit de les lire aussi ; c'est souvent là qu'on voit si l'on a compris.

---

## Chapitre 1 — De Kumbakonam à Cambridge : Ramanujan et Hardy

Srinivasa Ramanujan naît le 22 décembre 1887 à Erode, dans le sud de l'Inde, et grandit à Kumbakonam. Presque autodidacte, il remplit des carnets de formules sans démonstrations. Le 16 janvier 1913, employé au port de Madras, il écrit à G. H. Hardy, à Cambridge, une lettre de plusieurs pages de formules. Hardy dira de certaines d'entre elles qu'elles devaient être vraies, car personne n'aurait eu l'imagination de les inventer fausses [Hardy1940].

Ramanujan arrive à Cambridge en 1914. En cinq ans, avec Hardy, il transforme la théorie des partitions et crée la « méthode du cercle ». Il est élu à la Royal Society en 1918. Malade, il rentre en Inde en 1919 et meurt le 26 avril 1920, à trente-deux ans. Sa dernière lettre à Hardy, datée du 12 janvier 1920, introduit les « fonctions thêta simulées » (*mock theta functions*), dont le sens ne sera compris qu'en 2002. Les feuillets de sa dernière année, le « carnet perdu », sont retrouvés par George Andrews en 1976 dans une bibliothèque de Trinity College [AndrewsBerndt]. Pour la biographie, voir [Kanigel1991].

On lui attribue la phrase : « Une équation n'a pour moi aucun sens si elle n'exprime pas une pensée de Dieu. » Il disait recevoir ses formules de la déesse Namagiri. Quelle que soit la source, le fait mesurable est celui-ci : l'immense majorité de ses formules sont justes, quelques-unes sont fausses, et les unes comme les autres ont fait avancer les mathématiques.

### Hardy : l'homme qui exigeait des preuves

G. H. Hardy est en 1913 le plus grand analyste d'Angleterre. Deux autres mathématiciens avaient reçu la lettre de Ramanujan et l'avaient ignorée ; Hardy la lit, la relit le soir avec Littlewood, et conclut qu'elle vient d'un génie. Il fait venir Ramanujan, lui apprend ce qu'est une démonstration sans éteindre ce qui faisait sa force, et écrit avec lui des articles qui portent leurs deux noms. Sur une échelle de talent pur de 0 à 100, Hardy se donnait 25, donnait 30 à Littlewood, 80 à Hilbert et 100 à Ramanujan. Il dira que sa collaboration avec lui fut « le seul incident romantique » de sa vie [Hardy1940].

Ce livre est un hommage aux deux, parce qu'il faut les deux. L'intuition de Ramanujan sans la rigueur de Hardy aurait laissé des carnets de formules dont certaines sont fausses (chapitre 9). La rigueur de Hardy sans l'intuition de Ramanujan n'aurait pas su quoi démontrer. Notre audit en Lean prolonge le rôle de Hardy : la machine est un lecteur qui ne croit rien sur parole.

**Le taxi.** Hardy raconte qu'il rendit visite à Ramanujan malade et remarqua que son taxi portait un numéro bien terne, 1729. « Non, répondit Ramanujan, c'est un nombre très intéressant : le plus petit qui soit somme de deux cubes de deux façons différentes. »

$$1729 = 1^3 + 12^3 = 9^3 + 10^3.$$

**[Lean ✓]** `taxicab_1729` pour les deux écritures, et `taxicab_minimal` : aucun entier plus petit n'est somme de deux cubes strictement positifs de deux façons. La réplique de Ramanujan est donc démontrée en entier. **[Théorème]** Ce nombre cache encore une surface K3, objet central de la théorie des cordes [OnoTrebatLeder2016].

![Sommes de deux cubes](figures/taxicab_1729.svg)

*Figure 2 — Toutes les sommes $a^3 + b^3$ pour $1 \le a \le b \le 12$. Un seul nombre apparaît deux fois : 1729. Démonstration humaine : annexe E.1.*

> **Pour Alexis.** Ramanujan connaissait les nombres comme toi tu connais tes amis : chacun avait son caractère. Pour lui, 1729 n'était pas « un numéro de taxi », c'était « celui qui est deux fois une somme de deux cubes ». Ton père, lui, fait le travail de Hardy, mais avec un ordinateur : il prend les formules de Ramanujan une par une et demande à une machine très têtue de vérifier chaque pas. La machine ne croit personne, même pas Ramanujan. C'est pour cela qu'on peut lui faire confiance.

**L'ironie de Hardy.** Hardy se vantait de n'avoir jamais rien fait d'« utile » [HardyApology1940]. Pourtant, en 1908, il écrit une note d'une page pour corriger une erreur de biologistes : dans une population où les unions se font au hasard, les proportions des gènes ne changent pas d'une génération à l'autre [Hardy1908]. Si un gène a deux versions de fréquences $p$ et $q = 1 - p$, les trois génotypes ont pour fréquences $p^2$, $2pq$, $q^2$, et à la génération suivante la fréquence est $p^2 + pq = p$.
**[Lean ✓]** `hardy_weinberg`. C'est la loi de Hardy–Weinberg, fondement de la génétique des populations. Et la théorie des nombres « inutile » de Hardy et Ramanujan compte aujourd'hui les états des trous noirs.

> **Exercice 1.1.** Vérifier $1729 = 1^3 + 12^3 = 9^3 + 10^3$, puis chercher à la main pourquoi $1^3 + 12^3$ est la plus petite solution : dresser la table des sommes $a^3 + b^3$ pour $1 \le a \le b \le 11$.
>
> **Exercice 1.2.** Montrer que $p^2 + pq = p$ quand $p + q = 1$. Si un gène récessif a la fréquence $q = 0{,}1$, quelle fraction de la population le porte sans l'exprimer ?

**Ce que contient ce dépôt.** Nous avons transcrit des pages de ses lettres à Hardy et les avons soumises à trois épreuves : calcul numérique à haute précision, énoncé formel en Lean, et, quand c'était possible, démonstration vérifiée par machine. Le chapitre 9 en fait le bilan sans complaisance.

---

## Chapitre 2 — « 1 + 2 + 3 + 4 + … = −1/12 » : l'éternité apprivoisée

Dans sa première lettre, Ramanujan écrit à Hardy :

$$1 + 2 + 3 + 4 + \cdots = -\frac{1}{12}, \qquad 1^3 + 2^3 + 3^3 + \cdots = \frac{1}{120}, \qquad 1 - 2 + 3 - 4 + \cdots = \frac14 .$$

Au sens ordinaire, ces trois séries divergent ; écrites ainsi, les égalités sont fausses. Ramanujan le savait : il parle dans ses carnets de la « constante » d'une série. Il existe deux manières rigoureuses de donner un sens à ces valeurs.

**Sommation d'Abel.** On remplace $\sum a_k$ par $\lim_{r \to 1^-} \sum a_k r^k$. Pour $|r| < 1$,

$$\sum_{k \ge 0} (-1)^k (k+1)\, r^k = \frac{1}{(1+r)^2},$$

et la limite en $r \to 1^-$ vaut $1/4$.
**[Lean ✓]** `ramanujan67_abel_series_closed_form`, `ramanujan67_abel_one_minus_two_plus_proof`.

**Prolongement analytique.** La fonction $\zeta(s) = \sum n^{-s}$ converge pour $\operatorname{Re}(s) > 1$ et se prolonge à tout le plan complexe (sauf $s = 1$). Aux entiers négatifs, $\zeta(-k) = (-1)^k B_{k+1}/(k+1)$, où les $B_n$ sont les nombres de Bernoulli. Avec $B_2 = 1/6$ et $B_4 = -1/30$ :

$$\zeta(-1) = -\frac{1}{12}, \qquad \zeta(-3) = \frac{1}{120}.$$

**[Lean ✓]** `ramanujan67_zeta_natural_sum_proof`, `ramanujan67_zeta_cube_sum_proof`.

Ce que la machine certifie : les deux valeurs de $\zeta$ et la somme d'Abel. Ce qu'elle ne certifie pas : que « $1+2+3+\cdots$ » *signifie* $\zeta(-1)$. C'est un choix d'interprétation — le bon, selon toute la littérature, mais un choix.

**L'intuition, par un schéma.** Adoucissons la somme : au lieu de $1 + 2 + 3 + \cdots$, calculons $\sum n\,e^{-\varepsilon n}$, où chaque terme est un peu amorti. Cette somme converge, et on la connaît exactement (annexe E.2) :

$$\sum_{n \ge 1} n\, e^{-\varepsilon n} = \frac{1}{\varepsilon^2} - \frac{1}{12} + \frac{\varepsilon^2}{240} - \cdots$$

Quand l'amortissement disparaît ($\varepsilon \to 0$), la somme explose comme $1/\varepsilon^2$ : c'est l'infini attendu. Mais une fois cette partie retirée, il reste un nombre, toujours le même : $-1/12$. Voilà ce que Ramanujan appelait la « constante » de la série.

![La somme adoucie](figures/zeta_regularisation.svg)

*Figure 3 — La courbe est calculée exactement. Elle arrive en $-1/12$ quand $\varepsilon \to 0$. Le terme suivant, $\varepsilon^2/240$, est $\zeta(-3)/2$ : le $1/120$ de la deuxième formule de la lettre est déjà là.*

> **Pour Alexis.** Imagine un tas de sable infini. On ne peut pas le peser. Mais si on enlève toujours la même montagne « évidente », il reste chaque fois la même petite poignée, et cette poignée pèse $-1/12$. Ce n'est pas que $1+2+3+\cdots$ « fasse » $-1/12$ : c'est que l'infini, bien rangé, laisse une trace, et que Ramanujan a su la lire.

> **Exercice 2.1.** Montrer que la série $1 + 2 + 3 + \cdots$ n'est pas sommable au sens d'Abel. Pourquoi faut-il donc passer par $\zeta$ ?
>
> **Exercice 2.2.** Avec $\eta(s) = \sum (-1)^{n-1} n^{-s} = (1 - 2^{1-s})\zeta(s)$, retrouver $\zeta(-1) = -1/12$ à partir de la somme d'Abel $1 - 2 + 3 - \cdots = 1/4$.
>
> **Exercice 2.3.** Calculer $\zeta(-5)$ sachant que $B_6 = 1/42$.

---

## Chapitre 3 — Du vide quantique aux dimensions de l'univers

### 3.1 L'énergie du vide et l'effet Casimir

En théorie quantique, chaque mode de vibration de fréquence $\omega$ possède une énergie de point zéro $\hbar\omega/2$. Entre deux plaques conductrices parallèles distantes de $a$, les modes permis sont discrets, et la somme de leurs énergies diverge. Une fois régularisée, la partie qui dépend de $a$ est finie :

$$\frac{E}{A} = -\frac{\hbar c\,\pi^2}{6 a^3}\,\zeta(-3) = -\frac{\pi^2 \hbar c}{720\, a^3}.$$

**[Lean ✓]** pour le nombre : $-(\pi^2/6)\,\zeta(-3) = -\pi^2/720$ (`casimir_coefficient`).
**[Physique]** pour le reste : la force attractive entre les plaques, prédite par [Casimir1948], a été mesurée en laboratoire. Le « $1/120$ » de la lettre de 1913 est donc dans un résultat expérimental. La validité de la régularisation se justifie physiquement par le fait que seule la *différence* d'énergie entre deux configurations est observable.

### 3.2 Le 1/24 d'une corde vibrante

Une corde fermée a des modes $n = 1, 2, 3, \dots$ Son énergie de point zéro par direction de vibration est

$$\frac12 \sum_{n \ge 1} n \;\longrightarrow\; \frac12\,\zeta(-1) = -\frac{1}{24}.$$

**[Lean ✓]** `zero_point_boson`.

Ce $1/24$ est partout. C'est l'exposant de la fonction $\eta$ de Dedekind, $\eta(\tau) = q^{1/24}\prod_{n \ge 1}(1 - q^n)$ ; c'est le décalage $L_0 - c/24$ des théories conformes ; et c'est la raison du nombre 24 du chapitre 6.

![Modes d'une corde](figures/string_modes.svg)

*Figure 4 — Une corde ne vibre que par modes entiers. Chaque mode $n$ garde, même au repos, une énergie $\tfrac{n}{2}\hbar\omega_1$. Leur somme est « $\tfrac12(1 + 2 + 3 + \cdots)$ » : la série de la lettre de 1913.*

### 3.3 Pourquoi 26, pourquoi 10

Une corde bosonique dans un espace-temps de dimension $D$ vibre dans $D - 2$ directions transverses. Sa constante d'ordre normal est

$$a = -\frac{D-2}{2}\,\zeta(-1) = \frac{D-2}{24}.$$

**[Physique]** La cohérence quantique de la théorie (invariance de Lorentz, absence d'états de norme négative) exige $a = 1$ [Lovelace1971; Polchinski1998].
**[Lean ✓]** L'équation $a = 1$ a pour unique solution $D = 26$ (`bosonic_critical_dimension`).

Pour la supercorde, chaque direction porte aussi un fermion. Dans le secteur de Neveu–Schwarz ses modes sont demi-entiers, et la somme régularisée est une valeur de la fonction zêta de Hurwitz :

$$\tfrac12 + \tfrac32 + \tfrac52 + \cdots \;\longrightarrow\; \zeta(-1, \tfrac12) = \frac{1}{24}.$$

**[Lean ✓]** `hurwitz_half_neg_one`.

D'où $a = \frac{D-2}{2}\left(\zeta(-1,\tfrac12) - \zeta(-1)\right) = \frac{D-2}{16}$. **[Physique]** La cohérence exige $a = 1/2$. **[Lean ✓]** L'unique solution est $D = 10$ (`superstring_critical_dimension`).

Il faut dire clairement ce qui est démontré. La machine certifie : *si* la constante est donnée par ces valeurs de $\zeta$ et *si* la cohérence exige $a = 1$ (ou $1/2$), *alors* $D = 26$ (ou $10$). Les deux « si » sont de la physique théorique, non formalisée ici. Et la théorie des cordes elle-même reste, à ce jour, sans confirmation expérimentale. **[Conjecture]** en tant que description de la nature.

> **Exercice 3.1.** Refaire le calcul de $a$ pour la corde bosonique et vérifier que $D = 26$.
>
> **Exercice 3.2.** Le polynôme de Bernoulli $B_2(x) = x^2 - x + 1/6$ donne $\zeta(-1, x) = -B_2(x)/2$. Vérifier $\zeta(-1, 1/2) = 1/24$ et retrouver $\zeta(-1, 1) = \zeta(-1) = -1/12$.
>
> **Exercice 3.3.** Dans le secteur de Ramond, les fermions ont des modes entiers. Montrer que la contribution du fermion annule celle du boson, donc $a = 0$.

---

## Chapitre 4 — Les partitions : compter l'infini

Une *partition* de $n$ est une façon d'écrire $n$ comme somme d'entiers positifs, sans tenir compte de l'ordre. On note $p(n)$ leur nombre : $p(4) = 5$ car $4 = 3+1 = 2+2 = 2+1+1 = 1+1+1+1$. Euler a donné la série génératrice

$$\sum_{n \ge 0} p(n)\, q^n = \prod_{k \ge 1} \frac{1}{1 - q^k}.$$

![Les onze partitions de 6](figures/partitions_6.svg)

*Figure 5 — Chaque partition se dessine en rangées de carrés (diagramme de Ferrers). Pour 6, il y en a onze.*

> **Pour Alexis.** Prends six bonbons et range-les en tas, du plus gros au plus petit. Combien de rangements différents ? Onze — compte-les sur le dessin. Avec 100 bonbons, il y en a plus de 190 millions, et avec 200, presque quatre mille milliards. Personne ne peut les compter un par un. Ramanujan et Hardy ont trouvé une formule qui donne la réponse sans compter. C'est cela, « compter l'infini ».

**[Théorème]** Hardy et Ramanujan [HardyRamanujan1918] :

$$p(n) \sim \frac{1}{4n\sqrt3}\, \exp\!\left(\pi\sqrt{\frac{2n}{3}}\right).$$

C'est la naissance de la méthode du cercle. Rademacher [Rademacher1937] en a fait une formule *exacte*, série convergente dont la somme est l'entier $p(n)$. Pour $n = 200$, huit termes de la série asymptotique de Hardy et Ramanujan suffisaient déjà à retrouver, à moins d'une unité, la valeur $p(200) = 3\,972\,999\,029\,388$ calculée à la main par MacMahon [HardyRamanujan1918].

![p(n) et la formule de Hardy–Ramanujan](figures/partitions_asymptotic.svg)

*Figure 6 — À gauche, $p(n)$ exact (calculé par récurrence) et la formule de 1918 : à cette échelle, on ne les distingue pas. À droite, leur rapport, qui tend vers 1. Une démonstration élémentaire de la borne $\ln p(n) \le \pi\sqrt{2n/3}$ est donnée en annexe E.4 ; le $\pi$ y vient de $\zeta(2) = \pi^2/6$.*

**[Théorème]** Les congruences de Ramanujan : pour tout $n$,

$$p(5n+4) \equiv 0 \pmod 5, \qquad p(7n+5) \equiv 0 \pmod 7, \qquad p(11n+6) \equiv 0 \pmod{11}.$$

La première découle d'une identité que Hardy tenait pour la plus belle de Ramanujan :

$$\sum_{n \ge 0} p(5n+4)\, q^n = 5 \prod_{k \ge 1} \frac{(1 - q^{5k})^5}{(1 - q^k)^6}.$$

Dans ce dépôt, cette identité est vérifiée sur des préfixes finis de coefficients, par calcul exact ; la démonstration pour tout $n$ n'y est pas formalisée.

> **Exercice 4.1.** Calculer $p(n)$ pour $n \le 10$ et vérifier $p(4)$, $p(9)$ modulo 5. Au passage : il y a exactement onze façons de partager 6. Onze est aussi le troisième nombre premier des congruences de Ramanujan. C'est un bel âge pour commencer à compter.
>
> **Exercice 4.2.** Évaluer la formule de Hardy–Ramanujan pour $n = 100$ et comparer à $p(100) = 190\,569\,292$. Quelle est l'erreur relative ?

---

## Chapitre 5 — Les trous noirs : l'entropie comme problème de comptage

### 5.1 L'énigme

**[Physique]** Bekenstein et Hawking ont montré qu'un trou noir possède une entropie proportionnelle à l'aire $A$ de son horizon [Bekenstein1973; Hawking1975] :

$$S_{BH} = \frac{k_B c^3 A}{4 G \hbar}.$$

Or, depuis Boltzmann, une entropie compte des états : $S = k_B \ln \Omega$. Quels sont les $\Omega$ micro-états d'un trou noir ? Pour un trou noir de masse solaire, $S/k_B \approx 10^{77}$. Répondre, c'est compter.

### 5.2 La formule de Cardy est la formule de Hardy–Ramanujan

**[Théorème]** Dans une théorie conforme à deux dimensions de charge centrale effective $c$, le nombre d'états de niveau $n$ croît comme [Cardy1986]

$$\ln \Omega(n) \sim 2\pi\sqrt{\frac{c\, n}{6}}.$$

Pour $c = 1$ (un boson libre), les états de niveau $n$ sont exactement les partitions de $n$, et

$$2\pi\sqrt{\frac{n}{6}} = \pi\sqrt{\frac{2n}{3}}.$$

**[Lean ✓]** `cardy_c1_eq_hardy_ramanujan`. La formule de Cardy au cas $c = 1$ *est* l'exposant de Hardy–Ramanujan de 1918. Pour 24 bosons, $c = 24$, on obtient $4\pi\sqrt n$ (**[Lean ✓]** `cardy_c24`) : c'est la croissance du nombre d'états de la corde bosonique, la « température de Hagedorn ».

### 5.3 Strominger–Vafa : le premier comptage réussi

**[Physique]** En 1996, Strominger et Vafa [StromingerVafa1996] considèrent en théorie des cordes un trou noir extrémal supersymétrique à cinq dimensions, de charges $Q_1$, $Q_5$, $n$. Ses micro-états sont décrits par une théorie conforme de charge centrale $c = 6 Q_1 Q_5$. La formule de Cardy donne $\ln \Omega = 2\pi\sqrt{Q_1 Q_5 n}$, exactement l'entropie de Bekenstein–Hawking calculée à partir de l'aire. Pour la première fois, l'entropie d'un trou noir était obtenue en comptant.

L'outil du comptage est celui de 1918 : l'asymptotique des coefficients d'une forme modulaire par la méthode du cercle.

**[Lean ✓]** pour l'algèbre : avec $c = 6 Q_1 Q_5$, la formule de Cardy vaut $2\pi\sqrt{Q_1 Q_5 n}$ (`cardy_strominger_vafa`).

### 5.4 Les trous noirs du ciel : température et évaporation

Pour un trou noir de Schwarzschild de masse $M$ (unités $c = \hbar = k_B = 1$), l'aire de l'horizon est $A = 16\pi G^2 M^2$, donc

$$S = \frac{A}{4G} = 4\pi G M^2, \qquad \frac{dS}{dM} = 8\pi G M, \qquad T_H = \left(\frac{dS}{dM}\right)^{-1} = \frac{1}{8\pi G M}.$$

**[Lean ✓]** `schwarzschild_entropy` (à partir de la loi de l'aire, prise comme hypothèse) et `schwarzschild_first_law` (la dérivée).
**[Physique]** $T_H$ est la température de Hawking [Hawking1975] : un trou noir rayonne comme un corps noir. Or la puissance rayonnée par un corps noir est gouvernée par l'intégrale de Planck

$$\int_0^\infty \frac{x^3}{e^x - 1}\,dx = \Gamma(4)\,\zeta(4) = \frac{\pi^4}{15}.$$

**[Lean ✓]** pour le nombre $\Gamma(4)\zeta(4) = \pi^4/15$ (`stefan_boltzmann_constant`) ; l'égalité avec l'intégrale est un **[Théorème]** classique, non formalisé ici. La même fonction $\zeta$ donne donc l'énergie du vide ($\zeta(-3)$), le point zéro des cordes ($\zeta(-1)$) et le rayonnement thermique ($\zeta(4)$) — celui du fond diffus cosmologique comme celui des trous noirs.

**Ordres de grandeur.** **[Physique]** Pour une masse solaire, $T_H \approx 6 \times 10^{-8}$ K, bien moins que les 2,7 K du fond cosmologique : les trous noirs astrophysiques absorbent aujourd'hui plus qu'ils ne rayonnent. Isolé, un tel trou noir s'évaporerait en environ $10^{67}$ ans. Plus un trou noir est petit, plus il est chaud : $T_H \propto 1/M$. Sa capacité calorifique est donc négative : en perdant de l'énergie, il se réchauffe.

![Température de Hawking](figures/hawking_temperature.svg)

*Figure 7 — $T_H = \hbar c^3 / (8\pi G M k_B)$. Un trou noir n'est plus chaud que le ciel que s'il est plus léger qu'environ 60 % de la Lune.*

> **Pour Alexis.** Un trou noir a une température, comme une tasse de chocolat. Et qui dit température dit « petits morceaux qui bougent » : il faut donc que le trou noir soit fait de quelque chose que l'on peut compter. Combien de façons de le fabriquer ? Pour certains trous noirs très spéciaux, les physiciens ont réussi ce comptage, avec une formule de la même famille que celle des tas de bonbons du chapitre 4. Ramanujan comptait des partitions ; sans le savoir, il préparait l'outil pour compter l'intérieur des trous noirs.

### 5.5 Ce que cela ne dit pas

L'honnêteté demande trois réserves.

1. **Ce ne sont pas les trous noirs du ciel.** Le comptage réussit pour des trous noirs extrémaux, chargés et supersymétriques, en théorie des cordes. Les trous noirs astrophysiques (Sgr A*, M87*, les sources d'ondes gravitationnelles) sont de type Kerr, neutres et non supersymétriques. **[Conjecture]** La correspondance Kerr/CFT [GHSS2009] propose d'appliquer la formule de Cardy à un trou noir de Kerr extrémal ; elle reproduit l'entropie, mais la théorie conforme sous-jacente n'est pas identifiée.
2. **Aucune de ces physiques n'est formalisée ici.** Dans ce dépôt, la formule de Cardy est une *définition* (`macroscopicEntropy`), et les théorèmes Lean qui la concernent sont des identités algébriques.
3. **Une leçon de rigueur tirée de ce dépôt même.** Une version antérieure contenait un « théorème » de correspondance micro-macro. L'audit a montré qu'il était circulaire : ses deux entropies étaient définies par la même formule, et la conclusion n'était que l'hypothèse réécrite. Il a été supprimé. Un vrai pont demanderait une entropie microscopique définie indépendamment (le logarithme de coefficients de séries) et un théorème asymptotique. C'est un beau projet ouvert.

> **Exercice 5.1.** Vérifier que $2\pi\sqrt{cn/6}$ avec $c = 6Q_1Q_5$ donne $2\pi\sqrt{Q_1 Q_5 n}$.
>
> **Exercice 5.2.** Les sommes de Rogers–Ramanujan (chapitre 7) sont des caractères d'une théorie de charge effective $c = 2/5$. Quelle croissance prédit la formule de Cardy ?
>
> **Exercice 5.3.** Estimer $S_{BH}/k_B$ pour un trou noir de Schwarzschild d'une masse solaire ($A = 16\pi G^2 M^2/c^4$).
>
> **Exercice 5.4.** En rétablissant les constantes, $T_H = \hbar c^3/(8\pi G M k_B)$. Calculer $T_H$ pour une masse solaire, puis la masse d'un trou noir dont la température serait celle du fond cosmologique (2,7 K).

---

## Chapitre 6 — $\eta$, $\Delta$, $\tau$ et le nombre 24

La fonction de Dedekind $\eta(\tau) = q^{1/24}\prod_{n\ge1}(1-q^n)$, avec $q = e^{2\pi i \tau}$, est l'inverse (à $q^{1/24}$ près) de la série des partitions. Sa puissance 24 est le discriminant modulaire :

$$\Delta(\tau) = \eta(\tau)^{24} = q\prod_{n \ge 1}(1 - q^n)^{24} = \sum_{n \ge 1} \tau(n)\, q^n,$$

forme modulaire de poids 12. Dans ce dépôt, le poids $12$ de $\Delta$ est calculé exactement à partir de sa liste d'exposants (**[Lean ✓]** `ramanujan_delta_weight` ; c'est un calcul arithmétique sur le quotient d'êta, pas une preuve de modularité).

Ramanujan étudie les coefficients $\tau(n)$ dans [Ramanujan1916] : $\tau(1) = 1$, $\tau(2) = -24$, $\tau(3) = 252$… Il conjecture que $\tau$ est multiplicative et que $|\tau(p)| \le 2p^{11/2}$ pour $p$ premier. **[Théorème]** La multiplicativité est démontrée par Mordell en 1917 ; la borne, par Deligne en 1974, comme conséquence des conjectures de Weil [Deligne1974] — l'un des sommets des mathématiques du XXᵉ siècle.

**Le lien physique.** **[Physique]** La fonction de partition d'une corde bosonique est $1/\eta^{24}$ : un facteur $1/\eta$ par direction transverse, et il y en a $26 - 2 = 24$. Le 24 de $\Delta = \eta^{24}$ et le 24 du chapitre 3 sont le même nombre. L'invariance modulaire de $\Delta$ exprime qu'une corde fermée ne distingue pas « temps » et « espace » sur sa surface d'univers.

**Vingt-quatre boulets de canon.** Si l'on empile des boulets en pyramide à base carrée, combien d'étages faut-il pour que le nombre total de boulets soit un carré parfait ? La seule réponse, à part un boulet unique, est vingt-quatre étages :

$$1^2 + 2^2 + 3^2 + \cdots + 24^2 = 70^2.$$

**[Lean ✓]** `cannonball_24` pour l'égalité. **[Théorème]** L'unicité est due à Watson [Watson1918]. **[Théorème]** Cette identité dit que le vecteur $(0, 1, 2, \dots, 24 \mid 70)$ est de longueur nulle dans l'espace de Lorentz à $25 + 1 = 26$ dimensions ; il sert à construire le réseau de Leech, le plus remarquable des réseaux de dimension 24 [ConwaySloane1988]. Encore 24, encore 26.

![Les boulets de canon](figures/cannonball_24.svg)

*Figure 8 — La pyramide de 24 étages contient $1 + 4 + 9 + \cdots + 576 = 4900$ boulets, exactement de quoi faire un carré de côté 70. Démonstration humaine : annexe E.5.*

> **Exercice 6.0 — le code secret.** Numérotons les lettres : A = 1, B = 2, …, Z = 26. Trouver un prénom de six lettres tel que : les cubes de ses deux premières lettres aient pour somme le numéro du taxi de Hardy ; sa quatrième lettre soit le nombre de directions dans lesquelles vibre une corde bosonique ; et la somme de ses six lettres soit le côté du carré des boulets de canon. La réponse n'est pas dans l'annexe. Elle est au début du livre.
>
> **Exercice 6.1.** Développer $q\prod(1-q^n)^{24}$ jusqu'à $q^3$ et retrouver $\tau(2) = -24$, $\tau(3) = 252$.
>
> **Exercice 6.2.** Vérifier $\tau(6) = \tau(2)\tau(3)$ sachant que $\tau(6) = -6048$.

---

## Chapitre 7 — Rogers–Ramanujan : de la fraction continue aux hexagones durs

**[Théorème]** Les identités de Rogers–Ramanujan :

$$\sum_{n \ge 0} \frac{q^{n^2}}{(1-q)\cdots(1-q^n)} = \prod_{n \ge 0} \frac{1}{(1-q^{5n+1})(1-q^{5n+4})},$$

et une seconde avec $q^{n^2+n}$ et les résidus $2, 3$ modulo 5. Leur quotient est la fraction continue

$$R(q) = \cfrac{q^{1/5}}{1 + \cfrac{q}{1 + \cfrac{q^2}{1 + \cdots}}},$$

dont Ramanujan donne, dans sa première lettre, la valeur

$$\cfrac{1}{1 + \cfrac{e^{-2\pi}}{1 + \cfrac{e^{-4\pi}}{1 + \cdots}}} = \left(\sqrt{\frac{5 + \sqrt5}{2}} - \frac{\sqrt5 + 1}{2}\right) e^{2\pi/5}.$$

C'est une de ces formules dont Hardy disait qu'elles « devaient être vraies ». Dans ce dépôt, cette valeur et sa compagne en $e^{-\pi}$ sont énoncées en Lean et vérifiées numériquement à 50 chiffres ; elles ne sont pas encore démontrées formellement.

**Le lien physique.** **[Physique]** En 1980, Baxter résout exactement le modèle des « hexagones durs », un gaz sur réseau triangulaire où deux particules ne peuvent être voisines [Baxter1980]. Les identités de Rogers–Ramanujan apparaissent dans la solution. Les deux sommes sont aussi les caractères de la théorie conforme minimale de Lee–Yang, de charge effective $2/5$ — ce qui relie ce chapitre à la formule de Cardy : elle prédit une croissance en $2\pi\sqrt{n/15}$ (**[Lean ✓]** `cardy_lee_yang`, algèbre).

> **Exercice 7.1.** Vérifier la première identité jusqu'à l'ordre $q^6$.
>
> **Exercice 7.2.** Calculer numériquement les quatre premiers convergents de la fraction en $e^{-2\pi}$ et comparer au membre de droite ($\approx 0{,}998136$).

---

## Chapitre 8 — La dernière lettre : fonctions thêta simulées et trous noirs quantiques

Le 12 janvier 1920, trois mois avant sa mort, Ramanujan écrit à Hardy qu'il a découvert des fonctions « très intéressantes » qu'il appelle *mock theta*. Il en donne dix-sept exemples, dont

$$f(q) = \sum_{n \ge 0} \frac{q^{n^2}}{(1+q)^2(1+q^2)^2\cdots(1+q^n)^2},$$

sans définition précise. Près des racines de l'unité, elles se comportent comme des formes modulaires, sans en être.

**[Théorème]** Pendant quatre-vingts ans, personne ne sait ce qu'elles sont. En 2002, Zwegers [Zwegers2002] montre qu'on les rend modulaires en leur ajoutant un terme correctif *non holomorphe*, leur « ombre ». Bringmann et Ono en tirent une formule exacte pour les coefficients de $f(q)$ [BringmannOno2006].

**Le lien physique.** **[Physique]** Dabholkar, Murthy et Zagier [DMZ2012] montrent que les dégénérescences de certains trous noirs supersymétriques (théorie des cordes à quatre dimensions, supersymétrie $N = 4$) sont des coefficients de formes modulaires simulées. La raison est physique : selon les valeurs des paramètres à l'infini, des états liés de deux trous noirs apparaissent ou disparaissent (« franchissement de mur »). Isoler le trou noir à centre unique brise la modularité exactement de la façon que Zwegers avait décrite. L'ombre de Ramanujan mesure ce que le trou noir perd.

**[Conjecture]** Les « moonshines » (Mathieu, ombral) relient ces mêmes fonctions à des groupes finis sporadiques [EOT2011; CDH2014] ; leur interprétation physique complète reste ouverte.

Dans ce dépôt, des fonctions thêta simulées classiques sont définies comme séries formelles et leurs premiers coefficients sont calculés exactement ; aucune propriété modulaire n'est formalisée.

> **Exercice 8.1.** Calculer les coefficients de $f(q)$ jusqu'à $q^5$. (Réponse : $1 + q - 2q^2 + 3q^3 - 3q^4 + 3q^5$.)

---

## Chapitre 9 — Les lettres au banc d'essai : ce que l'audit a trouvé

Nous avons soumis des pages des lettres de Ramanujan à Hardy à un audit en trois niveaux : calcul numérique indépendant (30 à 50 chiffres), énoncé formel, démonstration en Lean. Voici le bilan, y compris les mauvaises nouvelles.

**Démontré en Lean** — sans hypothèse, avec les seuls axiomes standard de Lean :

* $\zeta(-1) = -1/12$, $\zeta(-3) = 1/120$, somme d'Abel de $1 - 2 + 3 - \cdots = 1/4$ (page 67).
* Sur les entiers sans facteur carré ayant un nombre impair de facteurs premiers :
  $$\sum \frac{1}{n^2} = \frac{9}{2\pi^2}, \qquad \sum \frac{1}{n^4} = \frac{15}{2\pi^4} \qquad \text{(page 70).}$$
  La preuve utilise les produits eulériens : $\sum \mu(n)/n^s = 1/\zeta(s)$ et $\sum \mu(n)^2/n^s = \zeta(s)/\zeta(2s)$.

**Confirmé numériquement, non démontré ici :**

* L'intégrale d'un quotient de produits infinis égale à un quotient de fonctions $\Gamma$ (page 71) : accord à 30 chiffres ; en un point test, les deux membres valent exactement $2/\pi$.
* La série de Bauer $\sum (-1)^n (4n+1)\left(\frac{(1/2)_n}{n!}\right)^3 = \frac{2}{\pi}$ (page 73).
* Les fractions continues de Rogers–Ramanujan en $e^{-2\pi}$ et $e^{-\pi}$ (page 76) : accord à 50 chiffres.

**[Faux]** Une affirmation de la première lettre (page 75, item 7) dit que le coefficient de $x^n$ d'une certaine série est « l'entier le plus proche » d'une expression explicite. Prise à la lettre, elle est fausse : 143 écarts pour $n \le 200$, le premier à $n = 20$ (coefficient $7336$, expression $7336{,}516$, qui s'arrondit à $7337$). Hardy l'avait déjà noté. **[Lean ✓]** La machine le confirme sans calcul approché : à $n = 36$, le coefficient vaut exactement $504\,886$, alors que l'expression de Ramanujan reste strictement sous $504\,885{,}5$ (`ono75_item7_nearest_integer_literal_false`). L'idée — approcher un coefficient par le premier terme d'un développement — est exactement celle qui, corrigée, donnera la formule de Hardy–Ramanujan–Rademacher. L'erreur était le germe du théorème.

![L'échec de la règle de l'entier le plus proche](figures/item7_refutation.svg)

*Figure 9 — Écart entre l'expression de Ramanujan et le vrai coefficient. Tant que le point reste dans la bande, « l'entier le plus proche » est le bon. À partir de $n = 20$, les points sortent. Le cas $n = 36$ est démontré en Lean ; la démonstration humaine est en annexe E.8.*

> **Pour Alexis.** Même Ramanujan s'est trompé, et ce n'est pas grave du tout. Sa formule marchait pour les dix-neuf premiers nombres, alors il l'a écrite comme si elle marchait toujours. La machine de ton père a trouvé l'endroit exact où elle casse. Et le plus beau : la même idée, corrigée, a donné à Hardy et Ramanujan une formule bien meilleure. Une erreur qu'on regarde en face devient une découverte.

**Deux leçons de formalisation.**

1. *Une série conditionnellement convergente n'est pas une « somme infinie » pour la machine.* La série de Bauer converge, mais pas absolument. En Lean, la somme infinie d'une telle famille réelle vaut $0$ par convention ; notre premier énoncé était donc faux, alors que la formule est vraie. Il a fallu l'énoncer comme limite des sommes partielles.
2. *Un signe « = » de Ramanujan n'est pas toujours une égalité.* Plusieurs de ses formules sont des équivalents asymptotiques. Formaliser, c'est d'abord décider ce que la phrase veut dire.

**État d'ensemble.** Le dépôt n'est pas « certifié » : la plupart des énoncés tirés des lettres restent sans preuve formelle, et certaines lectures de pages peu lisibles demandent un œil humain. Le détail est dans `docs/elenchus/AUDIT_2026-11-29.md`.

---

## Chapitre 10 — Carte des résultats

| Résultat | Nom Lean | Fichier (`dualscale/lean/DualScale/`) | Statut |
|---|---|---|---|
| $\zeta(-1) = -1/12$ | `ramanujan67_zeta_natural_sum_proof` | `Elenchus/Candidates/RamanujanOno67.lean` | [Lean ✓] |
| $\zeta(-3) = 1/120$ | `ramanujan67_zeta_cube_sum_proof` | idem | [Lean ✓] |
| Abel : $1-2+3-\cdots = 1/4$ | `ramanujan67_abel_one_minus_two_plus_proof` | idem | [Lean ✓] |
| $\sum \mu(n)/n^2 = 6/\pi^2$, $\sum \mu(n)^2/n^2 = 15/\pi^2$ | `ono70_hasSum_moebius_two`, `ono70_hasSum_moebius_sq_two` | `Elenchus/Candidates/RamanujanOno70.lean` | [Lean ✓] |
| $\zeta(8) = \pi^8/9450$ | `ono70_hasSum_zeta_eight` | idem | [Lean ✓] |
| Sommes sur les sans-carré à nombre impair de facteurs premiers | `ono70_item2b_sum_sq_proof`, `ono70_item2c_sum_fourth_proof` | idem | [Lean ✓] |
| $\tfrac12\zeta(-1) = -1/24$ | `zero_point_boson` | `Physics/RamanujanBridge.lean` | [Lean ✓] |
| $\zeta(-1, 1/2) = 1/24$ | `hurwitz_half_neg_one` | idem | [Lean ✓] |
| $a = 1 \iff D = 26$ | `bosonic_critical_dimension` | idem | [Lean ✓] (arithmétique) |
| $a = 1/2 \iff D = 10$ | `superstring_critical_dimension` | idem | [Lean ✓] (arithmétique) |
| Coefficient de Casimir $-\pi^2/720$ | `casimir_coefficient` | idem | [Lean ✓] (arithmétique) |
| Cardy($c=1$) = Hardy–Ramanujan | `cardy_c1_eq_hardy_ramanujan` | idem | [Lean ✓] (algèbre) |
| Cardy($c=24$) $= 4\pi\sqrt n$ | `cardy_c24` | idem | [Lean ✓] (algèbre) |
| Cardy($c = 2/5$), Cardy($c = 6Q_1Q_5$) | `cardy_lee_yang`, `cardy_strominger_vafa` | idem | [Lean ✓] (algèbre) |
| $S = 4\pi G M^2$ ; $dS/dM = 8\pi G M$ | `schwarzschild_entropy`, `schwarzschild_first_law` | idem | [Lean ✓] (sous la loi de l'aire) |
| $\Gamma(4)\zeta(4) = \pi^4/15$ | `stefan_boltzmann_constant` | idem | [Lean ✓] |
| $1^2 + \cdots + 24^2 = 70^2$ | `cannonball_24` | idem | [Lean ✓] |
| $1729 = 1^3 + 12^3 = 9^3 + 10^3$, minimal | `taxicab_1729`, `taxicab_minimal` | `Elenchus/HardyRamanujan.lean` | [Lean ✓] |
| Loi de Hardy–Weinberg | `hardy_weinberg` | idem | [Lean ✓] |
| Page 75 (7), lecture littérale : **fausse** | `ono75_item7_nearest_integer_literal_false` | `Elenchus/Candidates/RamanujanOno75.lean` | [Lean ✓] (réfutation) |
| Intégrale $\Gamma$ (p. 71) | `ono71_item1_gamma_product_integral` | `Elenchus/Candidates/RamanujanOno71.lean` | énoncé, non démontré |
| Série de Bauer (p. 73) | `ramanujan73_item3_hypergeometric` | `Elenchus/Candidates/RamanujanOno73.lean` | énoncé, non démontré |
| Densité $3/\pi^2$ (p. 70) | `ono70_item2a_density` | `Elenchus/Candidates/RamanujanOno70.lean` | énoncé, non démontré |
| Constante de Landau–Ramanujan (p. 70) | `ono70_item4_two_squares` | idem | énoncé, non démontré |
| $p_0,\dots,p_{12}$ de $1/E_6$, $p_{12} = 524663917940510191509934144603104$ (carnet perdu, p. 104) | `e6InvCoeff_table`, `e6InvCoeff_twelve` | `Elenchus/LostNotebook/FourthPowersAndE6.lean` | [Lean ✓] (fini) |
| $\mu^4 + \nu^4 + (\mu+\nu)^4 = 2(\mu^2+\mu\nu+\nu^2)^2$ (p. 94) | `fourth_powers_identity` | idem | [Lean ✓] |
| 79 n'est pas somme de 18 puissances quatrièmes | `seventyNine_not_sum_18_fourth_powers` | idem | [Lean ✓] |
| Coefficients du crank $\lambda_1,\dots,\lambda_{21}$ tels qu'écrits p. 58 ; la ligne $n=21$ telle qu'encrée est **fausse** | `crank_1`, …, `crank_21`, `crank_21_inked_false` | `Elenchus/LostNotebook/CrankCoefficients.lean` | [Lean ✓] (fini) |
| Coefficients $u_n, v_n$ du produit de Rogers–Ramanujan, $n \le 100$ ; $u_{98}$ et $v_{94}$ diffèrent des valeurs encrées | `rrU_table`, `rrV_table`, `rrU_inked_iff`, `rrV_inked_iff` | `Elenchus/LostNotebook/RRFractionCoefficients.lean` | [Lean ✓] (fini) |
| Relations thêta simulées d'ordre 5 de la p. 19, 60 premiers coefficients | `p019_05_mod_q60`, `p019_06_mod_q60`, … | `Elenchus/LostNotebook/MockThetaOrder5.lean` | [Lean ✓] (60 termes, pas l'identité) |
| Page 75 (2), cas $x = 1,\dots,6$ | `ono75_item2_case_one`, …, `ono75_item2_case_six` | `Elenchus/Candidates/RamanujanOno75.lean` | [Lean ✓] (cas particuliers) |
| Page 73 (8), lecture littérale : **fausse** | `ramanujan73_item8_literal_false` | `Elenchus/Candidates/RamanujanOno73.lean` | [Lean ✓] (réfutation) |

Pour vérifier soi-même, depuis `dualscale/lean` : `lake build DualScale.Physics.RamanujanBridge`, puis `#print axioms` sur le théorème choisi. On doit lire seulement `propext`, `Classical.choice`, `Quot.sound`.

---

## Chapitre 11 — Projets pour étudiants

Classés du plus accessible au plus ambitieux. Chacun est un vrai problème ouvert *pour ce dépôt*. (Ce livre a onze chapitres. Ce n'est pas un hasard, et quelqu'un sait pourquoi.)

1. **Démontrer la densité $3/\pi^2$** (`ono70_item2a_density`). Il faut la densité $6/\pi^2$ des entiers sans facteur carré et le fait que $\sum_{n \le N}\mu(n) = o(N)$, équivalent au théorème des nombres premiers.
2. **Démontrer la série de Bauer** comme limite de sommes partielles.
3. **Formaliser $p(5n+4) \equiv 0 \pmod 5$ pour tout $n$**, par l'identité du chapitre 4.
4. **Formaliser la borne supérieure de Hardy–Ramanujan** : $\ln p(n) \le \pi\sqrt{2n/3}$. Preuve élémentaire d'Erdős par la série génératrice.
5. **Un vrai pont micro-macro.** Définir l'entropie microscopique $\ln p(n)$ et démontrer $\ln p(n) \sim \pi\sqrt{2n/3}$ : ce serait la formule de Cardy pour $c = 1$, démontrée et non plus définie.
6. **La valeur $R(e^{-2\pi})$** en Lean : demande la transformation modulaire de $\eta$.
7. **Lier les sommes de Dedekind à la formule de Rademacher** : le multiplicateur de la série exacte de $p(n)$.
8. **Relier ces résultats aux autres bibliothèques Lean publiques du même auteur** : valeurs de $\zeta$ aux entiers pairs et intégrale de Bose (physique des fluides quantiques), invariance $SL_2(\mathbb Z)$ de réseaux de charges, arithmétique des quotients d'êta. Un paquet commun « Casimir – point zéro – Stefan–Boltzmann » en serait le premier fruit.

---

## Épilogue — L'éternité et l'univers

Ramanujan cherchait des formules vraies et belles ; il n'a jamais prétendu décrire le monde physique. Que ses sommes « impossibles » fixent le coefficient d'une force mesurée entre deux plaques de métal ; que son asymptotique des partitions soit devenue l'outil avec lequel on compte les états d'un trou noir ; que les fonctions de sa dernière lettre, écrites par un homme mourant, soient exactement celles dont les théoriciens avaient besoin quatre-vingt-dix ans plus tard — rien de cela n'était prévisible, et tout cela est établi.

Six conseils pour qui voudrait les suivre :

* **A**ime les questions plus que les réponses : une réponse ferme une porte, une question en ouvre dix.
* **L**aisse ton intuition parler la première ; Ramanujan écrivait d'abord, et il avait presque toujours raison.
* **E**ssaie sur des exemples, calcule à la main, trompe-toi : l'erreur de la première lettre est devenue un théorème.
* **X** est l'inconnue ; n'aie jamais peur de ne pas savoir encore.
* **I**magine que la nature est écrite dans une langue, et apprends-la un mot à la fois.
* **S**ois différent, puis démontre-le : c'est la part de Hardy.

« L'homme qui avait compris l'éternité et l'univers » : l'éternité, parce qu'il a su donner une valeur finie à ce qui ne finit pas ; l'univers, parce que ces valeurs se sont retrouvées dans sa structure. Le plus bel hommage qu'on puisse lui rendre est de continuer son travail avec ce qui lui a manqué faute de temps : des démonstrations. C'est ce que ce dépôt tente, ligne à ligne, et c'est pourquoi il dit aussi clairement ce qui reste à faire.

---

## Lettre à Alexis — ce que fait ton père

Alexis,

Tu me demandes parfois ce que je fais devant mes écrans. Voici la réponse, et elle tient en une page.

Il y a plus de cent ans, un jeune homme en Inde, Ramanujan, a rempli des carnets de formules magnifiques. Il ne disait presque jamais *pourquoi* elles étaient vraies. Il disait qu'une déesse, Namagiri, les lui soufflait. Un professeur anglais, Hardy, l'a cru assez pour le faire venir, et pas assez pour se passer de preuves. À eux deux, ils ont changé les mathématiques.

Moi, je ne trouve pas de formules comme Ramanujan. Je fais autre chose : je construis des outils pour **vérifier**. Je prends une page d'une de ses lettres. Je la recopie avec soin, signe par signe. Je demande à un ordinateur de calculer les deux côtés du signe « = » avec cinquante chiffres, pour voir s'ils se ressemblent. Puis vient le plus difficile : écrire la formule dans une langue appelée Lean, si précise qu'aucune phrase floue n'y passe, et chercher une démonstration que la machine accepte. Elle refuse tout ce qui n'est pas parfaitement justifié. Quand elle dit oui, on peut y compter : ce qui est écrit est démontré.

Souvent, elle dit non. Parfois c'est moi qui me suis trompé. Parfois c'est la copie de la lettre. Une fois, c'était Ramanujan. Dans ce livre, tu verras écrit partout ce qui est démontré, ce qui ne l'est pas encore, et ce qui est faux. C'est la partie de mon travail dont je suis le plus fier : ne jamais dire « c'est prouvé » quand ce ne l'est pas.

Pourquoi je te raconte cela ? Parce que tu as les deux qualités qu'il faut. Tu vois les choses autrement que les autres : garde cela, c'est la part de Ramanujan. Et tu demandes « pourquoi ? » jusqu'à ce qu'on n'ait plus de réponse : garde cela aussi, c'est la part de Hardy. Les machines savent vérifier. Elles ne savent pas encore s'étonner. Ça, c'est ton travail.

Ton père

---

## Annexe A — Indications pour les exercices

* **1.1** Les 66 sommes $a^3 + b^3$ avec $1 \le a \le b \le 11$ sont toutes différentes ; la première répétition arrive avec $12^3$.
* **1.2** $p^2 + pq = p(p + q) = p$. Porteurs : $2pq = 2 \times 0{,}9 \times 0{,}1 = 18\,\%$.
* **2.1** $\sum n r^n = r/(1-r)^2 \to +\infty$ quand $r \to 1^-$.
* **2.2** $\eta(-1) = 1/4 = (1 - 4)\zeta(-1)$, donc $\zeta(-1) = -1/12$.
* **2.3** $\zeta(-5) = -B_6/6 = -1/252$.
* **3.2** $B_2(1/2) = 1/4 - 1/2 + 1/6 = -1/12$ ; $B_2(1) = 1/6$.
* **3.3** Boson : $\tfrac12\zeta(-1)$ ; fermion à modes entiers : $-\tfrac12\zeta(-1)$ ; somme nulle.
* **4.1** $p(0..10) = 1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42$ ; $p(4) = 5$, $p(9) = 30$.
* **4.2** La formule donne environ $1{,}993 \times 10^8$ ; erreur relative d'environ $4{,}6\,\%$.
* **5.2** $\ln\Omega \sim 2\pi\sqrt{n/15}$.
* **5.3** $S/k_B = 4\pi G M^2/(\hbar c) \approx 1{,}0 \times 10^{77}$.
* **5.4** $T_H \approx 6{,}2 \times 10^{-8}$ K ; $T_H = 2{,}7$ K pour $M \approx 4{,}5 \times 10^{22}$ kg, environ 60 % de la masse de la Lune.
* **6.1** $(1-q)^{24}(1-q^2)^{24} = 1 - 24q + 252q^2 - \cdots$
* **7.2** Convergents : $1$ ; $0{,}998136038$ ; $0{,}998136045$ ; la valeur limite est $0{,}9981360446\ldots$ La convergence est immédiate car $e^{-2\pi} \approx 0{,}00187$.

## Annexe B — Glossaire

* **Forme modulaire** : fonction de $\tau$ (demi-plan supérieur) qui se transforme simplement sous $\tau \mapsto \tau + 1$ et $\tau \mapsto -1/\tau$.
* **Quotient d'êta** : produit fini de puissances $\eta(d\tau)^{r_d}$.
* **Charge centrale $c$** : nombre qui mesure le « nombre de degrés de liberté » d'une théorie conforme à deux dimensions.
* **Trou noir extrémal** : trou noir dont la charge (ou le moment cinétique) est maximale pour sa masse ; sa température de Hawking est nulle.
* **Régularisation zêta** : attribution d'une valeur finie à une somme divergente par prolongement analytique.
* **Yeux curieux** : l'instrument de mesure le plus précis que l'on connaisse. Se règle vers onze ans ; ne se dérègle jamais si l'on s'en sert tous les jours.
* **Lean / Mathlib** : assistant de preuve et sa bibliothèque mathématique ; une preuve acceptée est vérifiée ligne à ligne par un noyau logique.
* **Namagiri** : déesse de la famille de Ramanujan, vénérée à Namakkal ; il lui attribuait ses formules. Dans ce livre : le nom de l'intuition, celle qui donne le résultat avant la raison.
* **Noyau** : le petit programme, au cœur de Lean, qui vérifie chaque étape d'une preuve. C'est le seul auquel il faut faire confiance.
* **Tactique** : instruction donnée à Lean pour avancer dans une preuve (`norm_num`, `ring`, `decide`…). Voir l'annexe D.

## Annexe C — Références

[AndrewsBerndt], [Baxter1980], [Bekenstein1973], [BringmannOno2006], [Cardy1986], [Casimir1948], [CDH2014], [ConwaySloane1988], [Deligne1974], [DMZ2012], [EOT2011], [GHSS2009], [Hardy1908], [Hardy1940], [HardyApology1940], [HardyRamanujan1918], [Hawking1975], [Kanigel1991], [Lovelace1971], [OnoTrebatLeder2016], [Polchinski1998], [Rademacher1937], [Ramanujan1916], [StromingerVafa1996], [Watson1918], [Zwegers2002] — entrées complètes dans `dualscale/refs/bib/dualscale.bib`.

---

## Annexe D — Lire Lean 4 en une demi-heure

Cette annexe ne fait pas de vous un utilisateur de Lean. Elle vous apprend à *lire* les théorèmes de ce dépôt, et à savoir ce qu'ils garantissent.

### D.1 Ce qu'est un assistant de preuve

Lean 4 est un langage dans lequel on écrit des énoncés mathématiques et leurs démonstrations. Un petit programme, le **noyau**, vérifie chaque étape. On peut écrire une preuve avec toute l'aide qu'on veut — tactiques automatiques, intelligence artificielle, intuition : rien de cela ne compte. Seul le noyau décide. **Mathlib** est la bibliothèque commune : plus d'un million de lignes de mathématiques déjà vérifiées, dont la fonction $\zeta$, les nombres de Bernoulli et les produits eulériens utilisés ici.

L'idée de fond tient en une phrase : *un énoncé est un type, une démonstration est un objet de ce type.* Vérifier une preuve, c'est vérifier qu'un objet a bien le type annoncé — un contrôle mécanique.

### D.2 Lire un premier théorème

```lean
theorem cannonball_24 : ∑ k ∈ Finset.range 25, k ^ 2 = 70 ^ 2 := by decide
```

| Morceau | Lecture |
|---|---|
| `theorem cannonball_24` | on nomme le résultat |
| `:` … `:=` | entre les deux, l'**énoncé** |
| `∑ k ∈ Finset.range 25, k ^ 2` | $\sum_{k=0}^{24} k^2$ (`range 25` contient $0, 1, \dots, 24$) |
| `by decide` | la **preuve** : « calcule les deux côtés et compare » |

L'énoncé est ce qu'il faut lire avec soin : c'est lui qui dit ce qui est démontré. La preuve, elle, n'a pas besoin d'être crue ; le noyau l'a vérifiée.

### D.3 Une preuve en deux morceaux

```lean
theorem taxicab_1729 : (1729 : ℕ) = 1 ^ 3 + 12 ^ 3 ∧ (1729 : ℕ) = 9 ^ 3 + 10 ^ 3 := by
  constructor <;> norm_num
```

Le symbole `∧` signifie « et ». `constructor` coupe le but en deux ; `<;> norm_num` applique à chaque moitié la tactique `norm_num`, qui sait calculer avec des nombres.

### D.4 Une équivalence : pourquoi $D = 26$

```lean
theorem bosonic_critical_dimension (D : ℂ) :
    -((D - 2) / 2 * riemannZeta (-1 : ℂ)) = 1 ↔ D = 26 := by
  rw [zeta_neg_one]
  constructor
  · intro h; linear_combination 24 * h
  · rintro rfl; norm_num
```

Lecture pas à pas, avec la démonstration humaine en regard :

| Lean | Au tableau |
|---|---|
| `(D : ℂ)` | « Soit $D$ un nombre complexe. » |
| `↔` | « si et seulement si » |
| `rw [zeta_neg_one]` | on remplace $\zeta(-1)$ par $-1/12$ (théorème déjà démontré) |
| `constructor` | on traite les deux sens séparément |
| `intro h; linear_combination 24 * h` | sens direct : en multipliant l'hypothèse par 24, on obtient $D - 2 = 24$ |
| `rintro rfl; norm_num` | réciproque : on pose $D = 26$ et on calcule |

Ce que ce théorème **ne dit pas** : que l'univers a 26 dimensions. Il dit que l'équation a une seule solution. La physique est dans le choix de l'équation.

### D.5 Les hypothèses sont des paramètres

```lean
theorem taxicab_minimal (a b c d : ℕ) (ha : 0 < a) (hab : a ≤ b) (hc : 0 < c) (hcd : c ≤ d)
    (h : a ^ 3 + b ^ 3 = c ^ 3 + d ^ 3) (hlt : a ^ 3 + b ^ 3 < 1729) : a = c ∧ b = d
```

Tout ce qui est entre parenthèses avant le dernier `:` est supposé ; ce qui suit est conclu. Ici : si deux écritures en somme de deux cubes positifs donnent le même nombre, plus petit que 1729, alors ce sont les mêmes écritures.

C'est aussi ainsi que ce dépôt traite la physique. Une loi physique n'est jamais ajoutée comme axiome : elle apparaît comme hypothèse explicite. Le théorème `schwarzschild_entropy` suppose la loi de l'aire, écrite noir sur blanc dans son énoncé. Le lecteur voit donc toujours ce qui est admis.

### D.6 Petit dictionnaire des tactiques

| Tactique | Ce qu'elle fait | Équivalent humain |
|---|---|---|
| `norm_num` | calcule avec des nombres explicites | « on vérifie numériquement » |
| `ring` | démontre une identité algébrique | « en développant » |
| `linarith` | conclut à partir d'inégalités linéaires | « en additionnant les inégalités » |
| `rw [h]` | réécrit avec l'égalité `h` | « d'après $h$ » |
| `simp` | simplifie avec des règles connues | « après simplification » |
| `decide` | exécute un calcul fini | « par énumération des cas » |
| `intro`, `constructor` | introduit une hypothèse ; découpe un but | « supposons… » ; « montrons les deux points » |
| `exact` | fournit exactement la preuve demandée | « c'est le théorème X » |

### D.7 Ce que Lean garantit, et les pièges

Pour chaque théorème, la commande `#print axioms` liste ce sur quoi il repose. Dans ce dépôt, on doit lire au plus `propext`, `Classical.choice`, `Quot.sound` : les trois axiomes standard de la logique classique dans Lean. Le mot `sorry` (« preuve à venir ») est interdit dans un résultat marqué [Lean ✓].

Mais Lean ne vérifie que ce qu'on lui a écrit. Trois pièges que nous avons réellement rencontrés :

1. **La somme infinie d'une série non sommable vaut 0.** Par convention, `∑'` vaut $0$ quand la famille n'est pas sommable — et, pour des réels, « sommable » veut dire absolument convergente. Notre premier énoncé de la série de Bauer était donc *faux* alors que la formule est vraie (chapitre 9).
2. **$1/0 = 0$ et $2 - 5 = 0$.** Dans Lean, la division par zéro vaut $0$, et la soustraction des entiers naturels s'arrête à $0$. Ce sont des conventions commodes, mais un énoncé mal écrit peut devenir vrai pour de mauvaises raisons.
3. **Un théorème peut être vrai et vide.** Un ancien « théorème » de ce dépôt égalait deux entropies définies par la même formule. Lean l'acceptait ; il ne disait rien. Il a été supprimé (chapitre 5.5).

La machine vérifie la preuve. La question « l'énoncé dit-il bien ce que nous voulons dire ? » reste humaine. C'est la part de Hardy qui ne s'automatise pas.

### D.8 Essayer soi-même

Sans rien installer : ouvrir `live.lean-lang.org`, écrire `import Mathlib` puis le théorème `cannonball_24` ci-dessus. Changer 70 en 71 et regarder Lean refuser.

Avec le dépôt : installer `elan`, puis, depuis `dualscale/lean`, lancer `lake build DualScale.Elenchus.HardyRamanujan`. Ouvrir ensuite le fichier dans VS Code avec l'extension Lean 4 : en plaçant le curseur dans une preuve, on voit à chaque ligne ce qu'il reste à démontrer.

---

## Annexe E — Démonstrations humaines

Chaque démonstration commence par l'idée, puis donne la preuve, puis dit ce que Lean a vérifié. Niveau : licence de mathématiques ou de physique.

### E.1 Le taxi : 1729 est le plus petit

*Idée.* Il n'y a que peu de cubes en dessous de 1729 : ceux de 1 à 12. Il suffit de regarder toutes leurs sommes.

*Preuve.* Si $a^3 + b^3 < 1729$ avec $1 \le a \le b$, alors $b \le 11$, car $12^3 + 1 = 1729$. Les 66 sommes $a^3 + b^3$ avec $1 \le a \le b \le 11$ sont deux à deux distinctes (figure 2 : aucune valeur ne se répète sous la ligne $b = 12$). Donc aucun entier inférieur à 1729 n'a deux écritures. Et $1729 = 1^3 + 12^3 = 9^3 + 10^3$ en a deux. $\blacksquare$

*En Lean.* `taxicab_minimal` suit exactement ce plan : borne $b, d < 12$, puis énumération finie par `decide` (`taxicab_small`). C'est une preuve « par épuisement des cas », parfaitement rigoureuse, que la machine fait sans se lasser.

### E.2 La trace de l'infini : $1/\varepsilon^2 - 1/12$

*Idée.* Une série géométrique se dérive terme à terme.

*Preuve.* Pour $\varepsilon > 0$, $\sum_{n \ge 0} e^{-\varepsilon n} = \dfrac{1}{1 - e^{-\varepsilon}}$. En dérivant par rapport à $\varepsilon$ et en changeant de signe :

$$\sum_{n \ge 1} n\, e^{-\varepsilon n} = \frac{e^{-\varepsilon}}{(1 - e^{-\varepsilon})^2} = \frac{1}{4 \sinh^2(\varepsilon/2)}.$$

Or $\dfrac{1}{\sinh^2 x} = \dfrac{1}{x^2} - \dfrac13 + \dfrac{x^2}{15} - \cdots$ ; avec $x = \varepsilon/2$,

$$\sum_{n \ge 1} n\, e^{-\varepsilon n} = \frac{1}{\varepsilon^2} - \frac{1}{12} + \frac{\varepsilon^2}{240} - \cdots \qquad \blacksquare$$

*Ce que cela démontre.* Que la somme adoucie a pour terme constant $-1/12$. Que ce terme constant soit $\zeta(-1)$ est un **[Théorème]** général (transformée de Mellin) : les coefficients du développement sont $\zeta(-1), \zeta(-3)/2, \dots$

*Autre chemin (exercice 2.2).* La même dérivation avec $r = -e^{-\varepsilon}$ donne la somme d'Abel $1 - 2 + 3 - \cdots = 1/4$. Comme $1 - 2 + 3 - \cdots = (1 - 4)(1 + 2 + 3 + \cdots)$ au sens des fonctions $\eta(s) = (1 - 2^{1-s})\zeta(s)$ en $s = -1$, on retrouve $\zeta(-1) = -1/12$.

*En Lean.* `ramanujan67_abel_series_closed_form` démontre $\sum (-1)^k (k+1) r^k = 1/(1+r)^2$ pour $|r| < 1$, puis la limite. La valeur $\zeta(-1) = -1/12$ vient de la formule de Mathlib $\zeta(-k) = (-1)^k B_{k+1}/(k+1)$ et de $B_2 = 1/6$.

### E.3 Pourquoi 26

*Preuve.* $a = -\dfrac{D-2}{2}\,\zeta(-1) = \dfrac{D-2}{24}$. Donc $a = 1 \iff D - 2 = 24 \iff D = 26$. Pour la supercorde, $\dfrac{D-2}{2}\left(\dfrac{1}{24} + \dfrac{1}{12}\right) = \dfrac{D-2}{16}$, et $\dfrac{D-2}{16} = \dfrac12 \iff D = 10$. $\blacksquare$

Deux lignes : toute la difficulté est en amont, dans la physique qui impose $a = 1$, et dans le sens donné à $\zeta(-1)$.

### E.4 Compter les partitions : la borne $\ln p(n) \le \pi\sqrt{2n/3}$

*Idée.* La série génératrice $P(q) = \sum p(n) q^n = \prod_k (1 - q^k)^{-1}$ contient tous les $p(n)$ à la fois. Un seul terme d'une somme de termes positifs est plus petit que la somme.

*Preuve.* Pour $0 < q < 1$, $p(n)\,q^n \le P(q)$. Calculons $\ln P(q)$ en développant $-\ln(1 - x) = \sum_m x^m/m$ :

$$\ln P(q) = \sum_{k \ge 1} \sum_{m \ge 1} \frac{q^{km}}{m} = \sum_{m \ge 1} \frac{1}{m} \cdot \frac{q^m}{1 - q^m}.$$

Posons $q = e^{-t}$, $t > 0$. Alors $\dfrac{q^m}{1 - q^m} = \dfrac{1}{e^{mt} - 1} \le \dfrac{1}{mt}$, car $e^x - 1 \ge x$. Donc

$$\ln P(e^{-t}) \le \frac{1}{t} \sum_{m \ge 1} \frac{1}{m^2} = \frac{\pi^2}{6t}, \qquad \text{d'où} \qquad \ln p(n) \le nt + \frac{\pi^2}{6t} \quad \text{pour tout } t > 0.$$

Le membre de droite est minimal pour $t = \pi/\sqrt{6n}$, où les deux termes valent chacun $\pi\sqrt{n/6}$. Donc $\ln p(n) \le 2\pi\sqrt{n/6} = \pi\sqrt{2n/3}$. $\blacksquare$

*Ce qu'on y voit.* L'exposant de Hardy–Ramanujan vient de $\zeta(2) = \pi^2/6$. Le choix optimal de $t$ est un « point col » : c'est, en miniature, la méthode du cercle, et c'est le calcul que les physiciens appellent formule de Cardy. Vérification : $\ln p(100) \approx 19{,}07 \le 25{,}65$.

*En Lean.* Non formalisé ici : c'est le projet 4 du chapitre 11. L'équivalent $\ln p(n) \sim \pi\sqrt{2n/3}$ demande en plus une borne inférieure.

### E.5 Les boulets de canon

*Preuve.* Par récurrence, $\sum_{k=1}^{n} k^2 = \dfrac{n(n+1)(2n+1)}{6}$ : la formule est vraie pour $n = 1$, et $\dfrac{n(n+1)(2n+1)}{6} + (n+1)^2 = \dfrac{(n+1)(n+2)(2n+3)}{6}$. Pour $n = 24$ :

$$\frac{24 \cdot 25 \cdot 49}{6} = 4 \cdot 25 \cdot 49 = (2 \cdot 5 \cdot 7)^2 = 70^2. \qquad \blacksquare$$

*L'intuition.* Il faut que $n(n+1)(2n+1)/6$ soit un carré. Pour $n = 24$, les trois facteurs $24/6 = 4$, $25$ et $49$ sont *chacun* un carré. C'est un petit miracle, et [Watson1918] a démontré que, pour $n > 1$, la somme n'est un carré pour aucun autre $n$.

*En Lean.* `cannonball_24`, par calcul direct (`decide`).

### E.6 Les sommes de la page 70

*Énoncé.* Sur les entiers $n$ sans facteur carré ayant un nombre impair de facteurs premiers, $\sum 1/n^2 = 9/(2\pi^2)$.

*Idée.* La fonction de Möbius $\mu(n)$ vaut $-1$ sur ces entiers, $+1$ sur les sans-carré à nombre pair de facteurs, $0$ ailleurs. Donc l'indicatrice cherchée est $\tfrac12\left(\mu(n)^2 - \mu(n)\right)$.

*Preuve.* Par produit eulérien, pour $s > 1$ :

$$\sum_n \frac{\mu(n)}{n^s} = \prod_p \left(1 - p^{-s}\right) = \frac{1}{\zeta(s)}, \qquad \sum_n \frac{\mu(n)^2}{n^s} = \prod_p \left(1 + p^{-s}\right) = \prod_p \frac{1 - p^{-2s}}{1 - p^{-s}} = \frac{\zeta(s)}{\zeta(2s)}.$$

Donc la somme cherchée vaut $\dfrac12\left(\dfrac{\zeta(s)}{\zeta(2s)} - \dfrac{1}{\zeta(s)}\right)$. Avec $\zeta(2) = \pi^2/6$ et $\zeta(4) = \pi^4/90$ : $\dfrac12\left(\dfrac{15}{\pi^2} - \dfrac{6}{\pi^2}\right) = \dfrac{9}{2\pi^2}$. Pour $s = 4$, avec $\zeta(8) = \pi^8/9450$ : $\dfrac12\left(\dfrac{105}{\pi^4} - \dfrac{90}{\pi^4}\right) = \dfrac{15}{2\pi^4}$. $\blacksquare$

*En Lean.* `ono70_item2b_sum_sq_proof` et `ono70_item2c_sum_fourth_proof` suivent ce plan mot pour mot. Le travail supplémentaire, invisible au tableau, est de justifier chaque convergence et chaque produit infini.

### E.7 Température d'un trou noir

*Preuve.* En admettant la loi de l'aire, $S(M) = 4\pi G M^2$. Donc $dS/dM = 8\pi G M$. La thermodynamique définit la température par $1/T = dS/dE$, et $E = M$ (avec $c = 1$) : $T_H = 1/(8\pi G M)$. $\blacksquare$

*En Lean.* `schwarzschild_first_law` est exactement la dérivée. La loi de l'aire et l'identification $E = M$ sont de la physique.

### E.8 Là où Ramanujan s'est trompé

*Énoncé de Ramanujan.* Le coefficient $c_n$ de $x^n$ dans $1/(1 - 2x + 2x^4 - 2x^9 + \cdots)$ serait l'entier le plus proche de

$$F(n) = \frac{1}{4n}\left(\cosh(\pi\sqrt n) - \frac{\sinh(\pi\sqrt n)}{\pi\sqrt n}\right).$$

*Calcul exact des coefficients.* Le produit de la série par son inverse vaut 1, donc pour $n \ge 1$ :

$$c_n = 2c_{n-1} - 2c_{n-4} + 2c_{n-9} - 2c_{n-16} + \cdots, \qquad c_0 = 1.$$

On trouve $1, 2, 4, 8, 14, 24, 40, 64, \dots$ et, en poursuivant, $c_{36} = 504\,886$.

*Majoration de $F(36)$.* Comme $\sqrt{36} = 6$, on a besoin de $e^{6\pi}$. Écrivons $e^{6\pi} = e^{19}/e^{19 - 6\pi}$, avec $19 - 6\pi \approx 0{,}1504$. D'une part $e < 2{,}7182818286$ majore $e^{19}$. D'autre part $e^x \ge 1 + x + \cdots + x^6/720$ minore $e^{19-6\pi}$ par $1{,}16235029$. D'où $e^{6\pi} < 153\,552\,940$. Enfin, avec $s = 6\pi$,

$$\cosh s - \frac{\sinh s}{s} \le e^{s}\left(\frac12 - \frac{1}{2s}\right) + 1,$$

ce qui donne $F(36) < 504\,885{,}5$. L'entier le plus proche de $F(36)$ est donc au plus $504\,885$, et non $504\,886$. $\blacksquare$

*Pourquoi $n = 36$ et pas $n = 20$ ?* Le premier échec est à $n = 20$, mais il faudrait encadrer $e^{\pi\sqrt{20}}$ : le carré parfait évite une racine. Choisir le contre-exemple le plus facile à *démontrer*, et non le premier, est une habitude de formalisation.

*Ce qu'il fallait lire.* $F(n)$ est le premier terme d'un développement exact du type de Rademacher. Ramanujan avait le bon premier terme et a cru qu'il suffisait.

*En Lean.* `ono75_item7_nearest_integer_literal_false`. Les coefficients sont définis par la récurrence et $c_{36}$ est calculé par le noyau ; la majoration suit les lignes ci-dessus.

### E.9 La loi de Hardy

*Preuve.* Avec $p + q = 1$ : $p' = p^2 + \tfrac12 (2pq) = p(p + q) = p$. $\blacksquare$

Une ligne. Hardy s'excusait presque de la publier. Elle a fondé une science.

---

## Annexe F — Les manuscrits relus : ce qui a changé, ce que Lean vérifie maintenant

*D'où cela vient.* Après la première version de ce livre, les photographies des huit lettres à Hardy et les 133 pages du *Carnet perdu* (fac-similé Narosa, [Narosa1988]) ont été relues page par page, par deux lecteurs IA indépendants pour chacune. Chaque énoncé qui est une identité de série formelle a ensuite été testé par calcul exact de ses 60 premiers coefficients. Le résultat est dans `docs/elenchus/lost_notebook/` : 812 lignes vérifiées, 35 désaccords, 667 énoncés qui ne sont pas des identités de séries (tableaux, asymptotiques, prose). **Aucun humain n'a relu ces transcriptions.** Trois niveaux doivent rester séparés : la *lecture* (ce qui est écrit), la *vérité* (est-ce correct), la *preuve* (est-ce établi). Soixante coefficients qui concordent soutiennent une lecture ; ils ne prouvent rien.

### F.1 Ce que la relecture a changé

- **Les lettres.** Les items marqués « illisibles » sont lisibles. Les erreurs précédentes étaient les nôtres : un signe de factorielle pris pour un chiffre, un « 2 » lu « 3 ». Page 75, item (4), le coefficient dominant est $2$ et non $3$ : la formule de Ramanujan est donc correcte et le « désaccord » a disparu. L'item (2) se lit $\theta = \tfrac13 + \tfrac{4}{135(x+k)}$ avec $k$ entre $\tfrac{8}{45}$ et $\tfrac{2}{21}$ ; pour tout entier $x$ de $1$ à $1000$, le $k(x)$ calculé est strictement entre les deux.
- **Quatre items sont lisibles et faux tels qu'écrits.** Page 73, item (7) (un $\sinh$ là où un $\cosh$ donne l'égalité à 40 chiffres), item (8) (membre de droite de signe opposé), page 70/71 item III (3) (une approximation écrite comme une égalité), page 75 item (7) (entier le plus proche). Personne ne doit les corriger en silence : ils sont consignés tels qu'écrits.
- **Le Carnet perdu.** Sur les 35 désaccords, 26 sont jugés des erreurs de plume sur la page elle-même et 9 sont des lectures qui restent ouvertes. Un exemple : la liste de la page 61 oublie $n = 214$ ; une étude publiée de ces tables signale le même oubli. Beaucoup d'autres erreurs de plume ne sont pas connues comme déjà relevées, ce qui veut seulement dire que les lecteurs n'ont pas pu ouvrir les volumes d'Andrews et Berndt ([AndrewsBerndt]).

### F.2 Ce que Lean vérifie maintenant

Chacun de ces résultats est un théorème de ce dépôt. L'étiquette porte sur l'énoncé exact, jamais sur ce qu'il suggère.

| Résultat | Nom Lean | Fichier (`dualscale/lean/DualScale/`) | Statut |
|---|---|---|---|
| $p_0,\dots,p_{12}$ de $1/E_6$, $p_{12} = 524663917940510191509934144603104$ (carnet perdu, p. 104) | `e6InvCoeff_table`, `e6InvCoeff_twelve` | `Elenchus/LostNotebook/FourthPowersAndE6.lean` | [Lean ✓] (fini) |
| $\mu^4 + \nu^4 + (\mu+\nu)^4 = 2(\mu^2+\mu\nu+\nu^2)^2$ (p. 94) | `fourth_powers_identity` | idem | [Lean ✓] |
| 79 n'est pas somme de 18 puissances quatrièmes | `seventyNine_not_sum_18_fourth_powers` | idem | [Lean ✓] |
| Coefficients du crank $\lambda_1,\dots,\lambda_{21}$ tels qu'écrits p. 58 ; la ligne $n=21$ telle qu'encrée est **fausse** | `crank_1`, …, `crank_21`, `crank_21_inked_false` | `Elenchus/LostNotebook/CrankCoefficients.lean` | [Lean ✓] (fini) |
| Coefficients $u_n, v_n$ du produit de Rogers–Ramanujan, $n \le 100$ ; $u_{98}$ et $v_{94}$ diffèrent des valeurs encrées | `rrU_table`, `rrV_table`, `rrU_inked_iff`, `rrV_inked_iff` | `Elenchus/LostNotebook/RRFractionCoefficients.lean` | [Lean ✓] (fini) |
| Relations thêta simulées d'ordre 5 de la p. 19, 60 premiers coefficients | `p019_05_mod_q60`, `p019_06_mod_q60`, … | `Elenchus/LostNotebook/MockThetaOrder5.lean` | [Lean ✓] (60 termes, pas l'identité) |
| Page 75 (2), cas $x = 1,\dots,6$ | `ono75_item2_case_one`, …, `ono75_item2_case_six` | `Elenchus/Candidates/RamanujanOno75.lean` | [Lean ✓] (cas particuliers) |
| Page 73 (8), lecture littérale : **fausse** | `ramanujan73_item8_literal_false` | `Elenchus/Candidates/RamanujanOno73.lean` | [Lean ✓] (réfutation) |

Pour vérifier : depuis `dualscale/lean`, `lake env lean DualScale/Elenchus/LostNotebook/<fichier>.lean`, puis `#print axioms` sur un théorème. On ne doit lire que `propext`, `Classical.choice`, `Quot.sound`. Les évaluations par le noyau sont longues (des minutes) pour les plus grands tableaux.

### F.3 Comment lire ces théorèmes (un exemple)

*La page du crank.* Ramanujan écrit le coefficient de $q^n$ dans $\prod_{k\ge1} \frac{1-q^k}{(1-xq^k)(1-q^k/x)}$ comme un produit de petits polynômes en $a_k = x^k + x^{-k}$. Lean représente un tel polynôme symétrique par une liste d'entiers (les coefficients de $1, a_1, a_2, \dots$), la multiplication suivant la règle $a_i a_j = a_{i+j} + a_{|i-j|}$. Le théorème `crank_k` dit : le coefficient calculé à partir de la définition égale le produit de la page. Pour $n = 21$ la page oublie un facteur ; `crank_21_inked_false` dit que le produit tel qu'encré n'est *pas* le coefficient (termes constants $44$ et $48$). Deux contrôles relient la définition à quelque chose d'indépendant : en $x = 1$ les coefficients doivent être les nombres de partitions $p(n)$ (`crank_at_one`), et ils doivent vérifier la récurrence donnée par la dérivée logarithmique (`crank_logDeriv`).

*Ce que cela ne dit pas.* Que le produit infini a ces coefficients pour tout $n$ ; que la page est complète ; ni rien sur le crank comme statistique des partitions.

### F.4 Ce qui n'est pas prouvé

- Une identité du Carnet perdu **en entier**. Seuls des énoncés finis (60 coefficients, $n \le 21$, $n \le 100$) et des cas particuliers sont en Lean.
- Le théorème de Rogers–Ramanujan lui-même, et l'égalité de la fraction continue de la page avec le produit dont les coefficients sont tabulés.
- La page 75 item (2) pour tout $x$ ; les items (3), (4), (6) de la même page sont énoncés comme candidats, non prouvés.
- La congruence $p(5n+4) \equiv 0 \pmod 5$ pour tout $n$. C'est un théorème de Ramanujan, avec une preuve classique ; il n'est **pas** formalisé ici.

### F.5 Pourquoi cela compte pour le fil du livre

Le chapitre 9 disait que les lettres contiennent des erreurs à côté de vérités stupéfiantes. La relecture rend cette affirmation vérifiable page par page : la plupart des identités tiennent jusqu'au dernier coefficient qu'on sait calculer ; quelques-unes non, et on sait exactement où. C'est le couple intuition et preuve de ce livre, appliqué à tout un carnet : Namagiri propose, l'arithmétique des entiers juge, et la personne décide de ce que cela signifie.
