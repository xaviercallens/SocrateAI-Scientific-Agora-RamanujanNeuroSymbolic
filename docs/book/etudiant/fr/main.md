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

![Temple d'Anjaneyar, Namakkal](../images/img06_namakkal_anjaneyar.jpg)

*Figure 1 — Le temple d'Anjaneyar à Namakkal, la ville de la déesse Namagiri (c'est le sanctuaire d'Anjaneyar, pas celui de Namagiri). Crédit : LakshanaRamasamy, CC0, via Wikimedia Commons.*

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
| **[Calculé]** | Nombre calculé pour ce livre, en entiers exacts ou à précision indiquée, par un script de ce dépôt. Un calcul fini est un indice, jamais une preuve. |
| **[Interprétation]** | Lecture ou schéma proposé par l'auteur, étiqueté comme tel ; ce n'est ni un résultat ni une preuve. |
| **[Établi]**, **[Plausible]**, **[Spéculation]** | Dans l'interlude sur le cerveau : résultat de la littérature scientifique avec ses limites ; raison de s'y attendre sans plus ; piste attrayante fondée sur une analogie. |
| **[Ouvert]** | Dans le dernier interlude : question précise dont la réponse n'est pas établie dans ce dépôt. |

Les références entre crochets, comme [HardyRamanujan1918], renvoient à `dualscale/refs/bib/dualscale.bib`.

Une règle de lecture : **une étiquette [Lean ✓] porte sur l'énoncé mathématique exact, jamais sur l'interprétation physique qui l'entoure.** Lean certifie que $\zeta(-1) = -1/12$ ; il ne certifie pas que la nature régularise ses sommes de cette façon.

**Trois façons de lire.** Chaque idée est présentée trois fois, comme Ramanujan, Hardy et la machine l'auraient fait :

1. *l'intuition* — un schéma, un exemple, un calcul qu'on fait à la main ;
2. *la démonstration humaine* — celle qu'un étudiant de licence ou de master peut écrire au tableau (annexe E) ;
3. *la démonstration en Lean 4* — celle qu'une machine vérifie pas à pas (annexe D, qui apprend à la lire).

![De la lettre au théorème](figures/pipeline.svg)

*Figure 2 — Le chemin que suit chaque formule de ce livre. La plupart des formules des lettres s'arrêtent encore à l'avant-dernière case : énoncées, testées, pas encore démontrées ici.*

**Une chasse au trésor.** Après le chapitre 11, trois interludes changent de ton sans changer de règles : *La chasse au trésor du carnet perdu* raconte ce que l'expédition a trouvé, et ce qu'elle n'a pas trouvé ; *Comment un cerveau humain peut-il voir de telles formules ?* rassemble ce que les sciences du cerveau disent, et ne disent pas, de l'intuition mathématique ; le dernier regarde les coins encore blancs de la carte et ce qu'un enfant peut y faire. Ce sont des interludes, non des chapitres : le livre garde ses onze chapitres, et le lecteur pressé peut les sauter sans perdre le fil. Ils sont plus libres de ton, jamais de contenu : chaque affirmation y porte son étiquette, les lectures des manuscrits sont celles d'agents d'IA, et rien n'y dit que les neurosciences expliquent Ramanujan.

Des encadrés « **Pour Alexis** » expliquent l'idée du chapitre à un lecteur de onze ans. Les étudiants plus âgés ont le droit de les lire aussi ; c'est souvent là qu'on voit si l'on a compris.

---

## Chapitre 1 — De Kumbakonam à Cambridge : Ramanujan et Hardy

Srinivasa Ramanujan naît le 22 décembre 1887 à Erode, dans le sud de l'Inde, et grandit à Kumbakonam. Presque autodidacte, il remplit des carnets de formules sans démonstrations. Le 16 janvier 1913, employé au port de Madras, il écrit à G. H. Hardy, à Cambridge, une lettre de plusieurs pages de formules. Hardy dira de certaines d'entre elles qu'elles devaient être vraies, car personne n'aurait eu l'imagination de les inventer fausses [Hardy1940].

![Srinivasa Ramanujan](../images/img01_ramanujan_1913.jpg)

*Figure 3 — Srinivasa Ramanujan (portrait pris avant 1920). Crédit : Photographe inconnu, domaine public (Oberwolfach Photo Collection), via Wikimedia Commons.*

![La maison de Ramanujan à Kumbakonam](../images/img07_ramanujan_house_kumbakonam.jpg)

*Figure 4 — La maison de Ramanujan, rue Sarangapani, à Kumbakonam (aujourd'hui un lieu de mémoire). Crédit : Adiswini, domaine public, via Wikimedia Commons.*

![Le temple Sarangapani, Kumbakonam](../images/img05_sarangapani_kumbakonam.jpg)

*Figure 5 — Le gopuram du temple Sarangapani à Kumbakonam, la ville de l'enfance de Ramanujan. Crédit : VasuVR, CC BY 4.0, via Wikimedia Commons.*

Ramanujan arrive à Cambridge en 1914. En cinq ans, avec Hardy, il transforme la théorie des partitions et crée la « méthode du cercle ». Il est élu à la Royal Society en 1918. Malade, il rentre en Inde en 1919 et meurt le 26 avril 1920, à trente-deux ans. Sa dernière lettre à Hardy, datée du 12 janvier 1920, introduit les « fonctions thêta simulées » (*mock theta functions*), dont le sens ne sera compris qu'en 2002. Les feuillets de sa dernière année, le « carnet perdu », sont retrouvés par George Andrews en 1976 dans une bibliothèque de Trinity College [AndrewsBerndt]. Pour la biographie, voir [Kanigel1991].

![Great Court, Trinity College, Cambridge](../images/img03_trinity_great_court.jpg)

*Figure 6 — La Great Court de Trinity College, Cambridge, où Ramanujan a travaillé avec Hardy. Crédit : Cmglee, CC BY-SA 3.0, via Wikimedia Commons.*

On lui attribue la phrase : « Une équation n'a pour moi aucun sens si elle n'exprime pas une pensée de Dieu. » Il disait recevoir ses formules de la déesse Namagiri. Quelle que soit la source, le fait mesurable est celui-ci : l'immense majorité de ses formules sont justes, quelques-unes sont fausses, et les unes comme les autres ont fait avancer les mathématiques.

### Hardy : l'homme qui exigeait des preuves

G. H. Hardy est en 1913 le plus grand analyste d'Angleterre. Deux autres mathématiciens avaient reçu la lettre de Ramanujan et l'avaient ignorée ; Hardy la lit, la relit le soir avec Littlewood, et conclut qu'elle vient d'un génie. Il fait venir Ramanujan, lui apprend ce qu'est une démonstration sans éteindre ce qui faisait sa force, et écrit avec lui des articles qui portent leurs deux noms. Sur une échelle de talent pur de 0 à 100, Hardy se donnait 25, donnait 30 à Littlewood, 80 à Hilbert et 100 à Ramanujan. Il dira que sa collaboration avec lui fut « le seul incident romantique » de sa vie [Hardy1940].

Ce livre est un hommage aux deux, parce qu'il faut les deux. L'intuition de Ramanujan sans la rigueur de Hardy aurait laissé des carnets de formules dont certaines sont fausses (chapitre 9). La rigueur de Hardy sans l'intuition de Ramanujan n'aurait pas su quoi démontrer. Notre audit en Lean prolonge le rôle de Hardy : la machine est un lecteur qui ne croit rien sur parole.

**Le taxi.** Hardy raconte qu'il rendit visite à Ramanujan malade et remarqua que son taxi portait un numéro bien terne, 1729. « Non, répondit Ramanujan, c'est un nombre très intéressant : le plus petit qui soit somme de deux cubes de deux façons différentes. »

$$1729 = 1^3 + 12^3 = 9^3 + 10^3.$$

**[Lean ✓]** `taxicab_1729` pour les deux écritures, et `taxicab_minimal` : aucun entier plus petit n'est somme de deux cubes strictement positifs de deux façons. La réplique de Ramanujan est donc démontrée en entier. **[Théorème]** Ce nombre cache encore une surface K3, objet central de la théorie des cordes [OnoTrebatLeder2016].

![Sommes de deux cubes](figures/taxicab_1729.svg)

*Figure 7 — Toutes les sommes $a^3 + b^3$ pour $1 \le a \le b \le 12$. Un seul nombre apparaît deux fois : 1729. Démonstration humaine : annexe E.1.*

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

*Figure 8 — La courbe est calculée exactement. Elle arrive en $-1/12$ quand $\varepsilon \to 0$. Le terme suivant, $\varepsilon^2/240$, est $\zeta(-3)/2$ : le $1/120$ de la deuxième formule de la lettre est déjà là.*

> **Pour Alexis.** Imagine un tas de sable infini. On ne peut pas le peser. Mais si on enlève toujours la même montagne « évidente », il reste chaque fois la même petite poignée, et cette poignée pèse $-1/12$. Ce n'est pas que $1+2+3+\cdots$ « fasse » $-1/12$ : c'est que l'infini, bien rangé, laisse une trace, et que Ramanujan a su la lire.

> **Exercice 2.1.** Montrer que la série $1 + 2 + 3 + \cdots$ n'est pas sommable au sens d'Abel. Pourquoi faut-il donc passer par $\zeta$ ?
>
> **Exercice 2.2.** Avec $\eta(s) = \sum (-1)^{n-1} n^{-s} = (1 - 2^{1-s})\zeta(s)$, retrouver $\zeta(-1) = -1/12$ à partir de la somme d'Abel $1 - 2 + 3 - \cdots = 1/4$.
>
> **Exercice 2.3.** Calculer $\zeta(-5)$ sachant que $B_6 = 1/42$.

---

## Chapitre 3 — Du vide quantique aux dimensions de l'univers

### 3.1 L'énergie du vide et l'effet Casimir

En théorie quantique, chaque mode de vibration de fréquence $\omega$ possède une énergie de point zéro $\hbar\omega/2$. Entre deux plaques conductrices parallèles distantes de $d$, les modes permis sont discrets, et la somme de leurs énergies diverge. Une fois régularisée, la partie qui dépend de $d$ est finie :

$$\frac{E}{A} = -\frac{\hbar c\,\pi^2}{6 d^3}\,\zeta(-3) = -\frac{\pi^2 \hbar c}{720\, d^3}.$$

**[Lean ✓]** pour le nombre : $-(\pi^2/6)\,\zeta(-3) = -\pi^2/720$ (`casimir_coefficient`).
**[Physique]** pour le reste : la force attractive entre les plaques, prédite par [Casimir1948], a été mesurée en laboratoire. Le nombre $\zeta(-3) = 1/120$ de la lettre de 1913 figure donc dans la formule des plaques idéales, dont la force a été mesurée, avec des corrections de conductivité, de rugosité et de température. La validité de la régularisation se justifie physiquement par le fait que seule la *différence* d'énergie entre deux configurations est observable.

### Pour comprendre — Le vide peut-il pousser deux plaques l'une contre l'autre ?

**La question.** S'il n'y a rien entre deux plaques de métal, pourquoi s'attirent-elles ?

La théorie quantique donne à chaque mode du champ électromagnétique une énergie de point zéro $\hbar\omega/2$, même dans le noir et le froid. Entre deux plaques conductrices parallèles distantes de $d$ (comme à la section 3.1), seuls certains modes « tiennent » ; à l'extérieur, tous tiennent. L'énergie des modes qui tiennent diffère de celle des modes qui ne tiennent pas, et cette *différence* dépend de $d$. Après régularisation, elle vaut par unité de surface $E/A = -\pi^2\hbar c/(720\,d^3)$, d'où une pression attractive

$$P(d) = \frac{\pi^2 \hbar c}{240\, d^4}.$$

Voici les nombres, calculés avec les valeurs SI exactes de $\hbar$ et $c$ :

| distance $d$ | pression |
|---|---|
| 1 µm | 0,0013 Pa |
| 100 nm | 13 Pa |
| 10 nm | $1{,}3\times10^{5}$ Pa, soit environ 1,3 atmosphère |

Divisez la distance par deux : la pression est multipliée par 16. C'est pourquoi l'effet est invisible à l'échelle de la main et décisif à celle des pièces d'une nanomachine.

Les mesures sont réelles. En 1997, Lamoreaux a utilisé un pendule de torsion pour des distances de 0,6 à 6 µm et trouvé un accord avec la prédiction d'environ 5 %. En 1998, Mohideen et Roy ont utilisé un microscope à force atomique entre une sphère métallisée et une plaque, de 0,1 à 0,9 µm, avec une précision statistique d'environ 1 % à la plus petite distance [Physique]. Il faut se méfier du mot « accord » : les plaques réelles ne sont pas des conducteurs parfaits, elles sont rugueuses et pas à température nulle, et la théorie à laquelle on compare inclut ces corrections. La géométrie sphère-plan n'est pas non plus celle de deux plans parallèles.

![Pression de Casimir de deux plaques idéales](figures/f16_casimir_curve.svg)

*Figure 9 — Pression de Casimir de deux plaques parallèles idéales, $\pi^2\hbar c/(240\,d^4)$, pour des écarts de 0,1 à 10 µm en axes logarithmiques : une droite de pente $-4$. La courbe est la formule ; aucun point mesuré n'est tracé.*

Le lien avec Ramanujan est le nombre $\zeta(-3) = 1/120$ de la lettre de 1913, qui transforme $-\pi^2\hbar c/(6d^3)\,\zeta(-3)$ en $-\pi^2\hbar c/(720\,d^3)$.

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** le nombre : $-(\pi^2/6)\zeta(-3) = -\pi^2/720$ (`casimir_coefficient`), et $\zeta(-3)=1/120$ (`ramanujan67_zeta_cube_sum_proof`). **[Physique]** la force existe et a été mesurée, avec les corrections ci-dessus. Non établi : que cela prouve que l'énergie de point zéro du vide « est réelle » au sens d'une énergie qui pèse. La même force se déduit de charges fluctuantes dans les plaques (théorie de Lifshitz), sans passer par une somme divergente d'énergies de point zéro, et les physiciens ne tirent pas tous la même conclusion sur le vide. Le nombre $1/120$ est donc dans la formule idéale, pas dans une grandeur mesurée.

### 3.2 Le 1/24 d'une corde vibrante

Une corde fermée a des modes $n = 1, 2, 3, \dots$ Son énergie de point zéro par direction de vibration est

$$\frac12 \sum_{n \ge 1} n \;\longrightarrow\; \frac12\,\zeta(-1) = -\frac{1}{24}.$$

**[Lean ✓]** `zero_point_boson`.

Ce $1/24$ est partout. C'est l'exposant de la fonction $\eta$ de Dedekind, $\eta(\tau) = q^{1/24}\prod_{n \ge 1}(1 - q^n)$ ; c'est le décalage $L_0 - c/24$ des théories conformes ; et c'est la raison du nombre 24 du chapitre 6.

![Modes d'une corde](figures/string_modes.svg)

*Figure 10 — Une corde ne vibre que par modes entiers. Chaque mode $n$ garde, même au repos, une énergie $\tfrac{n}{2}\hbar\omega_1$. Leur somme est « $\tfrac12(1 + 2 + 3 + \cdots)$ » : la série de la lettre de 1913.*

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

### Pour comprendre — Pourquoi 26 et 10, et que prouve-t-on ?

**La question.** Pourquoi la théorie des cordes demande-t-elle 26 dimensions, ou 10, et le calcul du chapitre 3 montre-t-il que l'espace en a autant ?

L'argument a trois temps. D'abord, une corde bosonique fermée dans $D$ dimensions a, dans la jauge usuelle, $D-2$ directions de vibration indépendantes. Ensuite, l'énergie de point zéro de ces $D-2$ directions vaut $(D-2)\cdot\tfrac12\zeta(-1) = -(D-2)/24$, et la constante $a$ qui entre dans la formule de masse est son opposée, $a=(D-2)/24$. Vient enfin l'exigence physique. Le premier niveau excité contient des vibrations à $D-2$ polarisations possibles. Une particule d'une théorie invariante de Lorentz qui a $D-2$ polarisations doit être de masse nulle, comme le photon ; la formule de masse ne l'annule que si $a = 1$. Si $a \neq 1$, la théorie ne respecte pas la symétrie de Lorentz, c'est-à-dire qu'elle ne décrit pas un espace-temps. D'où $(D-2)/24 = 1$ et $D = 26$. Avec des fermions en plus (la supercorde), la constante devient $(D-2)/16$ et l'exigence est $1/2$, d'où $D = 10$.

Ce qui est net, c'est l'arithmétique, deux lignes, que Lean vérifie. Ce qui porte la physique, c'est le choix de l'équation $a = 1$ et le sens donné à $\zeta(-1)$.

Ce que le résultat ne dit pas est tout aussi instructif. Dans l'approche de Polyakov, on peut formuler des cordes en moins de 26 dimensions en ajoutant un champ supplémentaire (le champ de Liouville), qui compense la « charge centrale » manquante. Le nombre 26 est donc la dimension de la formulation cohérente la plus simple, pas une observable. Quant au 10 de la supercorde, les six dimensions en trop sont censées être enroulées si petit qu'on ne les voit pas ; aucune expérience ne les a détectées. Et aucune expérience n'a confirmé la théorie des cordes : la formule de $D$ est un résultat à l'intérieur d'un cadre, pas une mesure de l'univers ; que ce cadre décrive la nature reste une **[Conjecture]**.

En une phrase : la compensation qui fixe $D$ est la même somme $1+2+3+\cdots$ que dans la première lettre, interprétée par $\zeta(-1) = -1/12$. C'est pourquoi cette explication est placée à côté de la lettre de Ramanujan, et pourquoi ce n'est pas un argument pour dire que Ramanujan connaissait la théorie des cordes.

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** $\tfrac12\zeta(-1) = -\tfrac1{24}$ (`zero_point_boson`) ; $\zeta(-1,\tfrac12)=\tfrac1{24}$ (`hurwitz_half_neg_one`) ; $a = 1 \iff D = 26$ (`bosonic_critical_dimension`) ; $a=\tfrac12 \iff D=10$ (`superstring_critical_dimension`). **[Physique]** les conditions de cohérence [Lovelace1971 ; Polchinski1998], non formalisées. **[Conjecture]** que la nature soit décrite par une théorie des cordes. Rien ici ne montre que l'espace-temps ait 10 ou 26 dimensions.

---

## Chapitre 4 — Les partitions : compter l'infini

Une *partition* de $n$ est une façon d'écrire $n$ comme somme d'entiers positifs, sans tenir compte de l'ordre. On note $p(n)$ leur nombre : $p(4) = 5$ car $4 = 3+1 = 2+2 = 2+1+1 = 1+1+1+1$. Euler a donné la série génératrice

$$\sum_{n \ge 0} p(n)\, q^n = \prod_{k \ge 1} \frac{1}{1 - q^k}.$$

![Les onze partitions de 6](figures/partitions_6.svg)

*Figure 11 — Chaque partition se dessine en rangées de carrés (diagramme de Ferrers). Pour 6, il y en a onze.*

> **Pour Alexis.** Prends six bonbons et range-les en tas, du plus gros au plus petit. Combien de rangements différents ? Onze — compte-les sur le dessin. Avec 100 bonbons, il y en a plus de 190 millions, et avec 200, presque quatre mille milliards. Personne ne peut les compter un par un. Ramanujan et Hardy ont trouvé une formule qui donne la réponse sans compter. C'est cela, « compter l'infini ».

**[Théorème]** Hardy et Ramanujan [HardyRamanujan1918] :

$$p(n) \sim \frac{1}{4n\sqrt3}\, \exp\!\left(\pi\sqrt{\frac{2n}{3}}\right).$$

C'est la naissance de la méthode du cercle. Rademacher [Rademacher1937] en a fait une formule *exacte*, série convergente dont la somme est l'entier $p(n)$. Pour $n = 200$, cinq termes de la série de Rademacher donnent déjà la valeur $p(200) = 3\,972\,999\,029\,388$ à $0{,}14$ près (calculé pour ce livre ; le tableau est dans l'encadré explicatif à la fin de ce chapitre), valeur que MacMahon avait calculée à la main [HardyRamanujan1918].

![p(n) et la formule de Hardy–Ramanujan](figures/partitions_asymptotic.svg)

*Figure 12 — À gauche, $p(n)$ exact (calculé par récurrence) et la formule de 1918 : à cette échelle, on ne les distingue pas. À droite, leur rapport, qui tend vers 1. Une démonstration élémentaire de la borne $\ln p(n) \le \pi\sqrt{2n/3}$ est donnée en annexe E.4 ; le $\pi$ y vient de $\zeta(2) = \pi^2/6$.*

**[Théorème]** Les congruences de Ramanujan : pour tout $n$,

$$p(5n+4) \equiv 0 \pmod 5, \qquad p(7n+5) \equiv 0 \pmod 7, \qquad p(11n+6) \equiv 0 \pmod{11}.$$

La première découle d'une identité que Hardy tenait pour la plus belle de Ramanujan :

$$\sum_{n \ge 0} p(5n+4)\, q^n = 5 \prod_{k \ge 1} \frac{(1 - q^{5k})^5}{(1 - q^k)^6}.$$

Dans ce dépôt, cette identité est vérifiée sur des préfixes finis de coefficients, par calcul exact ; la démonstration pour tout $n$ n'y est pas formalisée.

> **Exercice 4.1.** Calculer $p(n)$ pour $n \le 10$ et vérifier $p(4)$, $p(9)$ modulo 5. Au passage : il y a exactement onze façons de partager 6. Onze est aussi le troisième nombre premier des congruences de Ramanujan. C'est un bel âge pour commencer à compter.
>
> **Exercice 4.2.** Évaluer la formule de Hardy–Ramanujan pour $n = 100$ et comparer à $p(100) = 190\,569\,292$. Quelle est l'erreur relative ?

### Pour comprendre — Que vaut p(300), et que valait la formule de 1918 ?

**La question.** La formule de Hardy et Ramanujan est une approximation. De combien se trompe-t-elle, et par quoi a-t-elle été remplacée ?

Le comptage exact est possible mais lourd. Par la récurrence d'Euler, on trouve $p(100) = 190\,569\,292$ et, en entiers exacts,

$$p(300) = 9\,253\,082\,936\,723\,602,$$

un nombre de 16 chiffres. La suite est saisissante : $p(1000)$ a 32 chiffres, environ $2{,}4\times10^{31}$, et $p(n)$ dépasse $10^{80}$, l'ordre de grandeur que l'on cite d'ordinaire pour le nombre d'atomes de l'univers observable, dès que $n = 5768$ (calculé ici).

La formule de 1918, $\dfrac{1}{4n\sqrt3}\,e^{\pi\sqrt{2n/3}}$, surestime toujours, et l'excès diminue lentement :

| $n$ | formule / exact |
|---|---|
| 100 | 1,0457 |
| 200 | 1,0320 |
| 300 | 1,0260 |
| 1000 | 1,0142 |

L'erreur relative est de l'ordre de $1/(\pi\sqrt{2n/3})$, qui tend vers 0, mais comme l'inverse d'une racine de $n$. L'amélioration décisive est la série exacte de Rademacher : son premier terme corrige déjà l'essentiel de cette erreur, et chaque terme suivant la réduit encore :

| $n$ | erreur à 1 terme | 2 termes | 3 termes | 5 termes |
|---|---|---|---|---|
| 100 | $-347$ | $+1{,}65$ | $-0{,}94$ | $+0{,}06$ |
| 200 | $-36\,202$ | $+80{,}9$ | $-6{,}7$ | $-0{,}14$ |
| 300 | $-1{,}4\times10^{6}$ | $-1409$ | $-31{,}9$ | $+0{,}018$ |

Dès que l'erreur est inférieure à $1/2$, l'arrondi à l'entier le plus proche donne exactement $p(n)$ : cinq termes suffisent pour $n = 100$, 200 et 300.

![p(n) à grande échelle et précision des formules](figures/f10_partition_growth.svg)

*Figure 13 — Croissance de $p(n)$ pour $n \le 300$ : les valeurs exactes, le terme de tête de Hardy–Ramanujan et la somme de Rademacher à 1, 2 et 5 termes ; en bas, l'erreur relative.*

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** la formule asymptotique [HardyRamanujan1918] et la série exacte [Rademacher1937]. Tous les nombres des tableaux ont été calculés pour ce livre, en entiers exacts pour $p(n)$ et en arithmétique à 40 chiffres pour la série ; un tableau est un indice, pas une preuve. En Lean, seul l'exposant est relié aux partitions (`cardy_c1_eq_hardy_ramanujan`, une identité algébrique) ; aucune loi asymptotique de $p(n)$ n'y est démontrée. La borne élémentaire $\ln p(n)\le\pi\sqrt{2n/3}$ est démontrée sur papier à l'annexe E.4.

### Pour comprendre — Des congruences que l'on voit, et le crank

**La question.** Pourquoi $p(5n+4)$ est-il toujours un multiple de 5, et quelle structure cachée l'explique ?

Les premières valeurs sont $p(4)=5$, $p(9)=30$, $p(14)=135$, $p(19)=490$, $p(24)=1575$, $p(29)=4565$. Par calcul exact, pour tous les $n\le 999$ tels que $n \equiv 4 \pmod 5$ (200 valeurs), $p(n)$ est divisible par 5. Il en va de même pour $p(7n+5)$ modulo 7 (143 valeurs) et $p(11n+6)$ modulo 11 (91 valeurs). En dehors de ces classes, la proportion de multiples est de 17,7 %, 14,1 % et 11,8 % respectivement, à comparer à $1/5$, $1/7$ et $1/11$ (20 %, 14,3 %, 9,1 %) : des restes à peu près répartis, sans la structure des classes de Ramanujan. La figure 14 montre les restes modulo 5, 7 et 11 sous forme de grille, par lignes de la longueur du module : la colonne de chaque classe $n \equiv 4 \pmod 5$, $n\equiv5\pmod 7$, $n\equiv6\pmod{11}$ est entièrement nulle.

![p(n) modulo 5, 7 et 11](figures/f20_residues_heatmap.svg)

*Figure 14 — $p(n)$ modulo 5, 7 et 11 pour $n = 0$ à $240$. Les colonnes $n = 5k+4$, $7k+5$ et $11k+6$ (repérées par des triangles) sont toujours à 0 : les congruences de Ramanujan.*

Une congruence appelle une explication de la forme « les $p(5n+4)$ partitions se répartissent en cinq groupes égaux ». En 1944, Dyson a proposé une statistique, le *rang* (plus grande part moins nombre de parts), qui le fait modulo 5 et 7 mais échoue modulo 11. Il a conjecturé qu'une seconde statistique devait exister. Andrews et Garvan l'ont trouvée en 1988 : le *crank*. Pour une partition de plus grande part $\ell$, ayant $\omega$ parts égales à 1 et $\mu$ parts supérieures à $\omega$, le crank vaut $\ell$ si $\omega = 0$, et $\mu - \omega$ sinon. Pour les 30 partitions de 9, il prend des valeurs de $-9$ à $9$, et les restes modulo 5 se répartissent en $6,6,6,6,6$. Nous avons vérifié la même répartition égale pour $n = 4, 9, 14, 19$ (effectifs $1, 6, 27, 98$ par classe).

![Classes du crank et du rang](figures/f17_crank_equidistribution.svg)

*Figure 15 — Le crank répartit les partitions de $5k+4$ et de $11k+6$ en classes de même taille ; le rang de Dyson le fait pour $5k+4$ mais pas pour $11k+6$ (effectifs exacts, $n \le 99$).*

Dans le carnet perdu, les pages 58 et 59 écrivent des coefficients de la série génératrice du crank ; Lean a vérifié un nombre fini de ces coefficients (`crank_at_one` : en $x = 1$, ce sont les $p(n)$, pour $n\le21$). Nous ne prétendons pas que Ramanujan connaissait la définition combinatoire.

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** les trois congruences (Ramanujan) et la répartition par le crank (Andrews et Garvan, 1988). **[Lean ✓]** seulement des énoncés finis sur les coefficients du crank (`crank_at_one`, `crank_logDeriv`). Aussi **[Lean ✓]**, en fini : $5\mid p(5n+4)$, $7\mid p(7n+5)$ et $11\mid p(11n+6)$ pour tout $n$ dont l'indice est au plus 250 (`ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250`). Pour tout $n$, et sans aucune hypothèse, **[Lean ✓]** : $5\mid p(5n+4)$ et $7\mid p(7n+5)$ (`ramanujan_mod5`, `ramanujan_mod7`, annexe J), appuyés sur l'identité du cube de Jacobi (`jacobi_cube`) et le produit d'Euler (`euler_partSeries_mul`). Un ancien théorème, `ramanujan_mod5_of_euler_jacobi`, supposait ces deux identités ; il est conservé comme historique. Modulo $11$ n'est **pas** démontré en Lean pour tout $n$, seulement jusqu'à l'indice 250. Les preuves à la main sont aux annexes G.3 et J. Calculer 1000 valeurs ne prouve rien pour $n = 1001$.

---

## Chapitre 5 — Les trous noirs : l'entropie comme problème de comptage

### 5.1 L'énigme

**[Physique]** Bekenstein et Hawking ont montré qu'un trou noir possède une entropie proportionnelle à l'aire $A$ de son horizon [Bekenstein1973; Hawking1975] :

$$S_{BH} = \frac{k_B c^3 A}{4 G \hbar}.$$

Or, depuis Boltzmann, une entropie compte des états : $S = k_B \ln \Omega$. Quels sont les $\Omega$ micro-états d'un trou noir ? Pour un trou noir de masse solaire, $S/k_B \approx 10^{77}$. Répondre, c'est compter.

### Pour comprendre — Un trou noir en chiffres : 3 km, 9 mm

**La question.** Quelle taille faudrait-il donner au Soleil, ou à la Terre, pour en faire un trou noir ?

Pour une masse $M$, le rayon de Schwarzschild est $r_s = 2GM/c^2$, proportionnel à $M$ : environ 2,95 km par masse solaire. Avec le CODATA 2022 pour $G$ :

| objet | masse | $r_s$ | densité moyenne dans $r_s$ |
|---|---|---|---|
| Lune | $7{,}34\times10^{22}$ kg | 0,109 mm | |
| Terre | $5{,}97\times10^{24}$ kg | 8,87 mm | |
| Soleil | $1{,}989\times10^{30}$ kg | 2,95 km | $1{,}8\times10^{19}$ kg/m$^3$ |
| Sgr A* | $4{,}30\times10^{6}\,M_\odot$ | $1{,}27\times10^{10}$ m, 18 rayons solaires | |
| M87* | $6{,}5\times10^{9}\,M_\odot$ | $1{,}92\times10^{13}$ m, 128 UA | 0,44 kg/m$^3$ |

Pour les supermassifs, les masses sont $6{,}5\times10^{9}\,M_\odot$ pour M87* (Event Horizon Telescope, 2019) et $4{,}30\times10^{6}\,M_\odot$ pour Sgr A* (collaboration GRAVITY, 2022 ; l'article EHT de 2022 retient $4{,}0\times10^{6}$). La ligne des densités est la leçon. Comprimer le Soleil dans 3 km exige $1{,}8\times10^{19}$ kg/m$^3$, environ quatre-vingts fois la densité nucléaire. La masse de M87*, répartie dans son propre horizon, a une densité inférieure à celle de l'air (0,44 kg/m$^3$ contre 1,2). Un trou noir n'est pas de la « matière très dense » ; c'est une région où la vitesse de libération atteint $c$, et sa taille croît avec sa masse. L'horizon de M87* vaut quatre fois le rayon de l'orbite de Neptune.

Deux contresens à éviter. Le Soleil, la Terre et la Lune ne sont pas des trous noirs : ces rayons disent ce qu'ils *seraient* si toute leur masse y était contenue. Et une compression quelconque ne suffit pas : une étoile qui s'effondre ne devient un trou noir qu'au-delà de quelques masses solaires ; les objets plus légers s'arrêtent à l'état de naine blanche ou d'étoile à neutrons.

Notons aussi ce dont la formule n'a pas besoin : rien de quantique. $r_s$ est le résultat de relativité générale de 1916, bien avant qu'on rêve d'entropie.

**Ce qui est établi / ce qui ne l'est pas.** **[Physique]** la formule du rayon et les masses (orbites d'étoiles pour Sgr A*, dynamique du gaz et imagerie pour M87*, avec des incertitudes d'environ dix pour cent). Lean ne contient aucun énoncé sur $r_s$. Le tableau est calculé pour ce livre. Pour la formation des trous noirs à partir d'étoiles, seul l'ordre de grandeur « quelques masses solaires » est donné ici, sans preuve.

### Pour comprendre — Combien d'états un trou noir cache-t-il ?

**La question.** Que veut dire qu'un trou noir a une entropie, et quelle est sa taille pour des objets réels ?

La définition de Boltzmann est $S = k_B\ln\Omega$, où $\Omega$ est le nombre d'états microscopiques compatibles avec ce que l'on voit. Bekenstein et Hawking ont montré que l'entropie d'un trou noir est l'aire de son horizon en unités de Planck :

$$\frac{S}{k_B} = \frac{A}{4\,\ell_P^2}, \qquad \ell_P^2 = \frac{\hbar G}{c^3} = 2{,}612\times10^{-70}\ \text{m}^2 \quad(\ell_P = 1{,}616\times10^{-35}\ \text{m}).$$

Pour un trou noir de Schwarzschild, $A = 16\pi G^2M^2/c^4$, donc $S\propto M^2$ : doubler la masse multiplie l'entropie par quatre.

| objet (supposé trou noir) | $S/k_B$ |
|---|---|
| Lune | $1{,}4\times10^{62}$ |
| Terre | $9{,}5\times10^{65}$ |
| Soleil | $1{,}05\times10^{77}$ |
| Sgr A* ($4{,}30\times10^6\,M_\odot$) | $1{,}9\times10^{90}$ |
| M87* ($6{,}5\times10^9\,M_\odot$) | $4{,}4\times10^{96}$ |

Pour le Soleil, $\Omega = e^{1{,}05\times10^{77}}$ : écrit en décimal, ce nombre a environ $4{,}6\times10^{76}$ chiffres, ce qui représente $1{,}5\times10^{77}$ bits. À titre de comparaison, le Soleil ordinaire a une entropie de l'ordre de $10^{57}$ à $10^{58}\,k_B$ : environ un à dix $k_B$ par nucléon, pour $1{,}2\times10^{57}$ nucléons (un ordre de grandeur, pas une valeur précise). Le trou noir de même masse en aurait de $10^{19}$ à $10^{20}$ fois plus.

![Entropie de trous noirs de masses réelles](figures/f14_entropy_real.svg)

*Figure 16 — Entropie de Bekenstein–Hawking $S/k_B$ de trous noirs de ces masses (axes logarithmiques : une droite de pente 2), comparée à l'entropie thermodynamique du Soleil (un ordre de grandeur, pas une valeur mesurée) et à celle des photons du fond diffus cosmologique (calculée). La figure utilise $4{,}30\times10^{6}\,M_\odot$ pour Sgr A*.*

Deux choses sont étranges. L'entropie croît avec la *surface*, non avec le volume, ce qu'on attendrait de la matière ordinaire. Et la question « quels sont ces $\Omega$ états ? » n'a de réponse que dans des cas particuliers : Strominger et Vafa ont compté les états de certains trous noirs extrémaux de la théorie des cordes et retrouvé la loi de l'aire (section 5.3). Pour les trous noirs du ciel, personne ne sait compter.

**Ce qui est établi / ce qui ne l'est pas.** **[Physique]** la loi de l'aire [Bekenstein1973 ; Hawking1975], comme résultat semi-classique. **[Lean ✓]** $S = 4\pi GM^2$ *en supposant* la loi de l'aire, et $dS/dM = 8\pi GM$ (`schwarzschild_entropy`, `schwarzschild_first_law`). Le tableau est calculé pour ce livre. Non établi : un comptage microscopique pour les trous noirs astrophysiques ; les trous noirs de Kerr ont une formule d'aire différente de celle utilisée ici.

### 5.2 La formule de Cardy est la formule de Hardy–Ramanujan

**[Théorème]** Dans une théorie conforme à deux dimensions de charge centrale effective $c$, le nombre d'états de niveau $n$ croît comme [Cardy1986]

$$\ln \Omega(n) \sim 2\pi\sqrt{\frac{c\, n}{6}}.$$

Pour $c = 1$ (un boson libre), les états de niveau $n$ sont exactement les partitions de $n$, et

$$2\pi\sqrt{\frac{n}{6}} = \pi\sqrt{\frac{2n}{3}}.$$

**[Lean ✓]** `cardy_c1_eq_hardy_ramanujan`. La formule de Cardy au cas $c = 1$ *est* l'exposant de Hardy–Ramanujan de 1918. Pour 24 bosons, $c = 24$, on obtient $4\pi\sqrt n$ (**[Lean ✓]** `cardy_c24`) : c'est la croissance du nombre d'états de la corde bosonique, la « température de Hagedorn ».

### Pour comprendre — Pourquoi la même formule compte les partitions et les états des trous noirs

**La question.** Pourquoi la fonction qui compte les partitions apparaît-elle dans l'entropie des cordes et des trous noirs ?

Prenons un boson libre en deux dimensions. Ses états au niveau $n$ sont en bijection avec les partitions de $n$ : une partition dit combien de quanta de chaque énergie. Donc $p(n)$ compte des états, et la charge centrale vaut $c = 1$. La formule de Cardy dit que, pour *toute* théorie conforme de charge centrale $c$, $\ln\Omega(n)\sim 2\pi\sqrt{cn/6}$. Pour $c=1$ : $2\pi\sqrt{n/6}=\pi\sqrt{2n/3}$, l'exposant de Hardy et Ramanujan.

D'où cela vient-il ? La fonction génératrice $\sum\Omega(n)\,e^{-nt}$ est un objet modulaire : son comportement quand $t\to0$ (haute température) se déduit de son comportement à l'autre bout, où seul le vide compte, et elle croît comme $e^{\pi^2c/(6t)}$. Heuristiquement, un terme est plus petit que la somme : $\Omega(n)\,e^{-nt}\lesssim e^{\pi^2c/(6t)}$, donc $\ln\Omega(n)\le nt+\pi^2c/(6t)$ ; le meilleur $t$ est $\pi\sqrt{c/(6n)}$ et donne $2\pi\sqrt{cn/6}$. C'est exactement la démonstration de l'annexe E.4 avec $c=1$ : cette preuve est la formule de Cardy en miniature. Seul l'exposant est prédit : pour $n=100$, il vaut $25{,}65$, alors que $\ln p(100) = 19{,}07$. La différence est le préfacteur, $\ln(4\cdot100\sqrt3)=6{,}54$, que la formule néglige (voir la figure 13).

La même recette donne d'autres comptages : $c=24$ donne $4\pi\sqrt n$ (les états de 24 bosons transverses, le facteur $1/\eta^{24}$ du chapitre 6) ; $c_{\text{eff}} = 2/5$ donne $2\pi\sqrt{n/15}$ (le modèle de Lee–Yang du chapitre 7). Un trou noir entre en jeu quand ses micro-états sont décrits par une telle théorie, ce que la théorie des cordes propose pour certains trous noirs extrémaux chargés.

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** l'algèbre : `cardy_c1_eq_hardy_ramanujan`, `cardy_c24`, `cardy_lee_yang`, `cardy_strominger_vafa`. **[Théorème]** la formule de Cardy pour les théories unitaires à vide unique [Cardy1986], à $c$ fixé et $n$ grand. Non établi : que les états d'un trou noir astrophysique forment une telle théorie. Dans ce dépôt, la formule de Cardy est une définition (section 5.5), et rien ici n'est un théorème micro-macro.

### 5.3 Strominger–Vafa : le premier comptage réussi

**[Physique]** En 1996, Strominger et Vafa [StromingerVafa1996] ont dénombré les états d'une classe de trous noirs extrémaux en théorie des cordes. Dans la formulation usuelle de ce comptage (une reformulation ultérieure, et non les charges de l'article de 1996), il s'agit d'un trou noir extrémal supersymétrique à cinq dimensions, de charges $Q_1$, $Q_5$, $n$. Ses micro-états sont décrits par une théorie conforme de charge centrale $c = 6 Q_1 Q_5$. La formule de Cardy donne $\ln \Omega = 2\pi\sqrt{Q_1 Q_5 n}$, exactement l'entropie de Bekenstein–Hawking calculée à partir de l'aire. Pour la première fois, l'entropie d'un trou noir était obtenue en comptant.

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

*Figure 17 — $T_H = \hbar c^3 / (8\pi G M k_B)$. Un trou noir n'est plus chaud que le ciel que s'il est plus léger qu'environ 60 % de la Lune.*

> **Pour Alexis.** Un trou noir a une température, comme une tasse de chocolat. Et qui dit température dit « petits morceaux qui bougent » : il faut donc que le trou noir soit fait de quelque chose que l'on peut compter. Combien de façons de le fabriquer ? Pour certains trous noirs très spéciaux, les physiciens ont réussi ce comptage, avec une formule de la même famille que celle des tas de bonbons du chapitre 4. Ramanujan comptait des partitions ; sans le savoir, il préparait l'outil pour compter l'intérieur des trous noirs.

### Pour comprendre — Le ciel à 2,7 K et le nombre $\zeta(4)$

**La question.** Qu'est-ce que le fond diffus cosmologique, et d'où vient $\pi^4/15$ ?

L'univers est rempli d'un rayonnement qui est presque exactement celui d'un corps noir à la température $T = 2{,}7255$ K, à environ $\pm0{,}0006$ K près (COBE-FIRAS ; réanalyse de Fixsen, 2009). La mesure de 1996 de son spectre s'écarte d'une courbe de Planck parfaite de moins de 50 parties par million du maximum de brillance (en moyenne quadratique) [Physique]. Par unité de fréquence, le spectre culmine vers 160 GHz (vers 1,06 mm si on le trace par unité de longueur d'onde).

D'où vient le $\zeta(4)$ ? La loi de Planck donne à chaque mode une énergie $x/(e^x-1)$ (en unités de $k_BT$), avec $x = h\nu/k_BT$, et le nombre de modes croît comme $x^2$. L'énergie totale est proportionnelle à $\int_0^\infty x^3/(e^x-1)\,dx$. On développe $1/(e^x-1)=\sum_{n\ge1}e^{-nx}$ et on intègre terme à terme : $\int x^3e^{-nx}dx = 6/n^4$. L'intégrale vaut donc $6\,\zeta(4) = 6\cdot\pi^4/90=\pi^4/15$. On en tire la constante de Stefan–Boltzmann $\sigma = 2\pi^5k_B^4/(15h^3c^2) = 5{,}6704\times10^{-8}$ W m$^{-2}$ K$^{-4}$, et la densité d'énergie $aT^4 = 4{,}17\times10^{-14}$ J/m$^3$ (0,26 eV par cm$^3$). Une intégrale voisine, avec $\zeta(3)$, compte les photons : 411 par cm$^3$.

![Le spectre de Planck à 2,7255 K](figures/f15_planck_cmb.svg)

*Figure 18 — Le spectre de Planck à 2,7255 K, avec son maximum près de 160 GHz ; l'aire ombrée sous $x^3/(e^x-1)$ est l'intégrale de Stefan–Boltzmann $\pi^4/15 = \Gamma(4)\zeta(4)$. La courbe est la formule.*

![Le fond diffus cosmologique vu par Planck](../images/img11_planck_cmb.jpg)

*Figure 19 — Le ciel en micro-ondes, carte du satellite Planck : les couleurs montrent des écarts de température d'environ une part sur 100 000 autour de 2,7255 K. Ces minuscules irrégularités comptent pour la cosmologie ; c'est la valeur moyenne qui compte ici. Crédit : ESA et la collaboration Planck, CC BY 4.0, via Wikimedia Commons.*

C'est la même fonction $\zeta$ que pour le vide ($\zeta(-3)$) et le point zéro des cordes ($\zeta(-1)$). C'est aussi le rayonnement avec lequel un trou noir doit rivaliser (explication suivante).

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** le nombre $\Gamma(4)\zeta(4)=\pi^4/15$ (`stefan_boltzmann_constant`). **[Théorème]** l'égalité avec l'intégrale et l'intégration terme à terme ci-dessus, non formalisées. **[Physique]** la température et le spectre, mesurés. Lean ne sait rien de la valeur 2,7255 K, et la cosmologie qui entoure le fond diffus n'est pas traitée ici.

### Pour comprendre — Les trous noirs réels sont-ils plus chauds ou plus froids que le ciel ?

**La question.** Un trou noir du ciel s'évapore-t-il aujourd'hui ?

La température de Hawking est $T_H = \hbar c^3/(8\pi G M k_B)$. Calculée pour des masses réelles :

| trou noir | $T_H$ | plus froid que 2,7255 K ? | temps d'évaporation (isolé) |
|---|---|---|---|
| masse de la Lune | 1,67 K | oui | $1{,}0\times10^{45}$ ans |
| masse de la Terre | 0,0205 K | oui | $5{,}7\times10^{50}$ ans |
| 1 masse solaire | $6{,}2\times10^{-8}$ K | oui | $2{,}1\times10^{67}$ ans |
| reste de GW150914 (62 $M_\odot$) | $1{,}0\times10^{-9}$ K | oui | $5\times10^{72}$ ans |
| Sgr A* | $1{,}4\times10^{-14}$ K | oui | $1{,}7\times10^{87}$ ans |
| M87* | $9{,}5\times10^{-18}$ K | oui | $6\times10^{96}$ ans |

Tous sont plus froids que le ciel : seul un trou noir plus léger que $4{,}5\times10^{22}$ kg (61 % de la masse de la Lune) est plus chaud que 2,7255 K. L'univers a 13,8 milliards d'années, soit environ $1{,}4\times10^{10}$ ans : c'est négligeable à ces échelles.

Une comparaison de puissances est plus parlante. Un trou noir d'une masse solaire rayonne $9{,}0\times10^{-29}$ W par rayonnement de Hawking. Le ciel, à 2,7255 K, apporte $\sigma T^4 = 3{,}1\times10^{-6}$ W/m$^2$, et l'horizon (aire $1{,}1\times10^{8}$ m$^2$) absorbe au moins 340 W. L'absorption l'emporte sur l'émission d'un facteur d'environ $4\times10^{30}$. Sa masse *augmente* donc, très lentement. Il ne commencera à perdre de la masse que lorsque le ciel sera refroidi à sa propre température, 62 nanokelvins, soit un facteur $4{,}4\times10^{7}$ de moins qu'aujourd'hui, si l'expansion se poursuit.

![Température de Hawking de trous noirs de masses réelles](figures/f13_hawking_real.svg)

*Figure 20 — Température de Hawking et durée d'évaporation en fonction de la masse, avec le reste de GW150914, Sgr A* et M87*, et des trous noirs de la masse de Cérès, de la Lune, de la Terre et du Soleil (hypothétiques : ces corps ne sont pas des trous noirs). La droite horizontale est le ciel à 2,7255 K. Un trou noir de la masse de Cérès serait plus chaud que le ciel ; tous les trous noirs astrophysiques sont plus froids. Masses : Sgr A* $4{,}30\times10^{6}\,M_\odot$ (GRAVITY 2022), M87* $6{,}5\times10^{9}\,M_\odot$ (EHT 2019), reste de GW150914 $62\,M_\odot$.*

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** seulement la dérivée $\mathrm{d}(4\pi G M^2)/\mathrm{d}M = 8\pi GM$ (`schwarzschild_first_law`) ; que $T_H = (\mathrm{d}S/\mathrm{d}M)^{-1} = 1/(8\pi GM)$ en unités naturelles soit la température est la première loi de la thermodynamique des trous noirs, **[Physique]**, non formalisée, et la loi de l'aire est prise comme hypothèse. **[Physique]** le calcul de Hawking [Hawking1975] : semi-classique, pas une observation. Le rayonnement de Hawking d'un trou noir astrophysique n'a jamais été observé, et sa température est très inférieure à tout ce qu'on pourrait mesurer. Le tableau est calculé pour ce livre ; les temps d'évaporation supposent un trou noir isolé dans un univers vide et froid.

### Pour comprendre — Ce que montrent les télescopes et les détecteurs

**La question.** Que nous disent les images de M87* et de Sgr A* et le signal GW150914 sur les trous noirs, et que ne disent-ils pas ?

**Les images.** L'Event Horizon Telescope relie des antennes radio réparties sur la Terre en un seul instrument ; sa résolution est de l'ordre de 20 microsecondes d'arc. L'image de M87* (observations de 2017, publiée le 10 avril 2019) montre un anneau lumineux de diamètre $42\pm3$ µas ; celle de Sgr A* (publiée le 12 mai 2022), un anneau de diamètre $51{,}8\pm2{,}3$ µas. Prédiction pour un trou noir sans rotation : l'« ombre » sombre a un diamètre $2\sqrt{27}\,GM/c^2 \approx 5{,}2\,GM/c^2$, soit environ $2{,}6\,r_s$. Avec $6{,}5\times10^9\,M_\odot$ à 16,8 mégaparsecs, on calcule 40 µas ; avec $4{,}0\times10^6\,M_\odot$ à environ 8 kiloparsecs, environ 50 µas. L'accord est de l'ordre de dix pour cent.

![M87*, Event Horizon Telescope](../images/img08_m87_eht_2019.jpg)

*Figure 21 — M87* : l'ombre du trou noir de 6,5 milliards de masses solaires, image de l'Event Horizon Telescope (2019). Les fausses couleurs codent la luminosité. Crédit : Collaboration EHT, CC BY 4.0, via ESO / Wikimedia Commons.*

![Sgr A*, Event Horizon Telescope](../images/img09_sgra_eht_2022.jpg)

*Figure 22 — Sagittarius A*, le trou noir au centre de la Voie lactée (Event Horizon Telescope, 2022). Crédit : Collaboration EHT, CC BY 4.0, via ESO / Wikimedia Commons.*

Ce sont des *reconstructions* à partir de données éparses, pas des photographies. Elles ne montrent pas l'horizon lui-même, ne testent pas le rayonnement de Hawking, et ne disent rien de l'entropie ni des micro-états.

**Les ondes.** Le 14 septembre 2015, les deux détecteurs LIGO ont enregistré GW150914 : deux trous noirs d'environ 36 et 29 masses solaires ont fusionné en un seul d'environ 62 masses solaires, de spin environ 0,67, en rayonnant environ 3 masses solaires d'énergie (Abbott et al., 2016 ; 410 Mpc). Le théorème de l'aire de Hawking dit que l'aire totale des horizons ne peut pas diminuer dans les processus classiques. Avec les valeurs centrales et en négligeant les spins initiaux, l'aire, exprimée en entropie $S/k_B$, passe de $2{,}2\times10^{80}$ à $3{,}5\times10^{80}$ : un facteur d'environ 1,57. Isi et ses collaborateurs (2021) ont estimé l'aire avant la fusion à partir de la spirale et après la fusion à partir de la phase d'amortissement (*ringdown*), et trouvé que les données sont en accord avec le théorème à environ 95 % de crédibilité, soit à peu près deux écarts-types, pour cet événement unique.

![GW150914](../images/img10_gw150914_strain.jpg)

*Figure 23 — Le signal de GW150914 (septembre 2015) dans les détecteurs de Hanford et de Livingston, comparé à la prédiction de la relativité générale. Les légendes de l'original sont en anglais. Crédit : Caltech/MIT/LIGO Laboratory, CC0, via Wikimedia Commons.*

**Ce qui est établi / ce qui ne l'est pas.** **[Physique]** la détection, les masses et les tailles d'anneau, avec leurs incertitudes. Un test statistique du théorème de l'aire à environ 2σ sur un seul événement est un indice, pas une preuve ; c'est un test d'un théorème *classique*. Rien ici ne sonde les états quantiques d'un trou noir. Nos aires sont une illustration calculée à partir des valeurs centrales.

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

*Figure 24 — La pyramide de 24 étages contient $1 + 4 + 9 + \cdots + 576 = 4900$ boulets, exactement de quoi faire un carré de côté 70. Démonstration humaine : annexe E.5.*

> **Exercice 6.0 — le code secret.** Numérotons les lettres : A = 1, B = 2, …, Z = 26. Trouver un prénom de six lettres tel que : les cubes de ses deux premières lettres aient pour somme le numéro du taxi de Hardy ; sa quatrième lettre soit le nombre de directions dans lesquelles vibre une corde bosonique ; et la somme de ses six lettres soit le côté du carré des boulets de canon. La réponse n'est pas dans l'annexe. Elle est au début du livre.
>
> **Exercice 6.1.** Développer $q\prod(1-q^n)^{24}$ jusqu'à $q^3$ et retrouver $\tau(2) = -24$, $\tau(3) = 252$.
>
> **Exercice 6.2.** Vérifier $\tau(6) = \tau(2)\tau(3)$ sachant que $\tau(6) = -6048$.

### Pour comprendre — $\tau(p)$ reste-t-il dans la borne de Deligne ?

**La question.** Ramanujan a conjecturé $|\tau(p)|\le 2p^{11/2}$ en 1916 ; Deligne l'a démontré en 1974. Quelle marge y a-t-il ?

Développons $\Delta = q\prod(1-q^n)^{24}$ : $\tau(1..6)=1,-24,252,-1472,4830,-6048$, et l'on a bien $\tau(6) = \tau(2)\tau(3)$. Nous avons calculé exactement $\tau(n)$ jusqu'à $n=3000$ (entiers de 20 chiffres au plus) et, pour les 430 nombres premiers $p\le3000$, le rapport $|\tau(p)|/(2p^{11/2})$.

Résultat : tous les rapports sont inférieurs à 1. Le plus grand est 0,959, pour $p = 103$. La moyenne des carrés des rapports est 0,238, proche de $1/4$. C'est ce que prédit la loi de Sato–Tate : en écrivant le rapport $\cos\theta$, l'angle $\theta$ se répartit avec une densité proportionnelle à $\sin^2\theta$, et la moyenne de $\cos^2\theta$ pour cette loi est $1/4$. Cette loi est un théorème pour des formes comme $\Delta$ (Barnet-Lamb, Geraghty, Harris et Taylor, 2011).

![La fonction tau de Ramanujan et la borne de Deligne](figures/f11_tau_deligne.svg)

*Figure 25 — À gauche : $\tau(n)/n^{11/2}$ pour $n \le 1000$ (premiers en rouge) ; aux nombres premiers, les valeurs restent entre $-2$ et $2$ (théorème de Deligne). À droite : histogramme de $\tau(p)/(2p^{11/2})$ pour les 669 premiers jusqu'à 5000, avec la densité de Sato–Tate. Les nombres cités dans le texte portent sur les 430 premiers jusqu'à 3000.*

Une autre relation relie $\tau$ aux nombres de Bernoulli. Ramanujan a trouvé $\tau(n)\equiv\sigma_{11}(n)\pmod{691}$, où $\sigma_{11}(n)=\sum_{d\mid n}d^{11}$. Nous l'avons vérifiée pour $n<300$. La raison est que 691 est le numérateur de $B_{12}=-691/2730$ : les chapitres 2 et 6 se rejoignent ici.

Enfin, un lien avec la physique : $1/\Delta$ compte les états de la corde bosonique (chapitre 6), donc la croissance des coefficients de $1/\Delta$ est la formule de Cardy avec $c=24$.

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** la multiplicativité (Mordell, 1917), la borne de Deligne [Deligne1974], la congruence modulo 691 et la loi de Sato–Tate. **[Lean ✓]** seulement le poids de $\Delta$, calculé à partir de ses exposants (`ramanujan_delta_weight`) ; rien de ce qui précède n'est démontré en Lean. L'échantillon de 430 nombres premiers est un indice, pas une preuve. On ignore aussi si $\tau(n)\neq0$ pour tout $n$ (question de Lehmer).

### Pour comprendre — Pourquoi la série de Ramanujan pour $\pi$ est si rapide

**La question.** Combien de chiffres de $\pi$ chaque terme d'une série donne-t-il ?

Comparons. La série de Leibniz $\pi = 4(1 - 1/3 + 1/5 - \cdots)$ est, après 1000 termes, fausse de $10^{-3}$ : trois chiffres pour mille termes. La série de Ramanujan (1914),

$$\frac1\pi=\frac{2\sqrt2}{9801}\sum_{k\ge0}\frac{(4k)!\,(1103+26390k)}{(k!)^4\,396^{4k}},$$

donne, avec 1, 2, 3, 4 termes, des erreurs de $7{,}6\times10^{-8}$, $6{,}4\times10^{-16}$, $5{,}7\times10^{-24}$, $5{,}2\times10^{-32}$ : huit chiffres par terme.

D'où vient ce 8 ? Le nombre $396^4 = 24\,591\,257\,856$ est presque exactement $e^{\pi\sqrt{58}} = 24\,591\,257\,752$, et le facteur $(4k)!/(k!)^4$ croît comme $256^k$ : $\log_{10}(396^4/256)=7{,}98$. La série de 1988 des frères Chudnovsky donne $\log_{10}(640320^3/1728)=14{,}18$ chiffres par terme, avec une quasi-coïncidence analogue ($e^{\pi\sqrt{163}}=262\,537\,412\,640\,768\,743{,}99\ldots$ contre $640320^3+744$). Un seul terme donne 14 chiffres (erreur $5{,}9\times10^{-14}$). Ces séries viennent d'équations modulaires : ce sont donc $\eta$ et les formes modulaires du chapitre 6 qui les rendent rapides. En pratique, pour obtenir mille chiffres il faut environ 125 termes de la série de Ramanujan, environ 71 de celle de Chudnovsky, et environ $10^{1000}$ de celle de Leibniz, nombre qu'aucun ordinateur n'atteindra jamais.

![Décimales de pi selon le nombre de termes](figures/f12_pi_series.svg)

*Figure 26 — Décimales exactes de $\pi$ selon le nombre de termes : Leibniz, Machin, Ramanujan (environ 8 par terme) et Chudnovsky (environ 14 par terme).*

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** la série est exacte (démontrée par les frères Borwein en 1987), et des séries de type Chudnovsky servent aux calculs record de décimales de $\pi$. Lean ne vérifie rien de cela ; le tableau d'erreurs est un calcul en arithmétique à 50 chiffres, qui est un indice pour les valeurs listées, pas une preuve pour tout $k$. Cette explication ne prétend pas que Ramanujan savait pourquoi : il a donné 17 séries sans démonstration.

---

## Chapitre 7 — Rogers–Ramanujan : de la fraction continue aux hexagones durs

**[Théorème]** Les identités de Rogers–Ramanujan :

$$\sum_{n \ge 0} \frac{q^{n^2}}{(1-q)\cdots(1-q^n)} = \prod_{n \ge 0} \frac{1}{(1-q^{5n+1})(1-q^{5n+4})},$$

et une seconde avec $q^{n^2+n}$ et les résidus $2, 3$ modulo 5. Leur quotient est la fraction continue

$$R(q) = \cfrac{q^{1/5}}{1 + \cfrac{q}{1 + \cfrac{q^2}{1 + \cdots}}},$$

dont Ramanujan donne, dans sa première lettre, la valeur

$$\cfrac{1}{1 + \cfrac{e^{-2\pi}}{1 + \cfrac{e^{-4\pi}}{1 + \cdots}}} = \left(\sqrt{\frac{5 + \sqrt5}{2}} - \frac{\sqrt5 + 1}{2}\right) e^{2\pi/5}.$$

C'est une de ces formules dont Hardy disait qu'elles « devaient être vraies ». Dans ce dépôt, cette valeur et sa compagne en $e^{-\pi}$ sont énoncées en Lean et vérifiées numériquement à 50 chiffres ; elles ne sont pas encore démontrées formellement.

**[Lean ✓]** Les deux identités, comme identités de séries formelles à coefficients entiers, sont démontrées dans ce dépôt (`rogers_ramanujan_one`, `rogers_ramanujan_two` ; le chemin et ses limites sont dans l'annexe G.4 ; une preuve à la main est dans l'annexe G.2). C'est l'identité elle-même, pas l'accord numérique ; l'énoncé pour un nombre $q$ avec $|q|<1$ et la valeur de la fraction continue ci-dessous ne sont pas couverts.

**Le lien physique.** **[Physique]** En 1980, Baxter résout exactement le modèle des « hexagones durs », un gaz sur réseau triangulaire où deux particules ne peuvent être voisines [Baxter1980]. Les identités de Rogers–Ramanujan apparaissent dans la solution. Les deux sommes sont aussi les caractères de la théorie conforme minimale de Lee–Yang, de charge effective $2/5$ — ce qui relie ce chapitre à la formule de Cardy : elle prédit une croissance en $2\pi\sqrt{n/15}$ (**[Lean ✓]** `cardy_lee_yang`, algèbre).

> **Exercice 7.1.** Vérifier la première identité jusqu'à l'ordre $q^6$.
>
> **Exercice 7.2.** Calculer numériquement les quatre premiers convergents de la fraction en $e^{-2\pi}$ et comparer au membre de droite ($\approx 0{,}998136$).

### Pour comprendre — Rogers–Ramanujan en chiffres, et le gaz d'hexagones durs

**La question.** Deux expressions très différentes sont égales : que dit cela, et quel rapport avec un gaz de particules ?

La première identité se lit comme un énoncé sur les partitions. À gauche, les partitions en parts qui diffèrent d'au moins 2 ; à droite, les partitions en parts $\equiv\pm1\pmod 5$. Pour $n=4$ : $\{4,\ 3+1\}$ d'un côté, $\{4,\ 1+1+1+1\}$ de l'autre, deux de chaque côté. Nous avons calculé exactement les deux dénombrements : ils coïncident pour tout $n\le100$ (pour $n=100$, les deux valent 74 040). Numériquement, pour $q=0{,}5$, la somme $\sum q^{n^2}/(q;q)_n$ et le produit $\prod(1-q^{5n+1})^{-1}(1-q^{5n+4})^{-1}$ valent tous deux 2,172668750849663656, à 20 chiffres ; pour $q=0{,}9$, tous deux valent 437,6694353760989.

![Dénombrements de Rogers–Ramanujan](figures/f19_rr_partitions.svg)

*Figure 27 — Deux dénombrements exacts et indépendants (partitions à parties d'écart au moins 2 ; partitions à parties congrues à 1 ou 4 modulo 5) coïncident pour $n = 1$ à $100$ ; à droite, le cas $n = 10$. Un indice fini, pas le théorème.*

Passons à la physique. Un *gaz d'hexagones durs* place des particules sur les sites d'un réseau triangulaire de sorte que deux particules ne soient jamais voisines. En 1980, Baxter a résolu ce modèle exactement, au sens du physicien ; les fonctions de Rogers–Ramanujan apparaissent dans la solution, et la valeur critique de l'activité (le réglage du nombre de particules) est $z_c=(11+5\sqrt5)/2=11{,}0902\ldots=\left(\tfrac{1+\sqrt5}{2}\right)^5$, la puissance cinquième du nombre d'or, égalité que nous avons vérifiée à 50 chiffres. Les nombres $z_c$ et $-1/z_c$ sont les racines de $z^2-11z-1=0$. Le point critique appartient à la classe d'universalité du modèle de Potts à trois états, de charge centrale $4/5$ [Physique] ; les sommes de Rogers–Ramanujan sont les caractères d'un autre modèle minimal, celui de Lee–Yang, de charge effective $2/5$, qui décrit la singularité à activité négative.

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** les identités de Rogers–Ramanujan (Rogers 1894, Ramanujan, Schur 1917). **[Lean ✓]** $\mathrm{Cardy}(c=2/5)=2\pi\sqrt{n/15}$ (`cardy_lee_yang`), pure algèbre. **[Lean ✓]** les deux identités, comme identités de séries formelles à coefficients entiers (`rogers_ramanujan_one`, `rogers_ramanujan_two` ; annexe G.4) ; une preuve à la main est dans l'annexe G. Pas en Lean : la forme à écarts au moins égaux à 2 (seule la forme `card_mod5_eq_sum_card_le` l'est), et l'énoncé pour un nombre $|q|<1$. **[Physique]** la solution de Baxter, exacte au sens du physicien, non formalisée. L'accord jusqu'à $n=100$ et pour deux valeurs de $q$ est un indice, pas la preuve ; la preuve est le théorème ci-dessus. Nous ne prétendons pas que le modèle des hexagones durs décrive une expérience particulière.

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

### Pour comprendre — À quelle vitesse croissent les coefficients d'une fonction thêta simulée ?

**La question.** La fonction $f(q)$ de Ramanujan a des coefficients de signes alternés : jusqu'à quelle taille montent-ils ?

$$f(q)=\sum_{n\ge0}\frac{q^{n^2}}{(1+q)^2\cdots(1+q^n)^2}=1+q-2q^2+3q^3-3q^4+3q^5-5q^6+7q^7-6q^8+6q^9-10q^{10}+12q^{11}-\cdots$$

Calculés exactement : le coefficient de $q^{50}$ est $-614$, celui de $q^{100}$ est $-18\,520$, celui de $q^{199}$ est $2\,548\,877$ ; le signe est $(-1)^{n-1}$. Comparons à la formule asymptotique de Dragonette et Andrews,

$$(-1)^{n-1}\,\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}} :$$

le rapport de la valeur exacte à la formule est 0,9993 pour $n=100$ et 1,00016 pour $n=199$.

L'exposant $\pi\sqrt{n/6}$ est la *moitié* de l'exposant $\pi\sqrt{2n/3}=2\pi\sqrt{n/6}$ des partitions, donc $|a(n)|$ se comporte à peu près comme $\sqrt{p(n)}$ : $p(100)\approx1{,}9\times10^{8}$ et $\sqrt{p(100)}\approx1{,}4\times10^{4}$, contre $|a(100)|=1{,}85\times10^{4}$.

![Croissance des coefficients de f(q)](figures/f18_mock_theta_growth.svg)

*Figure 28 — Les coefficients de la fonction thêta simulée $f(q)$ : signes alternés et croissance comparée à l'asymptotique de la dernière lettre (accord numérique, qui est un indice et non une preuve).*

*Simulée* (« mock ») veut dire ceci. Une forme modulaire se transforme exactement sous les symétries du demi-plan de Poincaré. $f(q)$ le fait presque, près des racines de l'unité, mais pas exactement. En 2002, Zwegers a montré qu'en lui ajoutant une correction construite sur une intégrale (l'« ombre »), on la rend modulaire. En théorie des cordes, Dabholkar, Murthy et Zagier ont montré en 2012 que les dégénérescences de certains trous noirs en quatre dimensions, de supersymétrie $N=4$, sont des coefficients de formes modulaires simulées. C'est un résultat *à l'intérieur* de la théorie des cordes, qui n'a pas de confirmation expérimentale.

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** l'asymptotique (Dragonette, Andrews), la théorie de Zwegers [Zwegers2002] et [BringmannOno2006], et [DMZ2012]. **[Lean ✓]** seulement des tables finies de coefficients, par exemple les relations d'ordre cinq de la page 19 jusqu'à 60 termes (`p019_05_mod_q60`), ni une identité ni l'asymptotique. Le rapport numérique est un indice, pas une preuve. Rien ici ne suggère que Ramanujan ait anticipé les trous noirs.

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

*Figure 29 — Écart entre l'expression de Ramanujan et le vrai coefficient. Tant que le point reste dans la bande, « l'entier le plus proche » est le bon. À partir de $n = 20$, les points sortent. Le cas $n = 36$ est démontré en Lean ; la démonstration humaine est en annexe E.8.*

> **Pour Alexis.** Même Ramanujan s'est trompé, et ce n'est pas grave du tout. Sa formule marchait pour les dix-neuf premiers nombres, alors il l'a écrite comme si elle marchait toujours. La machine de ton père a trouvé l'endroit exact où elle casse. Et le plus beau : la même idée, corrigée, a donné à Hardy et Ramanujan une formule bien meilleure. Une erreur qu'on regarde en face devient une découverte.

**Deux leçons de formalisation.**

1. *Une série conditionnellement convergente n'est pas une « somme infinie » pour la machine.* La série de Bauer converge, mais pas absolument. En Lean, la somme infinie d'une telle famille réelle vaut $0$ par convention ; notre premier énoncé était donc faux, alors que la formule est vraie. Il a fallu l'énoncer comme limite des sommes partielles.
2. *Un signe « = » de Ramanujan n'est pas toujours une égalité.* Plusieurs de ses formules sont des équivalents asymptotiques. Formaliser, c'est d'abord décider ce que la phrase veut dire.

**État d'ensemble.** Le dépôt n'est pas « certifié » : la plupart des énoncés tirés des lettres restent sans preuve formelle, et certaines lectures de pages peu lisibles demandent un œil humain. Le détail est dans `docs/elenchus/AUDIT_2026-11-29.md`.

### Pour comprendre — Comment lire une page du carnet perdu, et le registre

**La question.** Que disent exactement les tableaux du livre et les théorèmes Lean au sujet d'une page que Ramanujan a écrite en 1919-1920 ?

Le carnet perdu a été retrouvé en 1976 par George Andrews, parmi des papiers de la bibliothèque du Trinity College, à Cambridge. Le fac-similé de Narosa compte 133 pages, utilisées ici.

![La bibliothèque Wren, Trinity College](../images/img04_wren_library.jpg)

*Figure 30 — La bibliothèque Wren de Trinity College, Cambridge (photographie vers 1870). Le carnet perdu a été retrouvé en 1976 parmi des papiers de la bibliothèque de Trinity College. Crédit : Photographe pour William Winfield, domaine public, via Wikimedia Commons.*

Voici la chaîne ; la figure 31 montre deux extraits de manuscrits annotés par programme. (1) La photographie est lue par deux lecteurs IA indépendants, qui transcrivent chaque énoncé. (2) Chaque énoncé devient une entrée du *registre*, avec un identifiant comme `p049-05`. (3) S'il s'agit d'une identité de séries formelles, on développe les deux côtés en arithmétique rationnelle exacte et l'on compare les 60 premiers coefficients. (4) Pour certains, Lean énonce et démontre le fait fini.

![Deux extraits de manuscrits annotés](figures/f23_manuscript_pages.svg)

*Figure 31 — Deux extraits de manuscrits, avec des annotations tracées par programme : un signe réécrit (Carnet perdu, p. 13) et un chiffre ambigu (lettres, p. 75). Les images sont reproduites avec l'autorisation de l'auteur (annexe H) ; les lectures qui fondent les annotations ont été faites par des agents IA.*

Le registre contient 1514 entrées : 812 vérifiées, 35 désaccords (26 jugés être des lapsus de la page, 9 lectures laissées ouvertes) et 667 énoncés qui ne sont pas des identités de séries (tables, asymptotiques, prose).

![Le registre en chiffres](figures/f22_notebook_ledger.svg)

*Figure 32 — Le registre des 133 pages du Carnet perdu : entrées vérifiées, en désaccord ou non vérifiées, par page et par type d'énoncé (1514 entrées en tout).*

« Concorde à 60 termes » signifie exactement : deux séries ont les mêmes 60 premiers coefficients. Cela appuie une lecture ; cela ne prouve rien. Exemples de ce que consigne le registre : à la page 49, deux cases, $u_{98}$ et $v_{94}$, diffèrent des valeurs calculées ; à la page 58, la ligne de $n=21$ telle qu'encrée est fausse (`crank_21_inked_false`).

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** des faits finis seulement, entre autres `crank_at_one`, `rrU_table`, `e6InvCoeff_twelve`. Aussi **[Lean ✓]** : les 506 cases lisibles de la transcription des tables de restes des pages 87–89 (`lostNotebook_partition_residues_card` ; annexe G.4) : chaque reste de $p(n)$ listé est le bon. C'est un énoncé sur les nombres, pas sur ce que montre le manuscrit. Les lectures ont été faites par des agents IA et aucun humain n'a relu ces transcriptions. Trois niveaux doivent rester séparés : lecture, vérité, preuve. Nous ne revendiquons aucune nouveauté : nous ne savons pas si les lapsus que nous signalons ont déjà été notés, ce qui veut seulement dire que nous n'avons pas pu lire les volumes de référence.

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
| coefficients $[q^n]\,(1/E_6)$ pour $n = 0,\dots,12$, avec $[q^{12}]\,(1/E_6) = 524663917940510191509934144603104$ (carnet perdu, p. 104) | `e6InvCoeff_table`, `e6InvCoeff_twelve` | `Elenchus/LostNotebook/FourthPowersAndE6.lean` | [Lean ✓] (fini) |
| $\mu^4 + \nu^4 + (\mu+\nu)^4 = 2(\mu^2+\mu\nu+\nu^2)^2$ (p. 94) | `fourth_powers_identity` | idem | [Lean ✓] |
| 79 n'est pas somme de 18 puissances quatrièmes | `seventyNine_not_sum_18_fourth_powers` | idem | [Lean ✓] |
| Coefficients du crank $\lambda_1,\dots,\lambda_{21}$ tels qu'écrits p. 58 ; la ligne $n=21$ telle qu'encrée est **fausse** | `crank_1`, …, `crank_21`, `crank_21_inked_false` | `Elenchus/LostNotebook/CrankCoefficients.lean` | [Lean ✓] (fini) |
| Coefficients $u_n, v_n$ du produit de Rogers–Ramanujan, $n \le 100$ ; $u_{98}$ et $v_{94}$ diffèrent des valeurs encrées | `rrU_table`, `rrV_table`, `rrU_inked_iff`, `rrV_inked_iff` | `Elenchus/LostNotebook/RRFractionCoefficients.lean` | [Lean ✓] (fini) |
| Relations thêta simulées d'ordre 5 de la p. 19, 60 premiers coefficients | `p019_05_mod_q60`, `p019_06_mod_q60`, … | `Elenchus/LostNotebook/MockThetaOrder5.lean` | [Lean ✓] (60 termes, pas l'identité) |
| Page 75 (2), cas $x = 1,\dots,6$ | `ono75_item2_case_one`, …, `ono75_item2_case_six` | `Elenchus/Candidates/RamanujanOno75.lean` | [Lean ✓] (cas particuliers) |
| Page 73 (8), lecture littérale : **fausse** | `ramanujan73_item8_literal_false` | `Elenchus/Candidates/RamanujanOno73.lean` | [Lean ✓] (réfutation) |
| Identités de Rogers–Ramanujan comme séries formelles sur $\mathbb Z$ (somme = limite de produits finis) | `rogers_ramanujan_one`, `rogers_ramanujan_two` | `Elenchus/LostNotebook/RogersRamanujan.lean` | [Lean ✓] (séries formelles ; hors de `DualScale.lean`) |
| Théorème $q$-binomial ; identité polynomiale de Schur–Andrews ; produit triple de Jacobi fini au module 5 | `qb_thm`, `L0_eq_Fa`, `L1_eq_Fa`, `jtp_fin` | idem | [Lean ✓] |
| Nombre de partitions en parties $\equiv\pm1 \pmod 5$ comme somme sur $k$ de partitions de $N-k^2$ en parties $\le k$ | `coeff_RR1prod`, `card_mod5_eq_sum_card_le` | idem | [Lean ✓] (pas la forme « écarts $\ge 2$ ») |
| Tables de restes de $p(n)$, pages 87–89 : les 506 cases lisibles de la transcription | `page87_cells`, `page88_cells`, `page89_cells`, `lostNotebook_partition_residues_card` | `Elenchus/LostNotebook/PartitionResidues.lean` | [Lean ✓] (fini ; ne dit rien du manuscrit lui-même) |
| $5\mid p(5n+4)$, $7\mid p(7n+5)$, $11\mid p(11n+6)$ pour les indices jusqu'à 250 | `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250` | idem | [Lean ✓] (fini) |
| $5\mid p(5n+4)$ et $7\mid p(7n+5)$ pour tout $n$, sans hypothèse | `ramanujan_mod5`, `ramanujan_mod7` (avec `jacobi_cube`, `euler_partSeries_mul`) | `Elenchus/Autoresearch/RamanujanCongruences.lean`, `JacobiCube.lean` | [Lean ✓] (annexe J) |
| $5\mid p(5n+4)$ pour tout $n$, *sous* les identités d'Euler et du cube de Jacobi (ancien, dépassé) | `ramanujan_mod5_of_euler_jacobi` (avec `frob5`, `five_dvd_of_pent_tri`) | `Elenchus/LostNotebook/PartitionMod5.lean` | [Lean ✓] (conditionnel ; conservé comme historique) |

Pour vérifier soi-même, depuis `dualscale/lean` : `lake build DualScale.Physics.RamanujanBridge`, puis `#print axioms` sur le théorème choisi. On doit lire seulement `propext`, `Classical.choice`, `Quot.sound`.

Les trois modules `RogersRamanujan`, `PartitionResidues` et `PartitionMod5` (les six dernières lignes des tableaux Lean de ce chapitre et de l'annexe F) ne sont pas importés par `DualScale.lean` : compiler chacun avec `lake env lean DualScale/Elenchus/LostNotebook/<fichier>.lean` (de une à six minutes).

### Pour comprendre — Un fil à travers tout le livre

**La question.** Y a-t-il ici une histoire, ou onze ? Il y en a une, et elle tient sur une carte.

![La carte des concepts du livre](figures/f21_concept_map.svg)

*Figure 33 — Le fil du livre, d'Euler à Cardy et aux fonctions thêta simulées, avec les chapitres concernés. Les flèches pleines sont des énoncés étiquetés du livre ; les flèches pointillées sont des interprétations.*

Lisez la carte de gauche à droite. Compter des objets avec une variable $q$ donne les nombres de partitions (chapitre 4) et, par inversion, la fonction $\eta$ (chapitre 6). Le même $\eta$ porte le nombre 24 et l'exposant $1/24$, qui est la valeur de point zéro $\tfrac12\zeta(-1)$ du chapitre 3, où les nombres de Bernoulli du chapitre 2 donnent les valeurs de $\zeta$. L'invariance modulaire de $\eta$ produit ensuite la croissance du nombre d'états, la formule de Cardy (chapitre 5), et avec elle l'exposant de Hardy–Ramanujan. Les sommes de Rogers–Ramanujan (chapitre 7) et les fonctions thêta simulées (chapitre 8) sont deux autres familles de séries en $q$ qui rencontrent la même physique. Le chapitre 9 est le banc d'essai de toute la chaîne.

**Où apparaît chaque objet.**

| Objet | Chapitres | Théorèmes Lean qui existent | Sens physique |
|---|---|---|---|
| $\eta$ | 3.2, 5, 6, 8 | `ramanujan_delta_weight`, `ramanujan_delta_cEff`, `partition_cEff` (arithmétique sur les exposants, pas la modularité) | $1/\eta$ : états d'un boson ; $1/\eta^{24}$ : la corde bosonique ; $q^{1/24}$ : énergie de point zéro |
| $\theta$ | 9, E.8, ann. F | `ono75_item7_nearest_integer_literal_false` (coefficients de $1/\theta$) ; aucun théorème sur la modularité de $\theta$ | $\sum q^{n^2}$ est la trace du noyau de la chaleur sur un cercle |
| partitions | 4, 5.2, 7, E.4, ann. F | `cardy_c1_eq_hardy_ramanujan`, `crank_at_one`, `rrU_table`, `rogers_ramanujan_one`, `ramanujan_mod5_upto250`, `ramanujan_mod5`, `ramanujan_mod7` (tout $n$, ann. J) | états d'un boson au niveau $n$ ; entropie |
| $\zeta$ | 2, 3, 5.4, 9 | `zeta_neg_one`, `zeta_neg_three`, `ramanujan67_zeta_natural_sum_proof`, `ramanujan67_zeta_cube_sum_proof`, `hurwitz_half_neg_one`, `ono70_hasSum_zeta_eight`, `stefan_boltzmann_constant` | $\zeta(-3)$ : Casimir ; $\zeta(-1)$ : cordes ; $\zeta(4)$ : rayonnement thermique ; $\zeta(2)$ : le $\pi$ de Hardy–Ramanujan |
| Bernoulli | 2, 3.2, ann. A, explication sur $\tau$ | aucun par son nom ; utilisés dans les preuves `ramanujan67_*` par la formule de Mathlib | les coefficients derrière les énergies du vide |
| formes modulaires | 6, 8, 10 | `ramanujan_delta_weight` (comptabilité du poids seulement), `e6InvCoeff_twelve` (coefficients de $1/E_6$, pas la modularité) | invariance de la fonction de partition des cordes ; formule de Cardy ; modularité simulée des trous noirs |

**Dictionnaire des notations.** Symboles dont le sens change d'un chapitre à l'autre ; la colonne de droite donne la convention utilisée dans les explications.

| Symbole | Sens dans le livre | Convention dans les explications |
|---|---|---|
| $q$ | nome $e^{2\pi i\tau}$ et variable formelle (chap. 4, 6, 7, 8) ; fréquence de gène $q=1-p$ (chap. 1, E.9) | $q$ est la variable des séries ; la fréquence de gène seulement au chap. 1 |
| $x$ | variable de l'intégrale de Planck (5.4) ; variable de la série $1/(1-2x+2x^4-\cdots)$ (9, E.8) ; seconde variable du crank, entier de la page 75 (F) ; variable des pages 26 à 57 du carnet | $x$ est une variable muette, toujours définie là où elle sert |
| $\varphi$, $\psi$ | non utilisés aux chapitres 1 à 11 ; dans le carnet, $\varphi(q)=\sum q^{n^2}$, fonctions thêta simulées $\phi_3,\phi_0,\dots$, et plus de dix autres sens (le dictionnaire de `MATHEMATICS.md` les liste) | jamais sans précision |
| $E_k$ | séries d'Eisenstein $E_4,E_6$ (chap. 10, F) ; énergie $E$ (3.1, E.7) | $E_k$ seulement avec un indice |
| $p(n)$ | nombre de partitions (chap. 4) ; fréquence de gène $p$ (chap. 1) ; nombre premier $p$ dans $\tau(p)$ (chap. 6) ; $p_n$ coefficient de $1/E_6$ (chap. 10, F.2) | $p(n)$ est le nombre de partitions ; les coefficients de $1/E_6$ s'écrivent $[q^n]\,1/E_6$ |
| $c$ | charge centrale (5.2, glossaire) ; vitesse de la lumière (3.1, 5.4) ; coefficient $c_n$ (E.8) | charge centrale $c$ ou $c_{\text{eff}}$ ; vitesse de la lumière seulement dans $\hbar c$ |
| $D$ | dimension de l'espace-temps (3.3, D.4) ; la fonction $D$ de la page 20 du carnet | $D$ est une dimension |
| $a$ | constante d'ordre normal (3.3) ; $a_k=x^k+x^{-k}$ (F.3) ; $a^3+b^3$ (1, E.1) ; paramètre de Hurwitz | la distance entre plaques est $d$ (3.1) ; $a$ est la constante d'ordre normal |
| $\tau$ | variable modulaire complexe (chap. 6) ; fonction $\tau(n)$ de Ramanujan | $\tau$ sans argument est la variable ; $\tau(n)$ est la fonction |

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** les théorèmes nommés dans le premier tableau existent et se compilent dans les modules cités au chapitre 10 ; ils sont finis ou algébriques. La carte est une *organisation* du livre, pas un théorème : les flèches en tirets sont des interprétations. Rien n'y suggère que Ramanujan ait voulu ou prévu les lectures physiques.

---

## Chapitre 11 — Projets pour étudiants

Classés du plus accessible au plus ambitieux. Chacun est un vrai problème ouvert *pour ce dépôt*. (Ce livre a onze chapitres. Ce n'est pas un hasard, et quelqu'un sait pourquoi.)

1. **Démontrer la densité $3/\pi^2$** (`ono70_item2a_density`). Il faut la densité $6/\pi^2$ des entiers sans facteur carré et le fait que $\sum_{n \le N}\mu(n) = o(N)$, équivalent au théorème des nombres premiers.
2. **Démontrer la série de Bauer** comme limite de sommes partielles.
3. **Modulo $11$ pour tout $n$** en Lean. Les congruences modulo $5$ et $7$ sont maintenant démontrées pour tout $n$ (annexe J) ; modulo $11$ ne l'est pas : il n'existe que l'énoncé fini jusqu'à l'indice $250$. Le matériel à la main des annexes G.3 et J ne s'étend pas à $11$.
4. **Rogers–Ramanujan, la forme combinatoire.** Démontrer en Lean que les partitions en parties d'écart au moins $2$ et les partitions en parties $\equiv\pm1 \pmod 5$ sont équipotentes, par la bijection de codage des écarts (l'étape manquante après `card_mod5_eq_sum_card_le`) ; puis l'énoncé analytique pour $|q|<1$.
5. **Formaliser la borne supérieure de Hardy–Ramanujan** : $\ln p(n) \le \pi\sqrt{2n/3}$. Preuve élémentaire d'Erdős par la série génératrice.
6. **Un vrai pont micro-macro.** Définir l'entropie microscopique $\ln p(n)$ et démontrer $\ln p(n) \sim \pi\sqrt{2n/3}$ : ce serait la formule de Cardy pour $c = 1$, démontrée et non plus définie.
7. **La valeur $R(e^{-2\pi})$** en Lean : demande la transformation modulaire de $\eta$.
8. **Lier les sommes de Dedekind à la formule de Rademacher** : le multiplicateur de la série exacte de $p(n)$.
9. **Relier ces résultats aux autres bibliothèques Lean publiques du même auteur** : valeurs de $\zeta$ aux entiers pairs et intégrale de Bose (physique des fluides quantiques), invariance $SL_2(\mathbb Z)$ de réseaux de charges, arithmétique des quotients d'êta. Un paquet commun « Casimir – point zéro – Stefan–Boltzmann » en serait le premier fruit.

---

## Interlude — La chasse au trésor du carnet perdu

> *Une carte sans légende, un coffre parfois vide, quelques pièces qui se révèlent fausses : c'est ainsi que l'on lit un carnet qu'un mort a laissé dans une bibliothèque.*

Toute histoire de trésor commence par une carte. La nôtre commence par une liasse de feuilles volantes dans une bibliothèque de Cambridge, et elle se termine — elle ne se termine pas tout à fait — par un registre de 1514 lignes, une poignée de théorèmes vérifiés par une machine, et la liste des endroits où nous n'avons rien trouvé. Cet interlude raconte l'expédition comme elle s'est déroulée : ce que nous avons emporté, ce que nous avons déterré, ce qui s'est révélé être du plomb doré. Il est écrit comme un récit d'aventures, mais chaque affirmation y porte une étiquette, et les étiquettes sont les règles du jeu (elles sont expliquées dans l'Avant-propos : **[Lean ✓]**, **[Théorème]**, **[Physique]**, **[Conjecture]**, **[Faux]**, **[Calculé]**).

Un avertissement, avant de quitter le port. Les pages ont été *lues* par des agents d'IA, deux lecteurs par page, et **aucun humain n'a lu ces transcriptions**. Quand nous écrivons « la page dit », il faut entendre « nos lecteurs ont vu ». Une carte au trésor recopiée par un copiste nerveux reste une carte, mais on ne parie pas sa vie sur un chiffre.

> **Pour Alexis.** Un chasseur de trésors ne dit jamais « je l'ai trouvé » avant d'avoir creusé. Et quand le coffre est ouvert, il ne dit pas « c'est de l'or » avant d'avoir mordu la pièce. Ce chapitre a une règle : on creuse, puis on mord, et on écrit lequel des deux on a fait.

### 1. La carte

**Les feuilles.** Au printemps 1976, le mathématicien américain George Andrews, en visite à Cambridge, trouva dans la Wren Library de Trinity College une liasse de pages de la main de Ramanujan, au milieu des papiers de G. N. Watson. Elle était arrivée à Cambridge à partir des papiers de Robert Rankin, qui avait rassemblé des fragments de Ramanujan ; le détail du cheminement de la liasse varie légèrement selon les récits (l'article de Wikipédia sur le carnet et la présentation par Springer des volumes d'Andrews et Berndt s'accordent sur l'essentiel ; l'un des deux parle de 138 pages). On l'appelle le *carnet perdu*, bien que ce ne soit pas un carnet mais des feuilles volantes, écrites durant la dernière année de sa vie, après son retour en Inde (récit usuel, que nous n'avons pas confronté à une source primaire). La plupart de leur contenu concerne les $q$-séries et les *fonctions thêta factices* (*mock theta functions*). Les feuilles ont été publiées en fac-similé par Narosa en 1988 (*The Lost Notebook and Other Unpublished Papers*), et Andrews et Berndt leur ont depuis consacré un commentaire en plusieurs volumes.

**Ce que nous avons relu.** Nous avons travaillé sur le fac-similé de Narosa, qui compte, dans notre numérotation, **133 pages**, parmi lesquelles des lettres, des feuilles volantes et quelques pages imprimées (les pages 91, 92 et 133 sont imprimées, non manuscrites). À côté, **huit pages de lettres** que Ramanujan envoya à Hardy. Chaque page a été lue par un lecteur IA, puis relue sur l'image par un second, et chaque énoncé testable a reçu un calcul exact.

*(Voir la figure 31 plus haut.)*

**La forme du territoire.** La carte est un registre, une ligne par énoncé, avec un statut :

- **vérifié jusqu'à $N$** : les deux membres, tels que lus, développés en arithmétique rationnelle exacte, coïncident sur leurs 60 premiers coefficients ;
- **désaccord** : ils diffèrent quelque part. Soit la lecture est fausse, soit la page l'est ;
- **non vérifié** : l'énoncé n'est pas une identité de séries (une table, une définition, une intégrale, un griffonnage) ou n'a pas pu être lu assez bien.

En chiffres : **1514 lignes — 812 vérifiées, 35 désaccords, 667 non vérifiées.** Dans 1413 lignes le second lecteur était d'accord avec le premier ; 68 ont été corrigées, 23 ajoutées, 10 contestées. Ces comptes viennent du résumé du registre généré par nos scripts (`LEDGER_SUMMARY`). Et première règle des chasseurs de trésors : *60 coefficients qui coïncident soutiennent une lecture et ne prouvent rien.* Deux séries différentes peuvent coïncider sur 60 termes.

*(Voir la figure 32 plus haut.)*

### 2. La besace : quatre outils et quatre moteurs

Une expédition vit ou meurt de son équipement. La nôtre avait quatre outils.

1. **Le registre en arithmétique exacte.** Chaque série est développée avec des entiers et des fractions, jamais avec des nombres flottants. Une identité vérifiée n'est pas « numériquement proche » : elle est égale, coefficient par coefficient, jusqu'à l'ordre testé.
2. **Lean.** Quand un énoncé est fini et précis, nous demandons à un assistant de preuve de le confirmer. Le noyau de Lean est un douanier incorruptible : il ne lit pas l'encre, il lit l'énoncé que nous avons tapé, et il est d'accord ou non. **[Lean ✓]** s'attache toujours à l'énoncé exact, jamais à ce qu'il suggère.
3. **Le second lecteur.** Chaque désaccord a été relu sur l'image par un second lecteur IA, qui a parfois corrigé le premier (68 fois) et parfois l'a contesté (10 fois).
4. **La littérature.** Chaque fois que possible, un résultat a été comparé à la source publiée qui l'énonce. Dans le vocabulaire de nos fichiers : *apparié* (nous avons lu la formule dans la source et comparé), *attribué* (nous avons trouvé une source sur le sujet exact mais n'avons pas comparé la formule), *de mémoire seulement*.

Et la carte vient avec une légende : *quatre moteurs* qui expliquent, à eux seuls, la plupart des pages (c'est le chapitre unificateur de `MATHEMATICS`).

- **Le produit triple de Jacobi** — une série thêta égale un produit. C'est le moteur derrière $\varphi$, $\psi$, $f(a,b)$ et le théorème des nombres pentagonaux.
- **Le produit quintuple** — une seconde formule de produit, de degré cinq, qui alimente les identités de niveau 5.
- **La transformation de Heine et les paires de Bailey** — elles échangent une série à paramètre contre une autre ; c'est là que sont placées les familles de « transformations à deux et trois paramètres » des pages 1 à 16 et 30 à 42 (par attribution : aucune entrée n'a été dérivée ici de ces outils).
- **La transformation modulaire — et ce qui échoue.** Un quotient d'êta se transforme joliment sous $\tau\mapsto -1/\tau$. Une fonction thêta factice, non : elle est presque modulaire, et l'écart est précisément ce qui la rend intéressante.

*(Voir la figure 33 plus haut.)*

### 3. Les trésors : dix coffres

Nous avons ouvert les coffres dans l'ordre des pages. Pour chacun : l'indice sur la page, la clé (comment nous avons vérifié), ce qu'il y avait dedans, et, s'il y en a un, le piège.

#### Coffre 1 — La page du crank (page 58)

**L'indice.** La page 58 développe le produit $\prod_{k\ge1}\frac{1-q^k}{(1-xq^k)(1-q^k/x)}$ jusqu'à $q^{21}$. Le coefficient de chaque $q^n$ est un polynôme symétrique en $x$, et Ramanujan l'écrit comme un *produit de petits facteurs* en les quantités $a_k = x^k+x^{-k}$. Personne n'avait encore défini le *crank* d'une partition : cela viendra en 1988 (Andrews et Garvan, *Bulletin of the AMS*), après une idée de Dyson en 1944 (*Eureka*). La page contient la série génératrice d'un objet qui n'existait pas encore.

**La clé.** En Lean, un polynôme symétrique est une liste d'entiers, et le produit suit la règle $a_ia_j = a_{i+j}+a_{|i-j|}$.

**Dedans.** Les théorèmes `crank_1`, …, `crank_21` disent que le coefficient calculé à partir de la définition égale le produit écrit sur la page. Deux recoupements ancrent la définition : en $x=1$ les coefficients sont les nombres $p(n)$ (`crank_at_one`), et ils satisfont la récurrence de la dérivée logarithmique (`crank_logDeriv`, pour $n\le21$). **[Lean ✓]** (énoncés finis).

**Le piège.** Pour $n=21$, la page, telle qu'encrée, est fausse : `crank_21_inked_false`. Sur un agrandissement, le cinquième facteur est encré $(a_5+a_4+a_2+a_1+1)$, sans $a_3$. Avec $a_3$ rétabli, l'identité est exacte. Un lapsus de plume, ou une ligne serrée contre le bord inférieur de la page ? Les deux sont possibles ; le théorème Lean dit seulement que la ligne telle qu'encrée n'est pas le coefficient (les termes constants valent 44 et 48). **[Faux]** pour la ligne telle qu'encrée.

> **Pour Alexis.** Imagine qu'une carte au trésor contienne une erreur d'un caillou : « dix pas depuis le chêne » aurait dû être « onze ». La carte reste merveilleuse. Le trésor est toujours là, un pas plus loin. Et la machine peut dire exactement quel pas était faux.

*(Voir la figure 15 plus haut.)*

#### Coffre 2 — Les tables de la page 61 : les nombres barrés

**L'indice.** La page 61 contient neuf listes d'entiers $n$ : les valeurs pour lesquelles le coefficient $\lambda_n$ de la série du crank vaut $0$, $1$, $-1$, … modulo un petit polynôme. Ramanujan les a écrites sans commentaire. Ce sont des brouillons de neuf des dix tables étudiées par Berndt, Chan, Chan et Liaw (2005).

**La clé.** Nous avons calculé $\lambda_n$ exactement jusqu'à $n=320$ et comparé (l'étude publiée allait jusqu'à $n=500$). Les listes de la page portent les conditions modulo $a_2$ et modulo $a_1-1$.

**Dedans.** Les effectifs des listes coïncident avec les effectifs publiés (47, 27, 27, etc.), avec trois exceptions qui font tout l'intérêt. D'abord, dans la liste des $n$ tels que $\lambda_n=-1$, **le nombre 214 manque** (190 est suivi directement de 222), et l'étude publiée note la même omission. **[Calculé]**

**Le cadeau.** Dans deux des listes, Ramanujan avait écrit des nombres puis les avait barrés : 115, 123, 139, 155 dans l'une, 17 et 23 dans l'autre. Le calcul complet montre que **les nombres barrés étaient corrects** : ils appartiennent aux listes. Ramanujan a écrit un énoncé vrai, a douté, et l'a rayé. Nous ne savons pas pourquoi. **[Calculé]** (une constatation sur l'encre, non sur sa pensée).

#### Coffre 3 — La table de la fraction continue : deux cases fausses sur deux cents

**L'indice.** La page 49 tabule les coefficients $u_n$ et $v_n$, pour $n=1$ à $100$, de la fraction continue de Rogers–Ramanujan et de son inverse. Ce sont des nombres qui croissent en alternant de signe, et la table en compte deux cents.

**La clé.** Les coefficients sont ceux de produits infinis ; en Lean, `rrU_table` et `rrV_table` les donnent tous pour $n\le100$ (la troncature du produit est démontrée exacte).

**Dedans.** Toutes les cases sont correctes sauf deux. L'encre porte $u_{98}=-59$ là où le coefficient exact est $-58$ (une boucle fermée à hampe droite : pas un chiffre surchargé, disent nos lecteurs), et $v_{94}=-123$ là où le coefficient est $-137$. Les théorèmes `rrU_inked_iff` et `rrV_inked_iff` disent que $u_{98}$ et $v_{94}$ sont les *seules* cases de la table où la valeur encrée diffère de la vraie. Ces deux cases corrigées, les 60 coefficients testés coïncident. **[Lean ✓]** (fini ; portant sur la lecture des cases).

**Le piège.** Un lecteur qui voudrait croire que Ramanujan ne se trompait jamais serait tenté de « relire » 59 comme 58. Notre second lecteur a refusé : l'encre ne le permet pas. Une lecture choisie parce qu'elle fait coïncider le calcul n'est pas une preuve pour le glyphe.

> **Pour Alexis.** Deux erreurs sur deux cents nombres, calculés au crayon, sans calculatrice. Si tu faisais deux erreurs sur deux cents multiplications, ton professeur serait stupéfait.

#### Coffre 4 — Les deux identités qui ont donné son nom à la fraction

**L'indice.** La fraction continue des pages 46 à 50 est construite à partir des deux fonctions de Rogers–Ramanujan
$$G(q)=\sum_{n\ge0}\frac{q^{n^2}}{(q;q)_n},\qquad H(q)=\sum_{n\ge0}\frac{q^{n^2+n}}{(q;q)_n}.$$
Leur quotient, avec le facteur $q^{1/5}$, est la fraction continue. Les identités $G(q)=1/(q,q^4;q^5)_\infty$ et $H(q)=1/(q^2,q^3;q^5)_\infty$ sont la clé de voûte : les entrées $B$ et $C$ de la page 20 deviennent $f(-q^5)G$ et $f(-q^5)H$.

**La clé.** Une preuve. L'Annexe G démontre la première identité à la main ; le dépôt démontre les deux en Lean.

**Dedans.** **[Lean ✓]** `rogers_ramanujan_one` et `rogers_ramanujan_two`, dans l'anneau des séries formelles sur $\mathbb Z$, sans `sorry`, sans axiome ajouté (fichier `Elenchus/LostNotebook/RogersRamanujan.lean`, environ 1700 lignes, Mathlib seul). La route est l'autre route classique, par une identité finie entre polynômes (le théorème $q$-binomial `qb_thm`, l'identité de Schur sous la forme d'Andrews `L0_eq_Fa`, `L1_eq_Fa`, un produit triple de Jacobi fini `jtp_fin`), puis un passage à la limite coefficient par coefficient. Le même fichier dénombre : le nombre de partitions de $N$ en parts $\equiv\pm1\pmod5$ égale $\sum_k$ (partitions de $N-k^2$ en parts $\le k$) (`card_mod5_eq_sum_card_le`).

**Ce que le coffre ne contient pas.** La forme combinatoire « parts différant d'au moins 2 » n'est pas démontrée en Lean ; la forme analytique pour $|q|<1$ non plus. Et les trois modules de cette édition ne sont pas importés par le fichier principal de la bibliothèque, si bien que l'intégration continue ne les compile pas. Ils ont été compilés à la main.

*(Voir la figure 27 plus haut.)*

#### Coffre 5 — Les fonctions thêta factices d'ordre 5 (pages 19 à 23)

**L'indice.** La page 19 énonce des relations comme
$$\sum_{n\ge0}\frac{q^{n^2}}{(-q;q)_n}=\frac{\sum_{m\in\mathbb Z}(-1)^mq^{5m^2}}{(q,q^4;q^5)_\infty}-2\Phi(q^2),\qquad \Phi(q)=-1+\sum_{n\ge0}\frac{q^{5n^2}}{(q;q^5)_{n+1}(q^4;q^5)_n}.$$
Elles relient une série « factice » à un quotient de fonctions thêta et à une seconde série $\Phi$ de la même famille.

**La clé.** Développement exact à 60 termes (**[Calculé]**) ; comparaison avec l'équation (0.1) de l'article de Hickerson et Mortenson de 2014, où le même énoncé figure ; et, en Lean, égalité des 60 premiers coefficients (`p019_05_mod_q60`, `p019_06_mod_q60`, `p019_03_mod_q60`, `p019_04_mod_q60`, `p060_03_id_mod_q60`).

**Dedans.** La page énonce ce qui est devenu les *conjectures des fonctions thêta factices*, démontrées par Hickerson (*Inventiones Mathematicae*, 1988), et par une autre méthode par Folsom (2008). Les énoncés avaient aussi été montrés équivalents entre eux par Andrews et Garvan (1989). **[Théorème]** (publié). En Lean, seulement les 60 premiers coefficients : **[Lean ✓]** *(60 termes, pas l'identité)*.

**Le piège.** Dans cette famille, le symbole $\phi$ désigne *des fonctions différentes selon les pages* : $\phi_6$ page 13, $\phi_{10}$ page 9, $1+\Phi$ page 18, $\Phi$ page 20 (les indices et les majuscules sont de nous, non de la page). Un lecteur qui l'oublie démontre des théorèmes faux avec des symboles vrais.

#### Coffre 6 — La dernière lettre : ordre 3, ordre 7 et la loi de croissance

**L'indice.** Dans la dernière lettre, Ramanujan définit des fonctions comme $f(q)=1+\frac{q}{(1+q)^2}+\frac{q^4}{(1+q)^2(1+q^2)^2}+\cdots$ et affirme que le coefficient de $q^n$ dans $f(q)$ est, à une exponentielle plus petite près,
$$(-1)^{n-1}\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}}.$$
Il ajoute des relations comme $2\phi(-q)-f(q)=f(q)+4\psi(-q)=$ un quotient de fonctions thêta.

**La clé.** Développement exact des deux membres des relations à 60 termes (`p130-08`, `p130-09`) ; coefficients exacts comparés à la formule (`p130-02`) ; en Lean, `mock3_f_plus_4psi_neg_eq_eta_16`, `mock3_2phi_neg_minus_f_eq_eta_16`, `mock5_chi0_eq_2F0_sub_phi0_neg_16`, `mock6_phi_psi_rho_sigma_exact_16`, `mock7_F0_F1_F2_exact_16` (16 premiers coefficients).

**Dedans.** Les deux membres des relations coïncident à 60 termes. Les coefficients et la formule : $-18520$ contre $-18532{,}89$ pour $n=100$, et $-2660008$ contre $-2660175{,}04$ pour $n=200$ **[Calculé]**. Une formule exacte précise, de type Rademacher, a été démontrée par Bringmann et Ono (*Inventiones*, 2006), après que Zwegers (thèse, Utrecht, 2002) a montré ce que sont ces fonctions : des morceaux de formes modulaires non holomorphes, « complétées » par une correction. **[Théorème]** (publié).

*(Voir la figure 28 plus haut.)*

> **Pour Alexis.** Dans sa dernière lettre, Ramanujan disait avoir trouvé une nouvelle sorte de fonctions, et il en donnait des exemples sans preuve de ce qu'elles étaient. Personne n'a su dire précisément ce qu'elles sont avant la thèse de Zwegers en 2002 : un indice peut attendre plus de quatre-vingts ans sa clé.

#### Coffre 7 — Les coefficients de $1/E_6$ (page 104)

**L'indice.** Avec $E_6=1-504\sum\sigma_5(n)q^n$, Ramanujan étudie $\sum p_nq^n=1/E_6$ et, page 104, tabule treize valeurs, de $p_0=1$, $p_1=504$, $p_2=270648$ jusqu'à
$$p_{12}=524663917940510191509934144603104.$$

**La clé.** Une récurrence, $p_n=504\sum_{k=1}^n\sigma_5(k)p_{n-k}$, et une évaluation exacte.

**Dedans.** **[Lean ✓]** `e6InvCoeff_recurrence`, `e6InvCoeff_table`, `e6InvCoeff_twelve` (énoncés finis). Les treize valeurs telles que lues sont les coefficients exacts ; deux groupes de chiffres pâles ont été lus avec les valeurs calculées sous les yeux, ce qui affaiblit la preuve sur l'encre à cet endroit, non le théorème Lean sur les nombres. En dessous, il additionne six termes d'une série d'exponentielles et obtient $p_{12}$ exactement : un test numérique de six termes, non une vérification de la série. Qu'une telle série soit exacte pour les coefficients de $1/E_6$ est un théorème publié (Hardy et Ramanujan, *Proc. London Math. Soc.*, 1918 ; les formules du carnet perdu de cette famille sont traitées par Berndt, Bialek et Yee, 2002), que nos fichiers citent sans l'avoir ouvert.

#### Coffre 8 — La lettre sur les puissances quatrièmes : une identité et un nombre

**L'indice.** Les pages 93 à 96 proposent de remplacer $1+2x+2x^{16}+2x^{81}+\cdots$ (sommes de puissances quatrièmes) par une série bâtie sur la forme $\mu^2+\mu\nu+\nu^2$. La ligne clé est
$$\mu^4+\nu^4+(\mu+\nu)^4=2\bigl(\mu^2+\mu\nu+\nu^2\bigr)^2.$$
Teste-la en $\mu=\nu=1$ : $1+1+16=18=2\cdot9$.

**La clé.** L'identité est démontrée dans tout anneau commutatif, et une recherche finie est remplacée par un argument.

**Dedans.** **[Lean ✓]** `fourth_powers_identity` ; et `seventyNine_not_sum_18_fourth_powers` : 79 n'est pas somme de 18 puissances quatrièmes d'entiers naturels (et `seventyEight_not_sum_le_17_fourth_powers` : 78 n'est pas somme de 17). Comme $79=4\cdot2^4+15\cdot1^4$ est somme de 19, c'est un petit coin serré du problème de Waring. La réduction aux valeurs 0, 1, 2 est démontrée, non supposée.

**Le piège.** La page énonce ensuite des termes asymptotiques $T_1,\dots,T_{12}$. Les termes $T_2$ à $T_6$ passent un test numérique ; $T_{12}$, tel que lu, non (la page porte $(13/48)^{s/2}$ et $\tan^{-1}(2/3)$ là où le calcul donne $(5/24)^{s/2}$ et $\tan^{-1}(1/3)$). Lapsus, mauvaise lecture, ou ligne barrée ? Question ouverte.

#### Coffre 9 — Les tables de résidus (pages 87 à 89) et les congruences

**L'indice.** Trois pages d'une table à cinq colonnes : $p(n)$ modulo 2, 3, 5, 7, 11, pour $n$ jusqu'à 200, avec des décomptes. Dans les colonnes de 5, 7 et 11, les entrées en $n=5k+4$, $7k+5$, $11k+6$ valent toujours 0 : les congruences de Ramanujan.

**La clé.** Chaque case lisible de la transcription a été comparée à la valeur exacte de $p(n)$ ; Lean la vérifie.

**Dedans.** **[Lean ✓]** `page87_cells`, `page88_cells`, `page89_cells`, `lostNotebook_partition_residues_card` : les 506 cases lisibles sont des résidus vrais. Aussi `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250` : les trois congruences jusqu'à l'indice 250. Pour tout $n$, sans hypothèse : `ramanujan_mod5` et `ramanujan_mod7` (annexe J) ; l'ancien théorème conditionnel `ramanujan_mod5_of_euler_jacobi` est conservé comme historique. Modulo $11$ reste fini (indice au plus 250). Preuves à la main : annexes G.3 et J.

**Ce qui n'est pas dans le coffre.** La page 89 n'a que 27 cases lisibles sur 250 ; la colonne de la page 88 a d'abord été transcrite avec la table calculée sous les yeux. Lean vérifie que chaque résidu listé *est* le vrai, non que le manuscrit le *montre*.

*(Voir la figure 14 plus haut.)*

#### Coffre 10 — Les fausses pièces : les lettres

**L'indice.** Les huit pages de lettres contiennent des identités et des énoncés asymptotiques.

**La clé.** Évaluation numérique à haute précision (30 à 50 chiffres), puis, quand c'est possible, un énoncé en Lean.

**Dedans.** Les items marqués « illisibles » dans la première édition étaient lisibles : les erreurs étaient les nôtres (un signe factoriel lu comme un chiffre, un 2 lu comme un 3). Page 75, item (4), le coefficient dominant est $2$ et non $3$, donc la formule de Ramanujan est correcte. L'item (2) se lit $\theta=\tfrac13+\tfrac4{135(x+k)}$ avec $k$ compris entre $\tfrac8{45}$ et $\tfrac2{21}$ : pour chaque entier $x$ de 1 à 1000, le $k(x)$ calculé est strictement entre les deux, et Lean démontre les six premiers cas (`ono75_item2_case_one` à `ono75_item2_case_six`). **[Lean ✓]** (cas particuliers)

**Les fausses pièces.** Quatre items sont lisibles et faux tels qu'écrits : page 73 item (7) (un $\sinh$ là où un $\cosh$ donne l'égalité à 40 chiffres) ; page 73 item (8) (le membre de droite a le mauvais signe : `ramanujan73_item8_literal_false`) ; page 70/71 item III (3) (une approximation écrite comme une égalité) ; page 75 item (7) (un entier le plus proche : `ono75_item7_nearest_integer_literal_false`). **[Faux]** tels qu'écrits, et consignés tels qu'écrits : personne ne doit les corriger en silence. C'est tout le sens de la chasse.

### 4. Ce que dit la carte entière

Quand tous les indices sont posés côte à côte, une forme apparaît. C'est le travail du chapitre unificateur : **chaque famille présente dans le registre est placée dans un seul cadre avec une seule notation**, et les familles se rangent sous les quatre moteurs de la section 2 — fonctions thêta et quotients d'êta ; identités de Rogers–Ramanujan et leur fraction continue ; fonctions thêta partielles et fausses ; fonctions thêta factices par ordre (3, 5, 6, 7, 10) ; rang et crank ; séries d'Eisenstein et coefficients de $1/E_4$, $1/E_6$ ; séries de Lambert ; asymptotiques et méthode du cercle. Un script de 40 tests de cohérence, chacun combinant des énoncés d'au moins deux pages, donne 40 PASS et 0 FAIL (et 4 contrôles négatifs, tous rejetés). **[Calculé]** Ces tests soutiennent aussi, indépendamment, quatre des lapsus ($u_{98}$, $v_{94}$, le $a_3$ de la page 58, les dénominateurs de la page 53). Le mot « complet » n'a ici qu'un sens : chaque famille est placée. Il ne signifie pas que quoi que ce soit soit démontré.

Ce qui est venu ensuite en mathématiques (c'est **[Théorème]**, publié) :

- *Fonctions thêta factices.* Zwegers a montré, en 2002, qu'elles deviennent des formes modulaires analytiques réelles de poids $1/2$ une fois ajoutée une complétion non holomorphe ; Zagier (2009) leur a donné un nom, les *formes de Maass harmoniques* ; Bringmann et Ono ont utilisé la théorie pour des formules exactes.
- *Rang et crank.* Dyson demandait en 1944 une statistique qui expliquerait la congruence modulo 11 comme le rang explique celles modulo 5 et 7 ; Andrews et Garvan l'ont trouvée en 1988. Les tables des pages 58 à 61 concernent la série génératrice de cette statistique, écrites des décennies plus tôt. Ramanujan lui attachait-il un sens combinatoire ? Les pages ne le disent pas. **[Conjecture]**
- *Hardy–Ramanujan–Rademacher.* La série du carnet perdu pour les coefficients de $1/E_6$ est de la même famille que la formule exacte pour $p(n)$.

Ce que cela signifie pour la physique (énoncé à son vrai niveau ; c'est **[Physique]**, classe « mathématiques que les physiciens utilisent », non des découvertes sur la nature) :

- **Compter des états.** La formule de Cardy pour le nombre d'états d'une théorie conforme bidimensionnelle a, à charge centrale $c=1$, exactement l'exposant de la formule de Hardy–Ramanujan pour $p(n)$. En Lean, c'est de l'algèbre : `cardy_c1_eq_hardy_ramanujan`. **[Lean ✓]** C'est un énoncé sur un exposant, pas sur les trous noirs.
- **Trous noirs quantiques.** Dans certaines théories des cordes à supersymétrie $N=4$, les dégénérescences indexées des trous noirs quart-BPS sont des coefficients de Fourier de formes de Jacobi factices : c'est le résultat de Dabholkar, Murthy et Zagier (2012). **[Physique]** (dérivé dans la théorie des cordes, mathématiquement contrôlé). **Ce ne sont pas les séries de Ramanujan** : pour un indice premier, elles sont construites à partir des nombres de classes de Hurwitz–Kronecker. Les fonctions mêmes de Ramanujan apparaissent dans une famille voisine de poids 1, qui n'est pas le décompte des trous noirs : là, $\mathcal Q_{30}$ et $\mathcal Q_{42}$ sont dites « essentiellement égales » aux fonctions d'ordre 5 et d'ordre 7 de la lettre à Hardy. La correspondance avec nos lectures du registre n'a pas été calculée. **[Interprétation]**
- **Moonshine.** En 2010, Eguchi, Ooguri et Tachikawa ont observé que les coefficients du genre elliptique d'une surface K3 sont des dimensions de représentations du groupe de Mathieu $M_{24}$ ; Gannon a démontré que ce sont des caractères de véritables $M_{24}$-modules (prépublication arXiv, 2012). Cette fonction n'est pas sur les pages de Ramanujan. Dans l'extension *ombrale*, certaines de ses fonctions (ordre 3, ordre 10) sont *proposées* comme apparaissant pour d'autres éléments du groupe. **[Conjecture]** (la preuve d'existence ultérieure n'est pas dans notre bibliographie).
- **Hexagones durs.** Baxter a résolu en 1980 un gaz sur réseau avec les fonctions de Rogers–Ramanujan ; l'activité critique est $(11+5\sqrt5)/2$. **[Physique]** (solution exacte).

**Ce que nous ne disons pas.** Que Ramanujan ait anticipé quoi que ce soit en physique : les pages ne contiennent que des mathématiques ; il étudiait les $q$-séries pour elles-mêmes. Que les états des trous noirs astrophysiques aient été comptés : ils ne l'ont pas été. Que la théorie des cordes soit confirmée expérimentalement : elle ne l'est pas. Ni que les théorèmes Lean disent quoi que ce soit des hypothèses physiques qui donnent un sens à leurs équations : ils certifient de l'arithmétique et de l'algèbre.

### 5. Le registre de l'expédition

**Ce que nous avons trouvé.**

| | |
|---|---|
| Pages relues | 133 sur 133, et 8 pages de lettres |
| Lignes du registre | 1514 : 812 vérifiées jusqu'à $N$, 35 désaccords, 667 non vérifiées |
| Sur les 35 désaccords | 26 jugés lapsus de la page elle-même, 9 laissés ouverts |
| Second lecteur (1514 lignes) | 1413 d'accord, 68 corrigées, 23 ajoutées, 10 contestées |
| Par type d'énoncé ($q$-séries) | 497 vérifiées, 20 désaccords, 102 non vérifiées |
| Suites comparées à l'OEIS | 29 correspondances sur 76 recherches |
| Lean | crank jusqu'à $n=21$ ; les 200 cases de $u_n,v_n$ ; $1/E_6$ jusqu'à $n=12$ ; $79$ et $78$ ; 506 résidus ; Rogers–Ramanujan (séries formelles) ; $5\mid p(5n+4)$ et $7\mid p(7n+5)$ pour tout $n$ (annexe J) |

**Ce que nous n'avons pas trouvé.**

- Un lecteur humain de nos transcriptions : aucun.
- Une identité du carnet perdu démontrée en Lean sous sa forme complète, telle qu'écrite sur sa page.
- La congruence modulo 11 pour tout $n$ en Lean. (Modulo 5 et modulo 7 pour tout $n$ sont maintenant démontrés en Lean, sans hypothèse : annexe J.)
- Les tables des pages 65 à 68, 72, 73, 83, 84 et 86 : entiers avec multiplicités, griffonnages. Probablement du brouillon sur le crank, non testé.
- Une relation d'ordre sept dans les pages 1 à 88 : si la série inachevée de la page 19 allait vers les fonctions d'ordre sept de la lettre, comme la page 20 va vers l'ordre cinq, les pages ne le montrent pas.
- Une preuve que les 667 lignes non vérifiées sont justes ou fausses.
- Quoi que ce soit de nouveau. Un lapsus « dont nous ne savons pas qu'il ait été noté » signifie seulement que nous n'avons pas pu ouvrir les commentaires (la plupart des volumes d'Andrews et Berndt n'étaient pas accessibles).

> **Pour Alexis.** Dans une chasse au trésor, la liste « ce que nous n'avons pas trouvé » compte autant que la liste « ce que nous avons trouvé ». Elle dit aux prochains explorateurs où creuser. Peut-être seras-tu l'un d'eux.

### 6. Exercices pour l'explorateur

1. **(Page 58, à la main.)** Développe $\prod_{k\ge1}\frac{1-q^k}{(1-xq^k)(1-q^k/x)}$ jusqu'à $q^3$ et écris chaque coefficient dans les $a_k=x^k+x^{-k}$, avec $a_ia_j=a_{i+j}+a_{|i-j|}$. Vérifie qu'en $x=1$ tu trouves $p(1),p(2),p(3)=1,2,3$.
2. **(Les nombres barrés.)** Par ordinateur, calcule $\lambda_n$ pour $n\le 320$ et liste les $n$ tels que $\lambda_n\equiv-1\pmod{a_2}$ (prends $a_2=x^2+x^{-2}$ et réduis). Trouve celui qui manque à la page 61 entre 190 et 222.
3. **(Deux cases.)** Calcule $u_{98}$ avec un programme et tranche entre $-58$ et $-59$. Pourquoi ne peux-tu pas « corriger » la page en choisissant la lecture qui convient ?
4. **(Puissances quatrièmes.)** Démontre $\mu^4+\nu^4+(\mu+\nu)^4=2(\mu^2+\mu\nu+\nu^2)^2$ en développant. Puis montre *à la main* que 79 demande au moins 19 puissances quatrièmes : pourquoi seuls $0,1,2$ peuvent apparaître, et combien de quatre faut-il ?
5. **(Les tables de résidus.)** Reconstruis les premières lignes de la table des pages 87–89 avec la récurrence pentagonale $p(n)=p(n-1)+p(n-2)-p(n-5)-\cdots$ (Exercice G.5.3), et vérifie les colonnes nulles en $5k+4$, $7k+5$, $11k+6$.
6. **(Deux visages du même symbole.)** Aux pages 9, 13, 18, 20 et 130, la lettre $\phi$ désigne des fonctions différentes. Écris pour chaque page les quatre premiers termes de la série nommée $\phi$, et montre que deux quelconques d'entre elles sont différentes.
7. **(Une loi de croissance.)** Pour $f(q)$ de la dernière lettre, calcule les 50 premiers coefficients et compare $|a_n|$ à $\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}}$. Quelle est l'erreur relative en $n=50$ ?
8. **(Pour les braves, ouvert.)** La page 19 s'arrête au milieu d'une série $F(q^{1/7})$. Peux-tu l'achever ? Mène-t-elle aux fonctions d'ordre sept ? C'est une question sur le manuscrit, non un théorème connu. **[Conjecture]**

> **Pour Alexis.** Une carte n'est pas faite pour être admirée. Elle est faite pour qu'on marche dessus. Prends l'exercice qui te paraît le plus facile et fais-le au crayon. Si tu y trouves une erreur, c'est ainsi que commencent les vraies chasses au trésor.

---

## Interlude — Comment un cerveau humain peut-il voir de telles formules ?

> *Avant de creuser, le chasseur de trésors pose une autre question que le mathématicien. Le mathématicien demande : « La formule est-elle vraie ? » Le chasseur demande : « Qui a dessiné cette carte, et comment savait-il où regarder ? »*

Tout au long de ce livre, nous avons suivi une piste de formules laissées par Ramanujan : sur une ardoise, dans des carnets, dans des lettres, sur les feuilles volantes que nous avons appelées le Carnet perdu. Nous les avons vérifiées, en Lean quand nous le pouvions, en nombres exacts quand nous ne le pouvions pas ; nous avons vu que la plupart sont vraies, quelques-unes fausses, et que quelques-unes sont encore des coffres fermés. Une dernière question demeure, celle que pose d'abord un enfant : *comment savait-il où creuser ?*

Cet intermède n'y répond pas. Personne ne le peut. Il rassemble ce que les sciences du cerveau et de l'esprit disent réellement de l'intuition mathématique en général, dit sans détour ce qui est solide et ce qui est conjecture, puis dessine une carte, clairement étiquetée comme hypothèse, de la façon dont une proposition à la Ramanujan pourrait naître. Une carte n'est pas le territoire. Chaque énoncé porte une étiquette.

### Les étiquettes de cet intermède

| Étiquette | Sens |
|---|---|
| **[Établi]** | Rapporté par une étude évaluée par les pairs ou par une mesure standard, et vérifié dans la source publiée pour ce livre. Vrai pour les personnes étudiées, en moyenne, dans les conditions de l'étude. |
| **[Plausible]** | Compatible avec plusieurs études, mais contesté, indirect, ou fondé sur de petits échantillons. Raisonnable à croire, imprudent d'en dépendre. |
| **[Spéculation]** | Une supposition qui s'accorde avec les faits et que personne n'a testée. Elle est là parce qu'une chasse au trésor a besoin d'hypothèses, jamais parce qu'elle serait connue. |
| **[Interprétation]** | La synthèse personnelle de l'auteur, mise en récit. C'est une hypothèse, pas un résultat ; nous disons ce qui pourrait la tester. |

Ces étiquettes s'ajoutent à celles du livre ([Lean ✓], [Théorème], [Physique], [Conjecture], [Faux], [Calculé]). Trois règles valent pour tout l'intermède. Premièrement, **aucune étude de neurosciences n'a jamais examiné le cerveau de Ramanujan**, et aucune ne le peut : il est mort en 1920. Deuxièmement, nous ne posons **aucun diagnostic médical ou psychologique sur personne, vivant ou mort**. Troisièmement, les lectures des manuscrits qui fondent les chapitres précédents ont été faites par des agents d'IA, et un accord numérique fini est un indice, pas une preuve.

---

### 1. L'indice du premier coffre : ce que Ramanujan a dit de lui-même

Commençons là où commence le chasseur, par les témoignages, en prenant garde à celui qui parle.

**Ce qui est documenté.** Ramanujan est né en 1887 dans le sud de l'Inde. Vers quinze ans, il emprunta à la bibliothèque d'un collège un gros recueil de G. S. Carr, le *Synopsis of Elementary Results in Pure and Applied Mathematics*, publié en 1886. Bruce Berndt, qui a passé des décennies à éditer les carnets, le décrit comme un livre de formules aux démonstrations très brèves et sommaires, environ 4 865 formules au total, et note qu'il ne contient rien sur les fonctions d'une variable complexe ni sur les fonctions elliptiques. Les travaux ultérieurs de Ramanujan sur les fonctions elliptiques et modulaires sont pourtant profonds. [Établi, d'après la préface de Berndt aux *Ramanujan's Notebooks, Part I* et les biographies usuelles.] Relisons cela en chasseur de trésors : sa première carte était une *liste de résultats*, non un cours de démonstrations. Il a appris les mathématiques comme on apprend une côte : en la longeant à pied.

**Ce que lui et d'autres ont rapporté.** La tradition biographique, dont *The Man Who Knew Infinity* (1991) de Robert Kanigel est la source moderne principale, rapporte que Ramanujan attribuait ses intuitions à sa déesse familiale Namagiri ; que sa mère avait rêvé de la déesse ; et qu'il a décrit un rêve où une main écrivait des intégrales elliptiques sur un écran rouge, qu'il notait au réveil. Le papier coûtant cher, on pense qu'il travaillait beaucoup sur une ardoise et ne recopiait que les résultats dans ses carnets. Berndt pensait que Ramanujan pouvait démontrer la plupart de ses résultats mais n'en consignait pas les preuves. [Établi : il a tenu de tels propos et les biographes les rapportent ; que Ramanujan pût prouver la plupart de ses résultats est un jugement de Berndt, non une mesure.] Nous lisons ces récits par des sources secondaires, sans avoir le texte de Kanigel sous les yeux pour la formulation exacte ; nous n'en citons donc aucune phrase.

**Ce que Hardy a rapporté.** G. H. Hardy, qui l'a fait venir à Cambridge en 1914, a écrit à propos de la première lettre que les formules « m'ont complètement vaincu ; je n'avais jamais rien vu qui leur ressemble le moins du monde », et qu'elles « doivent être vraies, car, si elles ne l'étaient pas, personne n'aurait l'imagination de les inventer » (tel que cité par Kanigel ; traduction de l'anglais par nous). Sur sa formation, Hardy a écrit : « Les limites de son savoir étaient aussi stupéfiantes que sa profondeur. » Et Hardy était clair : l'intuition n'est pas l'infaillibilité. En théorie analytique des nombres, disait-il, une grande partie de ce que Ramanujan imaginait était faux. [Établi comme jugements rapportés de Hardy ; le livre de Hardy *Ramanujan: Twelve Lectures* (1940) discute longuement les endroits où Ramanujan s'est égaré.]

**Ce que cela montre et ne montre pas.** Le récit qu'un homme fait de l'origine d'une idée renseigne sur *ce qu'il a ressenti*, filtré par sa culture et sa foi. La dévotion de Ramanujan était sincère ; il disait, rapporte-t-on, qu'une équation n'avait pour lui aucun sens si elle n'exprimait pas une pensée de Dieu. C'est un indice sur l'*expérience* de la découverte, et des humains de bien des domaines décrivent des résultats qui arrivent tout faits, sans prévenir, « de nulle part ». Mais l'introspection est un mauvais instrument pour trouver des causes. Nous ne concluons ni que la déesse a écrit les formules, ni qu'elle ne l'a pas fait ; nous notons seulement que la science ne peut pas toucher à cette question. [Établi comme témoignage ; toute lecture causale sort de la science.]

Mettons donc le témoignage de côté et posons une question plus petite, à laquelle on peut répondre : que sait la science de la façon dont *n'importe quel* cerveau humain parvient à voir un motif mathématique ?

---

### 2. Le terrain : ce qu'est le cerveau et ce qu'il coûte

La figure 34 donne les dimensions du cartographe.

![Le budget du cerveau](figures/f30_brain_budget.svg)

*Figure 34 — Le cerveau en chiffres : part du poids du corps et de la dépense d'énergie (Raichle et Gusnard, 2002), et nombres de cellules d'Azevedo et collègues (2009).*

**Il est petit et coûteux.** Chez l'adulte moyen, le cerveau représente environ 2 % du poids du corps mais consomme environ 20 % de l'oxygène et des calories du corps, un taux remarquablement constant quelle que soit l'activité (Raichle et Gusnard, 2002, *PNAS*). [Établi.] Si un corps au repos dépense environ 100 watts, cela fait environ 20 watts, la puissance d'une petite ampoule ; ce dernier pas est notre propre arithmétique, pas une mesure que nous citons. [Calculé, informel.] Le nombre importe moins que la morale : un cerveau ne peut pas se permettre de stocker le monde. Il doit le *comprimer*.

**Il a beaucoup de pièces.** Azevedo et ses collègues (2009, *Journal of Comparative Neurology*) ont compté directement les cellules de cerveaux d'hommes adultes, par une méthode appelée fractionneur isotrope, et trouvé en moyenne environ 86 milliards de neurones et environ 85 milliards de cellules non neuronales. L'ancien chiffre des manuels, 100 milliards de neurones et dix fois plus de cellules gliales, n'avait jamais été compté directement. Environ 19 % des neurones sont dans le cortex cérébral, qui représente environ 82 % de la masse du cerveau. [Établi ; l'échantillon était petit, et la conclusion de l'étude elle-même est que le cerveau humain ressemble à un cerveau de primate agrandi, non à quelque chose d'exceptionnel dans sa composition.] Il n'y a donc pas de nombre magique de cellules à chercher.

**Ce que cela nous apprend.** Rien sur Ramanujan, qui pouvait avoir, pour autant que nous le sachions, n'importe quel cerveau dans l'éventail humain ordinaire. Cela donne l'échelle du problème : des dizaines de milliards de neurones, avec le budget d'une ampoule, produisent des mathématiques. Quoi qu'elle soit, l'intuition est faite de composants bon marché, lents et bruités, que le temps et l'exercice ont appris à deviner très bien.

---

### 3. La première clé : un sens du nombre avec lequel nous naissons tous

Ici la science devient solide.

**Les bébés et le nombre.** Montrez à un nourrisson de six mois une suite de tableaux de 8 points, puis un nouveau tableau. S'il compte 16 points, le bébé le remarque ; s'il en compte 12, non (Xu et Spelke, 2000, *Cognition*, avec taille et densité contrôlées). [Établi.] Le nourrisson ne compte pas ; il perçoit la quantité *approximativement*, et sa sensibilité dépend du **rapport** des deux quantités : 1:2 oui, 2:3 non.

**La loi de Weber.** La même loi de rapport gouverne les adultes. Les psychologues appellent cela le *système numérique approximatif* (SNA) et décrivent sa finesse par une *fraction de Weber* $w$ : plus $w$ est petite, plus la discrimination est fine. Dans un modèle où la représentation interne de chaque quantité est une courbe en cloche bruitée, la probabilité de répondre juste en comparant $n$ et $r\,n$ objets est

$$P = 1 - \tfrac12\,\mathrm{erfc}\!\left(\frac{r-1}{\sqrt{2}\,w\,\sqrt{1+r^2}}\right).$$

Halberda et Feigenson (2008, *Developmental Psychology*) ont estimé $w$ selon l'âge par l'ajustement de ce modèle : environ 0,525 à trois ans, 0,383 à quatre, 0,229 à cinq, 0,179 à six, et 0,108 chez l'adulte (valeurs citées de mémoire : nous n'avons pas pu les relire dans l'article pendant la relecture ; des sources secondaires confirment seulement la tendance, d'un discernement d'environ 3:4 à trois ans à environ 5:6 à six ans). [Établi pour la tendance ; les décimales exactes sont à vérifier dans l'article avant d'en dépendre ; l'article note lui-même que la dispersion individuelle à chaque âge restait à déterminer.] La figure 35 trace les courbes qui en résultent ; nous les avons calculées pour ce livre à partir de ces nombres. [Calculé.]

![Le sens du nombre suit une loi de rapport](figures/f31_number_sense.svg)

*Figure 35 — Le sens du nombre suit une loi de rapport : courbes calculées à partir des acuités $w$ rapportées par Halberda et Feigenson (2008) de trois à six ans et chez l'adulte.*

Deux faits de plus. La précision continue de s'améliorer à l'âge adulte et culmine vers 30 ans dans un échantillon de plus de 10 000 personnes testées en ligne, puis décline (Halberda et al., 2012, *PNAS*). Et les différences entre individus sont grandes à tout âge. [Établi.]

**Cela compte-t-il pour les mathématiques ?** Dans une étude célèbre, Halberda, Mazzocco et Feigenson (2008, *Nature*) ont trouvé que la finesse du sens du nombre d'adolescents de 14 ans était corrélée à leurs notes de mathématiques des années précédentes. [Établi comme corrélation.] Prudence : des travaux ultérieurs ont mis en doute la force et la généralité de ce lien (une étude de Inglis et collègues, 2011, l'a trouvé chez les enfants mais pas chez les adultes), et une corrélation ne dit pas que le sens du nombre *cause* le talent mathématique. [Plausible que les deux soient liés ; le sens de la causalité est ouvert.]

**Où il habite.** La neuroscience du nombre désigne une région autour du **sillon intrapariétal**, un pli du lobe pariétal, au-dessus et en arrière de l'oreille. Dehaene, Piazza, Pinel et Cohen (2003, *Cognitive Neuropsychology*) proposent trois circuits pariétaux pour le nombre : un système intrapariétal bilatéral pour la quantité, un système du gyrus angulaire gauche lié au nombre verbal, et un système pariétal supérieur postérieur pour l'attention. Ils soutiennent que le segment horizontal du sillon intrapariétal est le meilleur candidat à une région numérique spécifique d'un domaine, car il répond dès que l'on manipule des nombres, quelle que soit la notation. [Établi comme synthèse de données d'imagerie et de lésions ; le modèle des « trois circuits » est une théorie, [Plausible].]

**Et la surprise des experts.** Si les mathématiques avancées reposaient sur le langage, on s'attendrait à les trouver dans les régions du langage. Amalric et Dehaene (2016, *PNAS*) ont examiné par imagerie des mathématiciens professionnels et des témoins non mathématiciens de niveau académique comparable pendant qu'ils jugeaient la vérité d'énoncés d'analyse, d'algèbre, de topologie et de géométrie. Chez les mathématiciens, les régions mobilisées se situaient en dehors des aires classiques du langage et recoupaient les circuits qui répondent aux nombres et à l'espace chez tout le monde ; les auteurs concluent que l'expertise mathématique de haut niveau et le sens élémentaire du nombre partagent des racines communes dans un circuit non linguistique. [Établi comme résultat de cette étude.] La réserve honnête, que les auteurs discutent eux-mêmes : les mêmes régions frontopariétales servent à beaucoup d'autres choses, comme l'attention, la mémoire de travail et l'effort ; l'étude ne prouve donc pas que le sens du nombre *produit* les mathématiques avancées. [Plausible comme interprétation.]

Pour le chasseur, voici la première vraie clé : le sens qui permet à un bébé de distinguer un tas de huit d'un tas de seize et celui qui permet à un mathématicien de juger une formule sont, de façon mesurable, voisins. Pour le cerveau, une formule n'est peut-être pas une phrase. C'est peut-être une *forme* dont on sent qu'elle est équilibrée ou bancale.

---

### 4. La deuxième clé : l'expertise est une bibliothèque de blocs

Un maître d'échecs à qui l'on montre quelques secondes une position de vraie partie peut replacer la plupart des pièces ; un novice en replace un tiers. Les chiffres classiques, de Chase et Simon (1973) tels que résumés par Simon et Chase dans *American Scientist*, sont environ 93 % contre environ 33 % pour une position d'environ 25 pièces. Sur des échiquiers où les pièces sont placées au hasard, tout le monde, maître comme novice, ne retient que trois ou quatre pièces. [Établi pour l'étude classique, qui portait sur très peu de joueurs ; des travaux ultérieurs (Gobet et Simon, 1996) ont trouvé que les bons joueurs gardent un certain avantage même sur les positions au hasard : l'effet est réel mais moins net que décrit d'abord. Les chiffres ci-dessus viennent du résumé secondaire, pas de l'article original.] L'explication, la théorie des *blocs* (« chunking »), est que les experts ne retiennent pas plus de choses mais de plus grandes choses : des motifs familiers, estimés à des dizaines de milliers, reconnus d'un coup d'œil. [Plausible ; le célèbre nombre de 50 000 blocs est une estimation, non un décompte.]

![L'expertise comme blocs, et les limites de la pratique](figures/f33_expertise_chunks.svg)

*Figure 36 — À gauche : rappel de positions d'échecs par des experts et des novices (Chase et Simon, d'après un résumé secondaire). À droite : part de la variance de la performance expliquée par la pratique délibérée, selon le domaine (Macnamara, Hambrick et Oswald, 2014).*

L'expertise, est-ce seulement de la pratique ? Le panneau de droite de la figure 36 apporte une réponse qui dégrise. Macnamara, Hambrick et Oswald (2014, *Psychological Science*) ont rassemblé de nombreuses études et trouvé que la quantité de *pratique délibérée* expliquait environ 12 % de la variation des performances au total : 26 % dans les jeux, 21 % en musique, 18 % en sport, mais environ 4 % en éducation et moins de 1 % dans les professions. La pratique est importante, concluent les auteurs, mais pas autant qu'on l'a soutenu ; l'âge de début, la mémoire de travail et d'autres facteurs comptent aussi. [Établi comme méta-analyse ; les tailles d'effet sont débattues, par exemple dans des réanalyses des études sur la musique.]

Ce qu'on peut en tirer est modeste. [Plausible] : un mathématicien qui a examiné des milliers de séries, de produits et de fractions a une grande bibliothèque de formes reconnaissables, et voit « la même chose encore » là où un novice voit un fourré de symboles. [Établi] : les experts des jeux se rappellent mieux les vraies positions. [Spéculation] : la bibliothèque de Ramanujan était exceptionnellement grande ou bien rangée ; nous ne le savons pas, et le talent n'est pas qu'une affaire d'heures.

---

### 5. La troisième clé : dormir dessus, et l'esprit qui vagabonde

Les mathématiciens racontent depuis toujours la solution qui arrive après une promenade ou au réveil. Le laboratoire en a étudié une version apprivoisée.

**Sommeil et intuition soudaine.** Dans l'article de *Nature* « Sleep inspires insight » (Wagner, Gais, Haider, Verleger et Born, 2004), des volontaires s'entraînaient à une tâche de suites de nombres qui cachait une règle de raccourci. Après huit heures de sommeil ou d'éveil, ils étaient retestés. Dans le groupe qui avait dormi, 13 sur 22 (59,1 %) ont découvert la règle cachée ; dans un groupe resté éveillé, seulement 5 sur 22 (22,7 %) (effectifs cités de mémoire ; ce que nous avons confirmé en ligne, c'est que plus de deux fois plus de participants ont trouvé la règle après le sommeil qu'après l'éveil). Le sommeil n'apportait aucun avantage sans entraînement initial, et un ralentissement des temps de réaction au cours du sommeil précédait la découverte. [Établi comme résultat d'une étude à petits groupes ; il faut les réplications que la littérature a en partie données et en partie mises en doute, ce que nous n'avons pas passé en revue.]

**Le sommeil paradoxal.** Cai, Mednick, Harrison, Kanady et Mednick (2009, *PNAS*) ont utilisé des siestes et un test d'associations de mots éloignés. Une sieste contenant du sommeil paradoxal (REM) a amélioré de près de 40 % par rapport au matin la performance sur les problèmes dont les éléments avaient été amorcés plus tôt ; le repos calme et le sommeil non-REM, non. Les auteurs suggèrent que le REM aide à intégrer des informations non associées. [Établi pour cette expérience ; l'échantillon était petit et le mécanisme est une hypothèse, [Spéculation].]

![Dormir dessus](figures/f32_insight_timeline.svg)

*Figure 37 — Dormir dessus : part des participants ayant trouvé la règle cachée après le sommeil et après l'éveil (Wagner et collègues, 2004 : 13 sur 22 contre 5 sur 22). Un effet de laboratoire, non un modèle de la recherche en mathématiques.*

**L'esprit qui vagabonde.** En 2001, Raichle et ses collègues ont décrit un « mode par défaut » du fonctionnement cérébral : un ensemble de régions plus actives au repos que pendant des tâches externes exigeantes. Christoff et ses collègues (2016, *Nature Reviews Neuroscience*) ont construit un cadre qui traite la divagation de l'esprit comme un membre d'une famille de pensées spontanées, qui comprend aussi le rêve et la pensée créative : des pensées qui surgissent quand les contraintes automatiques et délibérées sont faibles. [Établi que ces réseaux existent et sont étudiés ; [Plausible] que la pensée spontanée contribue aux sauts créatifs ; le rôle exact du réseau par défaut dans la créativité n'est pas tranché.]

Ce sont des tâches de laboratoire faites avec des étudiants ; aucune n'est de la recherche mathématique. Elles soutiennent seulement ceci : le cerveau continue de travailler sur un problème quand nous n'y travaillons pas, et le sommeil peut l'aider à trouver une structure cachée. Si Ramanujan s'est réveillé avec une formule, c'est un *genre* de chose que les cerveaux sont connus pour faire. Cela ne dit pas *à quelle fréquence, avec quelle réussite, ni par quel mécanisme* chez lui. [Plausible.]

---

### 6. Une théorie à tenir d'une main légère : le cerveau comme machine à deviner

Une vaste famille de théories, présentée dans une synthèse très lue par Andy Clark (2013, *Behavioral and Brain Sciences*), dit que le cerveau est une machine à prédire : il construit une hiérarchie de modèles qui prédisent les signaux entrants, et apprend en minimisant l'*erreur de prédiction*. Dans cette vision, l'« intuition » est ce que ressent, de l'intérieur, un modèle prédictif bien entraîné : une prédiction qui arrive avant la preuve, parce que le modèle est déjà façonné par des milliers de cas antérieurs. [Plausible comme théorie, avec un débat ouvert sur ce qu'elle explique et sur sa réfutabilité. Ce n'est **pas** un fait établi sur les mathématiciens.]

Pourquoi est-elle tentante pour notre récit ? Parce qu'elle explique quelque chose que nous connaissons tous : une bonne intuition vient *d'abord* et *vite*, et l'étape lente et coûteuse est la vérification. Le pipeline de ce livre, de la lettre au noyau de Lean, a exactement cette forme : intuition, puis essai numérique, puis énoncé, puis preuve.

---

### 7. Les prodiges : un mot de prudence

Certaines personnes calculent de façon stupéfiante, ou nomment le jour de la semaine de n'importe quelle date, ou dessinent une ville de mémoire. L'aperçu de Darold Treffert (2009, *Philosophical Transactions of the Royal Society B*) décrit le syndrome savant comme rare, souvent lié à des conditions du spectre de l'autisme ou à d'autres conditions développementales ou acquises, et les talents prodigieux comme étroitement liés à la mémoire (un point que nous n'avons vu que par une citation secondaire). Allan Snyder et John Mitchell (1999, *Proceedings of the Royal Society B*) ont proposé que la machinerie du calcul entier ultrarapide pourrait être présente en chacun, sans être facilement accessible. [Établi comme synthèses publiées et hypothèse publiée ; la proposition de Snyder et Mitchell est [Spéculation] ; d'autres chercheurs attribuent les talents calendaires et de calcul surtout à une pratique intense et à un intérêt particulier.]

Nous nous arrêtons là, volontairement. Ramanujan est parfois comparé à ces cas dans la presse populaire. Rien ne le place dans une catégorie clinique, et nous ne proposons **aucun diagnostic, posthume ou autre**. Ses capacités documentées incluent ce que les savants ne montrent d'ordinaire pas : des mathématiques nouvelles, profondes, originales, avec des résultats que la génération de Hardy a mis des décennies à apprécier. La comparaison explique peu et risque beaucoup.

---

### 8. La carte : comment une proposition à la Ramanujan pourrait-elle naître ? [Interprétation]

Dessinons maintenant la carte. Tout ce qui suit est la *synthèse* de l'auteur, une hypothèse assemblée avec les pièces ci-dessus et le dossier biographique. C'est [Interprétation] de bout en bout. Chaque étape repose sur des éléments documentés, étiquetés séparément ; c'est l'*assemblage* qui n'est pas documenté.

**Étape 1. Une vaste exposition à des exemples.** Il est parti du *Synopsis* de Carr, un catalogue de résultats [Établi], et les biographes le décrivent calculant prodigieusement (nous n'avons pas vérifié les passages) [Plausible]. Côté cognition, on apprend des motifs à partir d'exemples ; les blocs demandent des milliers de cas. [Plausible.]

**Étape 2. Compression en motifs.** Un cerveau qui a rencontré beaucoup de partitions, de fractions continues et de séries en $q$ peut les comprimer en quelques formes reconnaissables. C'est l'histoire des blocs de la section 4, appliquée aux formules. [Spéculation appliquée à lui.]

**Étape 3. Analogie.** Une forme vue dans un domaine, disons une fraction continue, est essayée dans un autre, disons une série en $q$. Les identités de Rogers–Ramanujan, les fonctions thêta simulées (mock theta) et les congruences de partitions vivent toutes à de tels points de rencontre. [Plausible comme mécanisme général de la découverte mathématique ; Spéculation sur sa pensée.]

**Étape 4. Vérification numérique à la main.** Un candidat est testé sur de nombreux chiffres. S'il concorde, la confiance monte ; sinon, on l'abandonne ou on le répare. L'habileté de calcul qu'on lui prête rend cette étape crédible pour lui. [Plausible.] C'est exactement l'étape que notre dépôt mécanise, en arithmétique exacte, avant tout énoncé Lean.

**Étape 5. Conjecture.** Le motif est consigné sous forme de formule. [Établi : les carnets et les lettres contiennent des formules sans preuve ou presque.]

**Étape 6. Le pas manquant : la preuve.** Ici, d'après Hardy et d'après le dossier moderne, la chaîne se casse de façon intéressante. Parfois la formule est juste (les identités de Rogers–Ramanujan, que nous avons démontrées en Lean dans un chapitre précédent), parfois elle est fausse (les points que nous marquons [Faux]), parfois elle est juste pour des raisons qu'il n'a pas données. L'intuition produit des *candidats* ; seule la preuve transforme des candidats en théorèmes. [Établi comme caractéristique du dossier.]

**Où l'hypothèse pourrait échouer.** Il se peut que le processus de Ramanujan n'ait pas eu ces étapes ; les étapes 1 à 5 pourraient être une rationalisation après coup, comme le sont si souvent les récits introspectifs. Il se peut que son imagerie mentale ou son sens de la « beauté » ait fait l'essentiel du travail, ce qui n'est pas dans le modèle. Il se peut que des facteurs génétiques ou développementaux rares aient joué un rôle qu'aucun modèle de cerveaux moyens ne capte. Nous ne savons pas.

**Quelles expériences pourraient tester des morceaux.** Attention : aucune ne teste l'histoire de *Ramanujan*. Elles testent si *les morceaux sont justes pour des humains vivants et pour des machines*.

1. *Jugements de plausibilité par des mathématiciens experts.* Montrer à des mathématiciens des identités vraies et fausses de forme semblable, en expositions brèves chronométrées, et mesurer si la justesse dépasse le hasard, comment elle dépend de l'expérience, et si elle est corrélée à la rapidité de la première impression. Si le jugement rapide des experts bat le hasard sur des identités nouvelles, l'« intuition comme connaissance de motifs comprimée » gagne du soutien ; sinon, elle en perd. [Spéculation comme proposition ; à notre connaissance non faite sous cette forme exacte, et nous n'avons pas cherché de façon exhaustive.]
2. *Imagerie pendant des jugements de formules*, prolongeant Amalric et Dehaene (2016) : les régions du nombre et de l'espace répondent-elles *davantage* aux formules vraies qu'à des formules fausses semblables ? [Spéculation.]
3. *Les machines comme modèles de la fabrication de conjectures.* Deux études publiées montrent que des machines peuvent engendrer des conjectures que des mathématiciens examinent ensuite. Davies et ses collègues (2021, *Nature*) ont utilisé l'apprentissage automatique pour trouver des motifs entre objets mathématiques et des techniques d'attribution pour suggérer des conjectures en théorie des nœuds et en théorie des représentations ; des critiques comme Ernest Davis ont soutenu que l'expression « guider l'intuition » exagère ce qu'a fait le réseau. [Établi comme travail publié ; sa portée est débattue.] Raayoni et ses collègues (2021, *Nature*) ont construit la « Ramanujan Machine », des algorithmes qui cherchent des formules pour des constantes fondamentales, en particulier des fractions continues, et rapporté des dizaines de formules connues et de nouvelles conjectures, dont certaines ont été prouvées depuis et d'autres restent ouvertes. [Établi comme travail publié.] Cela ne montre pas comment Ramanujan faisait. Cela montre que des *parties* de la boucle (chercher des motifs, vérifier numériquement, énoncer une conjecture) peuvent être faites par des algorithmes, ce que prédirait une hypothèse comme la nôtre si la boucle relève largement de la recherche et de la compression. [Plausible.]
4. *Lean comme juge.* Dans ce dépôt, des énoncés de formules de Ramanujan sont testés sur de nombreux chiffres puis formalisés en Lean 4. Ce pipeline ne dit pas comment Ramanujan a trouvé ses formules, mais il mesure quelle fraction de ses intuitions survit : une *grandeur sur son intuition* que les carnets permettent d'étudier, avec la réserve que les manuscrits ont été lus par des agents d'IA et qu'un accord fini est un indice, pas une preuve. [Calculé et Lean ✓ dans les chapitres concernés.]

---

### 9. Ce que nous ne pouvons pas savoir

Une chasse au trésor ne vaut que si la carte est honnête sur ses blancs. Nous ne pouvons pas savoir :

- **Comment était son cerveau.** Il n'existe aucune image et aucun moyen d'en obtenir. [Inconnaissable.]
- **S'il était un cas atypique ordinaire ou inhabituel.** Le génie est une étiquette, pas une mesure.
- **Quelle part de ses résultats est venue par les rêves, par le calcul ou par la pensée lente.** Il ne reste que ses propres récits.
- **Si l'on peut mettre une cause sur le sentiment qu'une formule « doit être vraie ».** La remarque de Hardy sur l'imagination est un témoignage d'émerveillement, non une théorie.
- **Si un diagnostic apporterait quoi que ce soit.** Non, et ce n'est pas à nous de le faire.

Ce que nous *pouvons* dire est plus petit et, nous semble-t-il, beau : les dons de Ramanujan étaient des dons *humains*. Les ingrédients que la science sait nommer (un sens du nombre, une bibliothèque de motifs, un appétit d'exemples, le sommeil, la pensée spontanée) sont partagés par tous les cerveaux. Ce qui est exceptionnel, c'est leur *combinaison et leur intensité*, chez une personne à qui l'on a donné un livre de formules, une ardoise, et une raison de continuer.

---

### 10. Coffres encore fermés : ce qu'il reste à trouver

Chacune de ces pistes est une proposition de recherche, non un résultat.

- **Étudier ce que ressentent les experts quand une formule « a l'air juste ».** Des expériences soignées sur la vitesse et la justesse des premières impressions de mathématiciens devant des identités, en contrôlant la difficulté de la notation. [Spéculation, testable.]
- **Comparer carnets et recherches automatiques.** Combien des formules des carnets une recherche de type Ramanujan Machine aurait-elle pu trouver, et lesquelles sont hors de sa portée ? [Spéculation, testable avec des formules publiées.]
- **Compression et preuve.** Les formules que Ramanujan a trouvées *sans* preuve ont-elles des preuves formelles anormalement courtes ? Un corpus d'énoncés Lean, comme celui que construit ce livre, pourrait répondre, sous réserve que la longueur d'une preuve Lean dépend de la bibliothèque. [Spéculation, testable.]
- **Enseigner tôt la chasse aux motifs.** Puisque le sens du nombre est présent dès la petite enfance et s'améliore pendant des décennies, et puisque les jeux et la musique montrent de plus grands effets de la pratique que les professions, on peut tester si une activité numérique *ludique* améliore la finesse du sens du nombre approximatif et, plus tard, l'aisance symbolique. Des essais existent et leurs résultats sont mitigés ; nous ne les avons pas passés en revue, donc nous n'affirmons rien. [Spéculation comme piste de recherche.]

---

> **Pour Alexis.** Voici un secret sur lequel les scientifiques s'accordent : tu es né avec un sens du nombre. À six mois, les bébés des expériences savaient distinguer un tas de huit d'un tas de seize sans compter, et il y a de bonnes raisons de penser que tu en étais un aussi. Ton cerveau est bon, dès maintenant, pour trois choses dont les mathématiciens ont besoin.
>
> **La curiosité.** Ton cerveau adore les surprises : il est fait pour remarquer quand le monde fait quelque chose qu'il n'attendait pas. Le métier de mathématicien, c'est de sentir ce petit choc (« attends, pourquoi ceci est-il égal à cela ? ») et de ne pas détourner les yeux.
>
> **Le jeu.** La meilleure façon de se faire une bibliothèque de motifs, c'est de jouer avec des exemples : dessine les partitions de 6 sur une feuille, essaie le même jeu avec 7, avec 8, et regarde les formes se répéter. Personne n'a demandé à Ramanujan d'aimer les nombres ; il a emprunté un livre et n'a plus pu s'arrêter.
>
> **La chasse aux motifs.** Cherche ce qui reste pareil quand le reste change. Puis fais comme Hardy : demande-toi « est-ce *toujours* vrai ? » et « comment convaincrais-je un ami très têtu ? ». Dans ce livre, l'ami têtu est un ordinateur ; l'ami têtu peut aussi être toi.
>
> Dormir aide. Pas parce que le sommeil serait magique, mais parce qu'un cerveau fatigué ne sait plus comparer ni comprimer. Et souviens-toi que la pratique n'est *pas* tout : tu as le droit d'être différent, comme le dit la dédicace de ce livre. Chasse le trésor à ta manière. La carte sera la tienne.
>
> Une dernière chose, honnête : personne ne sait comment Ramanujan faisait. Quand l'indice manque sur la carte, la chasse n'est pas finie. Elle est à toi.

---

### Résumé de l'intermède

| Question | Réponse en une ligne | Étiquette |
|---|---|---|
| Existe-t-il un sens cérébral du nombre ? | Oui : bébés et adultes comparent les quantités par leur rapport ; la finesse change avec l'âge. | [Établi] |
| Les mathématiques avancées utilisent-elles les régions du langage ? | Dans une étude de 2016 sur des mathématiciens professionnels, surtout non ; elles recrutent les circuits du nombre et de l'espace. | [Établi] |
| Les experts voient-ils de plus grands motifs ? | Aux échecs, oui (blocs) ; les chiffres exacts et le rôle de la pratique sont débattus. | [Établi] / [Plausible] |
| Le sommeil aide-t-il l'intuition soudaine ? | Dans deux études de laboratoire, oui, sur de petits échantillons. | [Établi] / [Plausible] |
| L'intuition est-elle un modèle prédictif ? | Une théorie de premier plan ; non prouvée pour les mathématiques. | [Plausible] |
| Comment Ramanujan faisait-il ? | On l'ignore. La carte en six étapes est une hypothèse. | [Interprétation] / [Spéculation] |
| Était-il un « savant » ou avait-il une condition ? | Aucune preuve ; nous ne posons aucun diagnostic. | — |

---

## Interlude — Où sont peut-être les prochains trésors, et comment un enfant peut servir de boussole

Toute carte au trésor finit par un coin resté blanc. Dans l'annexe F, nous avons dessiné ce que contiennent les cartes du cahier perdu : 133 pages, 812 énoncés vérifiés sur 60 coefficients, 35 désaccords, 667 énoncés qui ne sont pas des identités de séries formelles. Ici, nous dessinons le coin qui reste blanc. Le chapitre a deux moitiés. La première s'adresse aux étudiants munis d'un ordinateur portable et d'un peu d'entêtement : une échelle de directions concrètes, du premier barreau (un après-midi suffit) au dernier (une carrière, peut-être). La seconde s'adresse à un jeune voyageur : comment un garçon de onze ans comme Alexis peut apprendre les mathématiques d'une façon que Ramanujan aurait reconnue, et comment l'orienter sans jamais l'orienter trop fort.

Trois étiquettes, nouvelles dans ce chapitre, disent l'honnêteté de chaque direction.

| Étiquette | Sens |
|---|---|
| **[Ouvert]** | Une question précise dont la réponse n'est pas établie dans ce dépôt ; elle peut être connue dans la littérature, et nous disons quand nous ne le savons pas. |
| **[Plausible]** | Il existe une raison, donnée dans le texte, d'attendre un résultat positif ; rien de plus. |
| **[Spéculation]** | Une direction séduisante mais fondée sur une analogie ; elle peut ne mener nulle part. |

Les étiquettes habituelles ([Lean ✓], [Théorème], [Calculé], ...) gardent leur sens. Deux rappels avant de partir. Les lectures des manuscrits ont été faites par des agents d'IA, et aucun humain ne les a relues ; un accord fini est un indice, pas une preuve. Et rien de ce qui suit ne dit que Ramanujan ait anticipé la physique : la théorie des cordes, citée ici ou là, n'a aucune confirmation expérimentale.

### Première moitié — Ce qu'il reste à trouver

**Le piège qui accompagne chaque barreau.** L'étudiant qui calcule une coïncidence sur 1000 chiffres ressent quelque chose qui ressemble à de la certitude. Ce n'est pas une preuve. Voici l'avertissement le plus net que nous connaissions, et il vient du cahier lui-même : l'expression en fraction continue de la page 48 s'accorde avec la vérité sur dix coefficients ($1,-1,2,-6,21,-79,311,-1266,5289,-22553,97760$), puis s'en écarte au onzième ($97760$ contre $97763$) (ligne `p048-06` du registre). Une lecture peut s'accorder sur dix termes et rester fausse. Chaque direction ci-dessous se termine par la même règle : **l'accord fait naître une conjecture, la preuve la clôt, et Lean n'est une preuve que pour l'énoncé exact qu'on lui a donné.**

#### Barreau 1 — Le corollaire sur les partitions à différences au moins 2 · [Ouvert] pour Lean · niveau : master

*La question.* Démontrer en Lean que le nombre de partitions de $N$ en parts différant d'au moins $2$ est égal au nombre de partitions de $N$ en parts $\equiv\pm1 \pmod 5$.

*Pourquoi c'est plausible.* C'est un théorème classique (Rogers–Ramanujan ; l'annexe G.1 en donne la preuve à la main et l'exemple $N=10$, six partitions de chaque côté). Ce qui existe en Lean, c'est la version en séries formelles, `rogers_ramanujan_one` et `rogers_ramanujan_two`, et l'identité de dénombrement `card_mod5_eq_sum_card_le`, qui compte les partitions en parts $\equiv\pm1$ comme une somme, sur $k$, de partitions de $N-k^2$ en parts $\le k$. Le travail analytique est donc fait. Il manque une bijection : à une partition $a_1>\dots>a_k$ à écarts $\ge2$, on associe la partition de $N-k^2$ en parts $\le k$ obtenue en retranchant $2(k-i)+1$ à $a_i$. Il faut trier et tenir la comptabilité des multi-ensembles, pas inventer de mathématiques nouvelles.

*Outils.* Lean 4, `Nat.Partition` de Mathlib, le script de dénombrement exact de l'annexe G.

*Succès.* Un théorème sans `sorry` et sans axiome ajouté, dont un lecteur sceptique lit l'énoncé en une ligne, puis `#print axioms` n'affichant que `propext`, `Classical.choice`, `Quot.sound`.

*Fausse alerte.* Une preuve d'un énoncé subtilement plus facile : une mauvaise borne sur $k$, ou « parts $\ge 1$ » là où la seconde identité demande « parts $\ge 2$ ». Testez l'énoncé Lean sur $N=10$ avant de lui faire confiance.

#### Barreau 2 — $p(5n+4)\equiv 0 \pmod 5$ pour tout $n$, sans hypothèse · [Lean ✓] (fait, annexe J) · niveau : licence à master

*Statut.* **Fait** (annexe de cette édition) : `ramanujan_mod5` démontre $5\mid p(5n+4)$ pour tout $n$ sans hypothèse, avec `jacobi_cube` et `euler_partSeries_mul` ; voir l'annexe J. Le texte ci-dessous est conservé tel qu'il était écrit avant la preuve.

*La question.* Supprimer les deux hypothèses de `ramanujan_mod5_of_euler_jacobi` : la forme produit de la série génératrice, et l'identité du cube de Jacobi $(q)_\infty^3=\sum_{k\ge0}(-1)^k(2k+1)q^{k(k+1)/2}$.

*Pourquoi c'est plausible.* La déduction est déjà formelle : dans $\mathbb Z/5$, $(q)^5_\infty\equiv(q^5;q^5)_\infty$, et le reste est un argument d'arithmétique sur $24N=20+u^2+3v^2$ (annexe G.3). Le livre dit où sont les pièces : la forme produit est dans Mathlib (`Nat.Partition.hasProd_genFun`), de même que le théorème pentagonal d'Euler pour $\prod(1-X^k)$. Il faut les assembler. Le cube de Jacobi n'est pas dans Mathlib ; une voie consiste à le tirer d'un produit triple de Jacobi, et le dépôt possède déjà `jtp_fin` au module 5, qui est un indice et non un raccourci.

*Succès.* Un théorème `p(5n+4) ≡ 0 [MOD 5]` pour tout `n`, avec un `#print axioms` propre.

*Fausse alerte.* Redémontrer l'énoncé fini avec une borne plus grande. `ramanujan_mod5_upto250` est déjà un énoncé fini, et une borne plus grande n'ajoute rien mathématiquement : elle ralentit seulement le noyau. Un contrôle [Calculé] jusqu'à n'importe quelle borne est un indice, jamais le théorème.

#### Barreau 3 — Modulo 7 et modulo 11, pour tout $n$ · [Ouvert] pour Lean (modulo 11 seulement ; modulo 7 fait) · niveau : master

*Statut.* Modulo $7$ est **fait** (`ramanujan_mod7`, annexe J.4). Modulo $11$ reste ouvert en Lean au-delà de l'indice $250$. Le texte ci-dessous est conservé tel qu'écrit avant la preuve.

*La question.* Démontrer $7\mid p(7n+5)$ et $11\mid p(11n+6)$ pour tout $n$.

*Pourquoi c'est plausible.* Ce sont des théorèmes classiques ; le dépôt a des énoncés Lean jusqu'à l'indice $250$ (`ramanujan_mod7_upto250`, `ramanujan_mod11_upto250`) et du matériel à la main seulement pour $5$ (l'exercice G.5.2 demande le cas $7$). La preuve modulo $7$ est plus difficile que celle modulo $5$, car il faut combiner le cube de Jacobi avec une identité supplémentaire ; modulo $11$ l'est davantage encore. *Nous citons de mémoire l'existence de preuves classiques et leur forme ; le lecteur doit les vérifier dans la littérature avant de s'y appuyer.*

*Outils.* La même machinerie qu'au barreau 2 ; le registre Lean des $p(n)$ modulo $m$ comme banc d'essai.

*Succès.* Le même.

*Fausse alerte.* Croire que le motif « $p(\ell n+r)\equiv0$ » vaut pour tout nombre premier $\ell$. Pour $13$, $17$, $19$ et $23$, aucun résidu $r$ ne donne $\ell\mid p(\ell n+r)$ sur les quarante premières valeurs de $n$ ([Calculé] pour ce livre, entiers exacts). C'est un contrôle fini : il réfute l'idée pour ces premiers-là et ne dit rien des autres ; que $5$, $7$, $11$ soient les seuls premiers à avoir une congruence de cette forme simple est un théorème que nous citons de mémoire. Un portable le montre en une minute, et c'est justement pour cela qu'on le garde ouvert.

#### Barreau 4 — Les pages non lues et les neuf désaccords ouverts · [Ouvert] · niveau : licence à recherche

*La question.* Le registre liste 35 désaccords. `IDENTIFICATIONS.md` en juge 26 comme des lapsus de la page et en laisse 9 comme lectures non tranchées ; parmi eux `p017-04` (identités de type troisième ordre à exposants fractionnaires), `p018-05` et `p018-06` (lignes de brouillon sur la dissection d'ordre cinq), `p060-01`, et `p044-14`, une fraction continue qui se développe en $1-x+x^3-x^6+x^8-x^9-\cdots$ et s'écarte de la série des nombres triangulaires en $x^8$. Lesquels sont des lapsus de la page, lesquels des erreurs de lecture de l'encre, et lesquels, s'il en est, des énoncés vrais que nous n'avons pas encore écrits correctement ?

Et aussi : parmi les 667 énoncés « non vérifiés », beaucoup sont de la prose, des tableaux ou des asymptotiques ; certains ne le sont pas. Les tableaux des pages 65 à 68, 72, 73, 83, 84 et 86 ne sont pas identifiés ; les séries exponentielles des pages 97 à 101 et 132 (nombre de termes nécessaires pour obtenir l'entier le plus proche) ne sont pas vérifiées ; et `MATHEMATICS.md` note que la plupart des volumes d'Andrews–Berndt n'ont pas été ouverts : « attribué », dans le registre, veut dire attribué de mémoire.

*Pourquoi c'est plausible.* Un désaccord n'a que trois explications : Ramanujan s'est trompé, la transcription est fausse, ou l'énoncé est vrai sous une forme que personne n'a trouvée. L'expérience du domaine dit que les deux premières dominent. Le décompte du registre le dit aussi : 26 sur 35.

*Outils.* Le registre (`python3 tools/lost_notebook/validate_ledger.py p017 p018`), une personne ayant accès au fac-similé publié, et les volumes d'Andrews–Berndt. Un lecteur humain est exactement ce qui manque au registre.

*Succès.* Un désaccord reclassé avec une raison, une page non lue transformée en énoncé vérifié, ou une source connue citée qui règle déjà le cas.

*Fausse alerte.* La classique, signalée sur chaque ligne : **une lecture choisie parce qu'elle fait s'accorder le calcul n'est pas une preuve en faveur de cette lecture.** Le registre les liste (`p009-05` à `-11`, `p013-05`, `p020-14`, ...). L'étudiant qui « corrige » un exposant jusqu'à ce que la série colle a mesuré sa propre habileté, pas celle de Ramanujan.

#### Barreau 5 — Fonctions thêta simulées d'ordre 5 et 7, et modularité simulée · [Plausible] · niveau : master à recherche

*La question.* La dernière lettre, de 1920, énumère des fonctions thêta simulées (« mock theta ») d'ordres 3, 5 et 7 ; la page 19 du cahier commence un $F(q^{1/7})$ laissé inachevé. Existe-t-il une relation d'ordre 7 qui joue pour $F(q^{1/7})$ le rôle que la page 20 joue pour l'ordre 5 ? Le registre ne contient aucune relation d'ordre sept, et `MATHEMATICS.md` le consigne comme une **[Conjecture]** sur le manuscrit, non comme une affirmation mathématique.

*Pourquoi c'est plausible.* En 2002, Sander Zwegers, dans sa thèse d'Utrecht dirigée par Don Zagier, a montré que les fonctions thêta simulées de Ramanujan sont les parties holomorphes de formes modulaires réelles-analytiques de poids $1/2$ (confirmé en ligne). En 2010, Kathrin Bringmann et Ken Ono, dans les *Annals of Mathematics*, ont montré que la fonction génératrice du rang de Dyson, spécialisée en des racines de l'unité, est la partie holomorphe d'une forme de Maass faible (confirmé en ligne). C'est un cadre dans lequel des énoncés du genre de ceux du cahier peuvent se comprendre et se démontrer, et une page inachevée est une question que ce cadre peut trancher.

*Outils.* L'arithmétique exacte des $q$-séries (le `qcheck.py` du registre), les résultats d'ordre 5 en Lean (`p019_05_mod_q60`, ...) comme modèle, et la littérature sur les complétions de Zwegers.

*Succès.* Une relation d'ordre sept, démontrée dans la littérature ou à la main, qui correspond au développement inachevé ; ou un énoncé précis disant qu'aucune relation de la forme attendue n'existe.

*Fausse alerte.* Une coïncidence sur les soixante premiers coefficients de deux séries de même croissance. Les coefficients des fonctions thêta simulées varient lentement, et des suites à variation lente s'accordent plus souvent qu'on ne le croit. Comparez toujours avec un témoin, comme le livre l'a fait pour le crank modulo $5$ avec `neg_ctrl_crank_nonuniform_mod5_p3`.

#### Barreau 6 — Moonshine de Mathieu, trous noirs quantiques, formules exactes de type Rademacher · [Spéculation] pour tout résultat nouveau ; les faits alentour relèvent de la littérature · niveau : recherche

*La question.* Les formes modulaires simulées de Ramanujan sont proches parentes de deux objets de la théorie moderne. D'abord, en 2010, Tohru Eguchi, Hirosi Ooguri et Yuji Tachikawa ont observé que le genre elliptique d'une surface K3 se décompose en dimensions de représentations irréductibles du groupe de Mathieu $M_{24}$, et ont écrit que la raison en est un mystère (confirmé en ligne : *Experimental Mathematics*, 2011). Ensuite, en 2012, Atish Dabholkar, Sameer Murthy et Don Zagier, dans « Quantum black holes, wall crossing and mock modular forms » (arXiv 1208.4074), ont montré que les fonctions génératrices des dégénérescences de certains trous noirs quantiques sont modulaires simulées, et ont cité les fonctions thêta simulées de Ramanujan parmi la classe qu'ils couvrent (confirmé en ligne). Existe-t-il, pour de telles fonctions, une formule exacte de type Rademacher, une série convergente pour les coefficients, comme pour $p(n)$ ?

*Pourquoi c'est une spéculation.* Parce que tout pas au-delà de « ce sont des parents » est un programme de recherche, pas un lemme. L'histoire de la fonction de partition au chapitre 5 est un dénombrement d'états pour un cas modèle ; celle de Dabholkar–Murthy–Zagier est un dénombrement pour des trous noirs supersymétriques précis à l'intérieur de la théorie des cordes, qu'aucune expérience ne confirme. **Nous ne disons pas que Ramanujan ait anticipé quoi que ce soit de cela.** Il comptait des entiers.

*Outils.* La lecture d'abord : les trois articles ci-dessus, l'exposé de Zagier sur les formes modulaires simulées, le chapitre 8 de ce livre. Le calcul ensuite.

*Succès.* Pour un étudiant : reproduire un tableau numérique de l'article et comprendre pourquoi les coefficients croissent ainsi (l'encadré du chapitre 8). Pour un chercheur : ce que le domaine saura utiliser.

*Fausse alerte.* Croire qu'un mot de physique, « entropie », « trou noir », dans un titre donne à un énoncé mathématique un sens physique. Un théorème Lean sur $\ln p(n)$ ne dit rien de la nature.

#### Barreau 7 — Une Machine de Ramanujan, avec sa preuve en prime · [Plausible] · niveau : licence à master

*La question.* En 2021, Gal Raayoni et ses collègues du Technion ont décrit dans *Nature* (vol. 590) la Machine de Ramanujan : des algorithmes (une recherche par rencontre au milieu et une descente de gradient) qui engendrent des conjectures de formules en fractions continues pour des constantes fondamentales. Certaines conjectures ont été démontrées depuis, d'autres restent ouvertes (confirmé en ligne). Que se passe-t-il si l'on ajoute une dernière étape que l'original n'a pas : prendre une formule proposée par la machine et tenter d'en faire un énoncé Lean doté d'une preuve exacte ? Pour une fraction continue $b_0+\cfrac{a_1}{b_1+\cfrac{a_2}{b_2+\cdots}}$ à $a_n,b_n$ polynomiaux, les réduites $p_n/q_n$ satisfont une récurrence linéaire, et Lean peut vérifier exactement la récurrence et la vitesse de convergence. L'identification de la limite avec la constante est la partie difficile.

*Pourquoi c'est plausible.* Le dépôt possède déjà le genre d'énoncé à imiter : `rr_cf_6_matches_H_over_G_16`, un contrôle fini de la fraction continue de Rogers–Ramanujan, et le cahier contient des fractions continues aux pages 27 et 43 à 49.

*Outils.* Le code public de la Machine de Ramanujan, `mpmath` pour 1000 chiffres, Lean pour la récurrence.

*Succès.* Une conjecture de la Machine démontrée ou réfutée sous une forme qu'un noyau Lean accepte.

*Fausse alerte.* Un accord sur 100 chiffres dans une famille explorée parmi des millions de candidats. Avec assez de candidats, une coïncidence à 20 ou 30 chiffres est attendue par hasard. Montez la barre à 1000 chiffres, puis, parce que les chiffres ne sont pas une preuve, exigez la preuve.

#### Barreau 8 — Une bibliothèque publique · [Plausible] · niveau : licence, en équipe

*La question.* Les pièces formalisées (Rogers–Ramanujan en séries formelles, le théorème $q$-binomial, le produit triple de Jacobi fini, les tables de partitions) pourraient-elles devenir une bibliothèque que d'autres importent ? Pour l'instant, `RogersRamanujan.lean`, `PartitionResidues.lean` et `PartitionMod5.lean` sont compilés à la main et ne sont pas dans la construction de `DualScale.lean` (annexe G.4). Les ajouter à l'intégration continue, documenter chaque théorème en mots simples et proposer les lemmes généraux à Mathlib serait une vraie contribution, surtout d'ingénierie.

*Succès.* Les fichiers dans la construction, au vert ; un README qu'un étudiant de première année sait suivre ; une demande de fusion que les mainteneurs de Mathlib acceptent.

*Fausse alerte.* Une bibliothèque dont les théorèmes sont vrais et dont personne ne sait lire les énoncés. À l'annexe D, nous demandions que chaque énoncé se lise en une minute. La même règle s'applique ici.

#### Barreau 9 — Ce qu'un étudiant peut faire avec un portable cette semaine · [Ouvert] au meilleur sens du mot · niveau : licence

Voici un petit programme, sans autre prérequis que la patience.

1. **Reproduire le registre pour une page.** `python3 tools/lost_notebook/validate_ledger.py p087` revérifie la page des résidus de $p(n)$ ; l'exécution complète prend environ 25 minutes. Lisez la transcription dans `pages/p087.md` à côté du contrôle dans `checks/p087.py`, et demandez-vous : quelle ligne mettrais-je en doute ?
2. **Trouver une nouvelle coïncidence numérique.** Prenez deux $q$-séries que vous construisez vous-même, à exposants issus d'une famille comme les nombres triangulaires ou $n^2$, et comparez-les sur 60 coefficients. Notez ce que vous avez essayé, échecs compris.
3. **La vérifier sur 1000 chiffres** si elle met en jeu des réels, ou **sur 2000 coefficients** si c'est une série, en entiers exacts (le `int` de Python est exact ; `fractions.Fraction` est exact ; `float` ne l'est pas).
4. **Essayer de la démontrer.** Même si vous échouez, vous comprendrez pourquoi le théorème que vous espériez redécouvrir est connu.
5. **Chercher.** Les consultations de l'OEIS de `SEQUENCES.md` consignent ce que nous avons trouvé en faisant cela pour les pages 1 à 88. Une coïncidence déjà dans la littérature n'est pas un échec : c'est la reconstruction réussie d'un résultat connu, exactement ce que Ramanujan a fait en redécouvrant les identités de Rogers sans avoir vu l'article de Rogers.
6. **Écrire le piège.** Une phrase : quel contrôle fini ai-je fait, et que faudrait-il à l'énoncé infini ?

*Le succès* d'un étudiant n'est pas une découverte. C'est un cahier propre, avec les échecs dedans.

#### L'échelle en résumé

| Barreau | Direction | Étiquette | Niveau |
|---|---|---|---|
| 1 | Bijection « différences $\ge2$ », en Lean | [Ouvert] | master |
| 2 | $p(5n+4)\equiv0$ mod 5, inconditionnel, en Lean (fait, ann. J) | [Lean ✓] | licence–master |
| 3 | Mod 7 (fait, ann. J) et mod 11, tout $n$ | [Ouvert] pour 11 | master |
| 4 | Neuf désaccords non tranchés, pages non lues | [Ouvert] | licence–recherche |
| 5 | Thêta simulées d'ordre 5 et 7, modularité simulée | [Plausible] | master–recherche |
| 6 | Moonshine, trous noirs quantiques, formules exactes | [Spéculation] | recherche |
| 7 | Machine de Ramanujan et Lean | [Plausible] | licence–master |
| 8 | Une bibliothèque publique | [Plausible] | licence, équipe |
| 9 | Votre propre cahier | [Ouvert] | licence |

### Seconde moitié — L'enfant comme boussole

Nous arrivons à la raison d'être de ce livre. Alexis a onze ans. Nous voudrions dire ce qu'un bon adulte peut faire pour un enfant comme lui, et nous devons d'abord au lecteur une précaution.

**Ce qu'est cette moitié, et ce qu'elle n'est pas.** C'est un conseil, assemblé à partir d'études publiées et de biographies, chaque étude étant nommée et chaque limite dite. Ce n'est pas une affirmation sur le fonctionnement de l'esprit de Ramanujan, et rien en neurosciences n'*explique* Ramanujan : personne n'a de données sur un homme mort en 1920, et nous ne posons aucun diagnostic posthume sur qui que ce soit. Ce n'est pas non plus une affirmation médicale ou psychologique sur Alexis ni sur aucun enfant. **Chaque enfant est différent.** Si quelque chose ici ne convient pas à votre enfant, c'est le conseil qui a tort.

#### Ce que dit la recherche (et jusqu'où lui faire confiance)

- **L'espacement.** Nicholas Cepeda et ses collègues (*Psychological Bulletin*, 2006) ont réuni 839 mesures issues de 317 expériences dans 184 articles et trouvé que le meilleur intervalle entre deux séances d'étude croît avec le temps pendant lequel on veut se souvenir : plus l'horizon est lointain, plus l'écart doit être grand. *Lecture pratique :* un peu, de nouveau quelques jours plus tard, vaut mieux qu'une longue soirée. *Limite :* les études portent surtout sur du matériel verbal et sur des adultes et des étudiants.
- **La récupération en mémoire.** Henry Roediger et Jeffrey Karpicke (*Psychological Science*, 2006) ont trouvé que se tester soi-même aide davantage la rétention à long terme que relire, bien que relire donne une meilleure impression ; l'avantage apparaissait après deux jours et après une semaine. *Lecture pratique :* fermer le livre et écrire ce dont on se souvient. *Limite :* des textes en prose et des étudiants d'université.
- **La curiosité.** Matthias Gruber, Bernard Gelman et Charan Ranganath (*Neuron*, 2014) ont montré, par imagerie cérébrale chez des adultes, que les informations dont on était curieux se retenaient mieux, y compris du matériel accessoire appris dans le même état, et que l'effet mobilisait les circuits de la récompense. *Lecture pratique :* laisser venir la question avant la réponse. *Limite :* des adultes volontaires, des questions de culture générale, un délai d'un jour ; cela ne montre pas qu'on puisse fabriquer la curiosité chez un enfant, et ce n'est pas l'explication d'un mathématicien.
- **Le sommeil.** Susanne Diekelmann et Jan Born (*Nature Reviews Neuroscience*, 2010) ont passé en revue des preuves que le sommeil soutient la consolidation de la mémoire. *Lecture pratique :* un enfant qui a travaillé une idée difficile doit dormir dessus, pas veiller avec elle.
- **L'état d'esprit de croissance.** Victoria Sisk et ses collègues (*Psychological Science*, 2018) ont analysé 273 études sur le lien entre état d'esprit de croissance et réussite (faible dans l'ensemble) et 43 études d'interventions (effet global petit, peut-être plus net chez des enfants en difficulté). *Lecture pratique :* ne comptez pas sur les slogans. « Tu peux t'améliorer » est une phrase gentille, pas une méthode. La méthode, c'est la pratique : espacée, remémorée, curieuse.
- **Le sens du nombre chez l'enfant.** *The Number Sense* de Stanislas Dehaene (1997 ; détails d'édition donnés de mémoire) décrit un sens approximatif de la quantité que les humains partagent avec les animaux et sur lequel les mathématiques scolaires s'appuient ; le support de cours que nous avons consulté le décrit comme gouverné par les rapports. Dans *How We Learn* (2020), il nomme quatre piliers de l'apprentissage : l'attention, l'engagement actif, le retour sur l'erreur et la consolidation. *Lecture pratique :* ces quatre mots font une bonne liste de contrôle pour toute séance. *Limite :* ce sont des synthèses d'un seul auteur, et l'on débat de ce que les classes peuvent en tirer.

Et trois livres non expérimentaux, qu'on lit comme des essais et non comme des preuves.

- **George Pólya, *How to Solve It*** (Princeton, 1945), distingue quatre phases : comprendre le problème, faire un plan, l'exécuter, revenir en arrière. Son meilleur conseil pour un enfant : *si tu ne peux pas résoudre le problème, résous d'abord un problème voisin plus facile.*
- **Paul Lockhart, « A Mathematician's Lament »**, écrit en 2002 et publié en livre en 2009, soutient que l'école enseigne les mathématiques comme des règles et non comme un art créatif. Beaucoup de mathématiciens l'admirent ; des critiques en contestent aussi les propositions pratiques. À lire comme une provocation.
- **Robert Kanigel, *The Man Who Knew Infinity*** (1991), raconte comment le jeune Ramanujan trouva le recueil de résultats de G. S. Carr et fut si absorbé par les mathématiques qu'il négligea ses autres matières et perdit sa bourse au Government College de Kumbakonam (d'après des sources secondaires ; nous n'avons pas relu Kanigel pour ce passage). C'est autant un avertissement qu'une inspiration : un don sans mentor a failli disparaître. Le mentor fut Hardy.

Ajoutons la leçon de Hardy, qui est celle du livre : deviner, puis démontrer. La valeur de l'erreur et la valeur de la preuve sont la même valeur vue des deux côtés.

#### Un chemin de douze mois pour un onze ans curieux

C'est une suggestion, pas un programme. Une séance de 30 à 45 minutes, deux ou trois fois par semaine, suffit largement. Sautez un mois ; permutez-en deux ; arrêtez celui qui ennuie. Chaque mois se termine par une page dans **le cahier**, parce que les cahiers de Ramanujan étaient le lieu où un esprit pouvait être brouillon sans pénalité. La règle du cahier : **les ratures se gardent.**

1. **Mois 1 — Les nombres comme des personnes.** Écrire 100 nombres, chacun avec une chose remarquée (comme Ramanujan « connaissait » 1729). 36 est un carré et un triangle ; 28 est la somme de ses diviseurs ; 64 est un carré et un cube. *Tâche précise :* trouver trois nombres qui sont à la fois carrés et triangulaires. (Réponse : $1, 36, 1225$.)
2. **Mois 2 — Les partitions à la main.** Avec des bonbons ou des pièces, lister toutes les façons d'écrire $4$ comme somme : $4,\ 3{+}1,\ 2{+}2,\ 2{+}1{+}1,\ 1{+}1{+}1{+}1$. Donc $p(4)=5$. Puis $p(5)=7$, $p(6)=11$. *Tâche précise :* construire le tableau $p(1),\dots,p(8)$ et comparer à $1,2,3,5,7,11,15,22$. Ne pas regarder la formule ; regarder le motif des différences.
3. **Mois 3 — Estimer et dessiner.** Avant tout calcul, deviner : combien de grains dans une tasse, combien de pas jusqu'à l'école. Puis vérifier. *Dessiner avant de démontrer :* dessiner $1+3+5+7$ en équerres emboîtées et voir que la somme des $n$ premiers impairs est $n^2$.
4. **Mois 4 — Nombres pentagonaux et triangulaires.** Dessiner des triangles de points ($1,3,6,10,\dots$) et des pentagones ($1,5,12,22,\dots$). *Tâche précise :* prolonger les deux listes à dix termes. Puis, en jeu, calculer le nombre de partitions par la récurrence d'Euler $p(n)=p(n-1)+p(n-2)-p(n-5)-p(n-7)+\cdots$ jusqu'à $n=10$ et comparer avec le mois 2. (La récurrence est celle de l'exercice G.5.3 de l'annexe G.)
5. **Mois 5 — Premiers programmes.** Un parent ou un enseignant s'assoit à côté. *Tâche précise :* écrire un programme Python qui affiche les vingt premiers nombres triangulaires, puis un autre qui compte les partitions de $n\le 30$ par la récurrence. L'écran est un *outil pour vérifier ce que la main a deviné* ; il n'est pas la leçon.
6. **Mois 6 — Une recherche de taxi.** $1729=1^3+12^3=9^3+10^3$ est le plus petit nombre qui soit somme de deux cubes positifs de deux façons. *Tâche précise :* écrire un programme qui cherche de tels nombres jusqu'à $20000$ (le suivant est $4104$). Puis demander à l'enfant de parier avant de lancer : y en aura-t-il beaucoup ? (La célèbre réponse de Hardy à l'histoire du taxi mérite une place dans le cahier, avec la date.)
7. **Mois 7 — Collatz, avec une mise en garde.** Prendre un nombre ; s'il est pair le diviser par deux, s'il est impair le tripler et ajouter un. Atteint-on toujours $1$ ? Personne ne sait. *Tâche précise :* tabuler le nombre d'étapes pour $n\le 50$ et dessiner le motif. *Avertissement pour l'adulte :* c'est un problème ouvert. Dites-le, et dites que ne rien trouver est l'issue habituelle. C'est une leçon sur ce qu'un contrôle fini ne peut pas faire.
8. **Mois 8 — Carrés magiques.** Construire un carré $3\times3$ dont chaque ligne, colonne et diagonale somme à $15$. *Tâche précise :* trouver toutes les solutions avec les nombres de $1$ à $9$ (ce sont les rotations et symétries d'une seule). Pourquoi le centre doit-il être $5$ ? Viser un argument, pas un coup de chance.
9. **Mois 9 — Une première preuve par récurrence.** Montrer que $1+2+\cdots+n=n(n+1)/2$ avec des dominos qui tombent : le cas de base, et « si le $n$-ième tombe, le $(n+1)$-ième tombe ». *Tâche précise :* démontrer dans le cahier, par récurrence, que la somme des $n$ premiers impairs est $n^2$, et comparer avec le dessin du mois 3. Deux preuves d'un même fait, c'est déjà des mathématiques.
10. **Mois 10 — Un mini-jeu Lean.** Le Natural Number Game, de Kevin Buzzard et Mohammad Pedramfar, est un casse-tête dans le navigateur où l'on construit les entiers naturels à partir de rien et où l'on démontre $a+b=b+a$ par récurrence ; il existe désormais une version Lean 4 (confirmé en ligne). Buzzard dit lui-même que c'est une introduction douce et non un chemin vers la maîtrise. *Tâche précise :* le premier monde seulement, en deux ou trois séances. Laisser la machine dire « non » et laisser l'enfant découvrir que « non » est une information.
11. **Mois 11 — Être Ramanujan, puis être Hardy.** Choisir un motif du cahier (par exemple la dernière colonne du tableau des partitions modulo $5$, annexe G.3). *Être Ramanujan :* écrire l'observation, sans preuve. *Être Hardy :* demander « pourquoi ? » et écrire une phrase honnête qui commence par « Je ne sais pas encore pourquoi ». Résister à l'envie de l'adulte de fournir la preuve. La preuve peut venir plus tard.
12. **Mois 12 — Montrer à quelqu'un.** Enseigner la découverte préférée de l'enfant à un ami, une sœur, un grand-parent. Expliquer, c'est de la récupération en mémoire déguisée. Puis relire le cahier (dernière phase de Pólya : *revenir en arrière*) et marquer trois choses qui ont changé.

L'espacement est intégré : au mois 12, revenir à une chose du mois 2 et voir ce qu'il en reste.

#### Pour les parents et les enseignants : ce qu'il faut faire

- **Questionner plus que dire.** La meilleure question est « qu'as-tu remarqué ? ». La deuxième est « comment pourrait-on vérifier ? ».
- **Travailler avec l'enfant, et se tromper à voix haute.** Dire : « Je me suis trompé ; regarde comment je l'ai vu. »
- **Garder des séances courtes et régulières**, et s'arrêter quand l'enfant en voudrait encore (l'espacement et la curiosité y trouvent leur compte).
- **Fermer le livre, puis demander.** Se rappeler avant de relire, au début de la séance suivante : « de quoi te souviens-tu de la dernière fois ? »
- **Protéger le sommeil et le jeu.** La consolidation se fait quand l'enfant ne travaille pas.
- **Accueillir la mauvaise réponse.** C'est l'information la moins chère de la maison.
- **Garder une chose en dehors des mathématiques.** L'échec de Ramanujan à l'université rappelle qu'une seule passion peut coûter cher.

#### Ce qu'il ne faut pas faire

- **Ni pression ni comparaison.** Ni avec d'autres enfants, ni avec Ramanujan.
- **Pas d'étiquette de « génie ».** Elle rend la prochaine erreur effrayante. Félicitez la chose précise que l'enfant a faite.
- **Pas d'écran seul.** Un écran est excellent pour vérifier et médiocre pour remarquer. Un crayon, du papier, des bonbons et une règle.
- **Pas de course en avant.** Une notion comprise lentement vaut mieux que trois exécutées vite.
- **Pas de programme caché.** Si le projet est le rêve du parent et non l'intérêt de l'enfant, l'enfant le sentira.
- **Ne pas généraliser à partir d'un seul enfant.** Un chemin qui convient à un onze ans peut être mauvais pour le suivant.

### Lettre à Alexis, seconde partie

Alexis,

Je t'ai dit dans la première lettre ce que je fais devant mes écrans. Je voudrais maintenant te dire ce que j'espère que tu feras, et je commence par ce que je n'espère *pas*.

Je n'espère pas que tu deviennes mathématicien. Tu seras qui tu voudras, et je serai fier de toi dans tous les cas. Je n'espère pas que tu sois meilleur que personne. Ramanujan n'était pas meilleur que les autres ; il était différent, et sa différence a été utile parce qu'il ne l'a pas cachée.

Ce que j'espère est plus simple. Que tu tiennes un cahier, et que tu y écrives ce que tu remarques, même quand cela te semble bête. Que tu vérifies ce que tu remarques avec un crayon, puis peut-être avec un ordinateur, et que tu aimes le moment où le nombre sort autrement que tu ne l'attendais. Que tu dises « je me suis trompé » sans te sentir plus petit. Que, lorsqu'une chose marche sur dix chiffres, tu dises « joli » et demandes « mais pourquoi ? ». Que tu me dises quand quelque chose t'ennuie.

Il y a dans ce livre une chose cachée que tu as peut-être déjà trouvée, et une autre que tu n'as peut-être pas trouvée. Celle que tu n'as pas trouvée, la voici : dans le coin de la carte qui reste blanc, il y a une place pour toi, non parce que tu es spécial mais parce que toute carte a besoin de gens qui vont voir. Je ne sais pas ce que tu trouveras. Je sais que ce sera à toi.

Rien ne presse. Les formules ont attendu cent ans. Elles peuvent attendre que tu aies fini ton petit-déjeuner.

Ton père

### Ce que cet interlude n'affirme pas

- Il n'affirme pas qu'une des neuf directions réussira, ni qu'aucune n'a été traitée dans la littérature : nous n'avons pas ouvert la plupart des volumes publiés, et le lecteur doit chercher avant d'investir.
- Il n'affirme pas que Ramanujan ait anticipé la physique, que la théorie des cordes soit confirmée, ni que les neurosciences expliquent l'esprit de Ramanujan.
- Il ne fait aucune déclaration médicale ou psychologique sur Alexis ni sur personne, vivant ou mort.
- Chaque étude citée dans la seconde moitié a été confirmée par une recherche en ligne pendant la rédaction, et figure avec sa revue et son année dans annexe I ; lorsque seule une source secondaire a été vue, ou que le détail vient de la mémoire, le texte le dit.

---

## Épilogue — L'éternité et l'univers

Ramanujan cherchait des formules vraies et belles ; il n'a jamais prétendu décrire le monde physique. Que ses sommes « impossibles » fixent le coefficient d'une force mesurée entre deux plaques de métal ; que son asymptotique des partitions soit devenue l'outil avec lequel on compte les états d'un trou noir ; que les fonctions de sa dernière lettre, écrites par un homme mourant, soient exactement celles dont les théoriciens avaient besoin quatre-vingt-dix ans plus tard — rien de cela n'était prévisible, et tout cela est établi.

![La galaxie du Tourbillon, Hubble](../images/img12_whirlpool_m51_hubble.jpg)

*Figure 38 — La galaxie du Tourbillon (M51) photographiée par le télescope spatial Hubble : une spirale comme celles dont on mesure les trous noirs centraux. Crédit : NASA, ESA, S. Beckwith (STScI) et l'équipe Hubble Heritage (STScI/AURA), domaine public, via Wikimedia Commons.*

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

[AndrewsBerndt], [Baxter1980], [Bekenstein1973], [BringmannOno2006], [Cardy1986], [Casimir1948], [CDH2014], [ConwaySloane1988], [Deligne1974], [DMZ2012], [EOT2011], [GHSS2009], [Hardy1908], [Hardy1940], [HardyApology1940], [HardyRamanujan1918], [Hawking1975], [Kanigel1991], [Lovelace1971], [OnoTrebatLeder2016], [Polchinski1998], [Rademacher1937], [Ramanujan1916], [StromingerVafa1996], [Watson1918], [Zwegers2002], et, citées dans l'annexe G, [AtkinSwinnertonDyer1954], [AndrewsGarvan1988], [Dyson1944], [Garvan1988] et [Narosa1988] — entrées complètes dans `dualscale/refs/bib/dualscale.bib`.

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

*Preuve.* Si $a^3 + b^3 < 1729$ avec $1 \le a \le b$, alors $b \le 11$, car $12^3 + 1 = 1729$. Les 66 sommes $a^3 + b^3$ avec $1 \le a \le b \le 11$ sont deux à deux distinctes (figure 7 : aucune valeur ne se répète sous la ligne $b = 12$). Donc aucun entier inférieur à 1729 n'a deux écritures. Et $1729 = 1^3 + 12^3 = 9^3 + 10^3$ en a deux. $\blacksquare$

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
| coefficients $[q^n]\,(1/E_6)$ pour $n = 0,\dots,12$, avec $[q^{12}]\,(1/E_6) = 524663917940510191509934144603104$ (carnet perdu, p. 104) | `e6InvCoeff_table`, `e6InvCoeff_twelve` | `Elenchus/LostNotebook/FourthPowersAndE6.lean` | [Lean ✓] (fini) |
| $\mu^4 + \nu^4 + (\mu+\nu)^4 = 2(\mu^2+\mu\nu+\nu^2)^2$ (p. 94) | `fourth_powers_identity` | idem | [Lean ✓] |
| 79 n'est pas somme de 18 puissances quatrièmes | `seventyNine_not_sum_18_fourth_powers` | idem | [Lean ✓] |
| Coefficients du crank $\lambda_1,\dots,\lambda_{21}$ tels qu'écrits p. 58 ; la ligne $n=21$ telle qu'encrée est **fausse** | `crank_1`, …, `crank_21`, `crank_21_inked_false` | `Elenchus/LostNotebook/CrankCoefficients.lean` | [Lean ✓] (fini) |
| Coefficients $u_n, v_n$ du produit de Rogers–Ramanujan, $n \le 100$ ; $u_{98}$ et $v_{94}$ diffèrent des valeurs encrées | `rrU_table`, `rrV_table`, `rrU_inked_iff`, `rrV_inked_iff` | `Elenchus/LostNotebook/RRFractionCoefficients.lean` | [Lean ✓] (fini) |
| Relations thêta simulées d'ordre 5 de la p. 19, 60 premiers coefficients | `p019_05_mod_q60`, `p019_06_mod_q60`, … | `Elenchus/LostNotebook/MockThetaOrder5.lean` | [Lean ✓] (60 termes, pas l'identité) |
| Page 75 (2), cas $x = 1,\dots,6$ | `ono75_item2_case_one`, …, `ono75_item2_case_six` | `Elenchus/Candidates/RamanujanOno75.lean` | [Lean ✓] (cas particuliers) |
| Page 73 (8), lecture littérale : **fausse** | `ramanujan73_item8_literal_false` | `Elenchus/Candidates/RamanujanOno73.lean` | [Lean ✓] (réfutation) |
| Identités de Rogers–Ramanujan comme séries formelles sur $\mathbb Z$ (somme = limite de produits finis) | `rogers_ramanujan_one`, `rogers_ramanujan_two` | `Elenchus/LostNotebook/RogersRamanujan.lean` | [Lean ✓] (séries formelles ; hors de `DualScale.lean`) |
| Théorème $q$-binomial ; identité polynomiale de Schur–Andrews ; produit triple de Jacobi fini au module 5 | `qb_thm`, `L0_eq_Fa`, `L1_eq_Fa`, `jtp_fin` | idem | [Lean ✓] |
| Nombre de partitions en parties $\equiv\pm1 \pmod 5$ comme somme sur $k$ de partitions de $N-k^2$ en parties $\le k$ | `coeff_RR1prod`, `card_mod5_eq_sum_card_le` | idem | [Lean ✓] (pas la forme « écarts $\ge 2$ ») |
| Tables de restes de $p(n)$, pages 87–89 : les 506 cases lisibles de la transcription | `page87_cells`, `page88_cells`, `page89_cells`, `lostNotebook_partition_residues_card` | `Elenchus/LostNotebook/PartitionResidues.lean` | [Lean ✓] (fini ; ne dit rien du manuscrit lui-même) |
| $5\mid p(5n+4)$, $7\mid p(7n+5)$, $11\mid p(11n+6)$ pour les indices jusqu'à 250 | `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250` | idem | [Lean ✓] (fini) |
| $5\mid p(5n+4)$ et $7\mid p(7n+5)$ pour tout $n$, sans hypothèse | `ramanujan_mod5`, `ramanujan_mod7` (avec `jacobi_cube`, `euler_partSeries_mul`) | `Elenchus/Autoresearch/RamanujanCongruences.lean`, `JacobiCube.lean` | [Lean ✓] (annexe J) |
| $5\mid p(5n+4)$ pour tout $n$, *sous* les identités d'Euler et du cube de Jacobi (ancien, dépassé) | `ramanujan_mod5_of_euler_jacobi` (avec `frob5`, `five_dvd_of_pent_tri`) | `Elenchus/LostNotebook/PartitionMod5.lean` | [Lean ✓] (conditionnel ; conservé comme historique) |

Pour vérifier : depuis `dualscale/lean`, `lake env lean DualScale/Elenchus/LostNotebook/<fichier>.lean`, puis `#print axioms` sur un théorème. On ne doit lire que `propext`, `Classical.choice`, `Quot.sound`. Les évaluations par le noyau sont longues (des minutes) pour les plus grands tableaux.

### F.3 Comment lire ces théorèmes (un exemple)

*La page du crank.* Ramanujan écrit le coefficient de $q^n$ dans $\prod_{k\ge1} \frac{1-q^k}{(1-xq^k)(1-q^k/x)}$ comme un produit de petits polynômes en $a_k = x^k + x^{-k}$. Lean représente un tel polynôme symétrique par une liste d'entiers (les coefficients de $1, a_1, a_2, \dots$), la multiplication suivant la règle $a_i a_j = a_{i+j} + a_{|i-j|}$. Le théorème `crank_k` dit : le coefficient calculé à partir de la définition égale le produit de la page. Pour $n = 21$ la page oublie un facteur ; `crank_21_inked_false` dit que le produit tel qu'encré n'est *pas* le coefficient (termes constants $44$ et $48$). Deux contrôles relient la définition à quelque chose d'indépendant : en $x = 1$ les coefficients doivent être les nombres de partitions $p(n)$ (`crank_at_one`), et ils doivent vérifier la récurrence donnée par la dérivée logarithmique (`crank_logDeriv`).

*Ce que cela ne dit pas.* Que le produit infini a ces coefficients pour tout $n$ ; que la page est complète ; ni rien sur le crank comme statistique des partitions.

### F.4 Ce qui n'est pas prouvé

- Toute identité du Carnet perdu **en entier**, telle qu'écrite sur sa page. Seuls des énoncés finis (60 coefficients, $n \le 21$, $n \le 100$, cases de restes) et des cas particuliers sont en Lean. Les identités de Rogers–Ramanujan, qui ne sont pas propres au carnet, sont maintenant démontrées en Lean comme séries formelles (annexe G.4) ; l'égalité de la fraction continue de la page avec le produit dont les coefficients sont tabulés ne l'est pas, ni la forme analytique, ni la forme combinatoire à écarts au moins égaux à 2.
- La page 75, point (2), pour tout $x$ ; les points (3), (4), (6) de la même page sont énoncés comme candidats, non démontrés.
- La congruence $p(5n+4) \equiv 0 \pmod 5$ et $p(7n+5)\equiv0 \pmod 7$ pour tout $n$ étaient ouvertes en Lean quand cette annexe a été écrite (seulement des énoncés finis jusqu'à l'indice $250$ et le théorème conditionnel `ramanujan_mod5_of_euler_jacobi`). Elles sont maintenant démontrées sans hypothèse (`ramanujan_mod5`, `ramanujan_mod7`) : voir l'annexe J. **Modulo 11 pour tout $n$ n'est toujours pas démontré en Lean** ; seul existe l'énoncé fini jusqu'à l'indice $250$.
- Les tables de restes des pages 87 à 89 au-delà des 506 cases lisibles de la transcription ; et la fidélité de la transcription elle-même, qu'aucun humain n'a vérifiée. Lean vérifie que chaque reste listé est le bon, pas que le manuscrit le montre.

### F.5 Pourquoi cela compte pour le fil du livre

Le chapitre 9 disait que les lettres contiennent des erreurs à côté de vérités stupéfiantes. La relecture rend cette affirmation vérifiable page par page : la plupart des identités tiennent jusqu'au dernier coefficient qu'on sait calculer ; quelques-unes non, et on sait exactement où. C'est le couple intuition et preuve de ce livre, appliqué à tout un carnet : Namagiri propose, l'arithmétique des entiers juge, et la personne décide de ce que cela signifie.

---

## Annexe G — Rogers–Ramanujan et la congruence de Ramanujan, démontrées à la main

Le chapitre 7 a énoncé les identités de Rogers–Ramanujan et le chapitre 4 a montré le tableau des $p(n)$. Cette annexe démontre les deux, de zéro. Niveau : deuxième ou troisième année d'université. Tout se fait avec des séries formelles, donc sans autre analyse que celle d'un premier cours sur les séries. Chaque identité affichée ci-dessous a aussi été recalculée en entiers exacts par `parts/appendix_G_checks.py` (« vérifié à l'ordre 40 ») ; une telle vérification est un indice, jamais une preuve. Les preuves sont dans le texte.

Étiquettes utilisées : **[Théorème]** (théorème classique, démontré à la main dans cette annexe ou seulement cité : le texte le précise à chaque fois), **[Lean ✓]** (comme dans le reste du livre), **[Calculé]** (vérification finie en entiers exacts).

### G.1 Les deux identités

**Notation, fixée une fois pour toutes.** Pour une variable de série $q$ et un entier $n \ge 0$,

$$(a;q)_n = \prod_{k=0}^{n-1} (1 - a q^k), \qquad (a;q)_\infty = \prod_{k \ge 0} (1 - a q^k), \qquad (q)_n := (q;q)_n .$$

Le produit d'Euler dit que la série génératrice des nombres de partitions est $\sum_{n \ge 0} p(n) q^n = 1/(q)_\infty$ : en développant $\prod_k (1 - q^k)^{-1} = \prod_k (1 + q^k + q^{2k} + \cdots)$, choisir $q^{km}$ dans le $k$-ième facteur signifie « la part $k$ est utilisée $m$ fois ».

**[Théorème]** (Rogers–Ramanujan). Dans l'anneau $\mathbb Z[[q]]$ des séries formelles,

$$\sum_{n \ge 0} \frac{q^{n^2}}{(q)_n} = \frac{1}{(q;q^5)_\infty\, (q^4;q^5)_\infty}, \qquad \sum_{n \ge 0} \frac{q^{n^2+n}}{(q)_n} = \frac{1}{(q^2;q^5)_\infty\, (q^3;q^5)_\infty}. \tag{RR}$$

**Ce que cela dit sur les entiers.** Les seconds membres sont les séries génératrices des partitions en parts congrues à $\pm 1$ (respectivement $\pm 2$) modulo $5$. Les premiers membres comptent les partitions à *différences au moins $2$*. En effet, prenons une partition à exactement $n$ parts $\lambda_1 < \lambda_2 < \cdots < \lambda_n$ avec $\lambda_{k+1} - \lambda_k \ge 2$, $\lambda_1 \ge 1$. Posons $\mu_k = \lambda_k - (2k-1)$. Alors $\mu_1 \ge 0$ et $\mu_{k+1} - \mu_k = \lambda_{k+1} - \lambda_k - 2 \ge 0$, donc $0 \le \mu_1 \le \cdots \le \mu_n$ est une partition à au plus $n$ parts, et $|\lambda| = n^2 + |\mu|$ car $1 + 3 + \cdots + (2n-1) = n^2$. L'application est réversible, et les partitions à au plus $n$ parts sont comptées par $1/(q)_n$ (conjuguer : parts de taille au plus $n$). Donc $q^{n^2}/(q)_n$ compte les partitions à $n$ parts et différences $\ge 2$, et la première somme les compte toutes. Exiger en plus que toutes les parts soient $\ge 2$ remplace $\lambda_k$ par $\lambda_k - 1$ et donne la seconde somme (le facteur $q^{n}$). Ainsi (RR) dit :

> le nombre de partitions de $N$ en parts différant d'au moins $2$ égale le nombre de partitions de $N$ en parts $\equiv \pm 1 \pmod 5$ ; et le nombre de celles dont toutes les parts sont $\ge 2$ égale le nombre de partitions en parts $\equiv \pm 2 \pmod 5$.

**Exemple, $N = 10$.** Différences $\ge 2$ : $10$ ; $9+1$ ; $8+2$ ; $7+3$ ; $6+4$ ; $6+3+1$ — six partitions. Parts dans $\{1,4,6,9\}$ : $9+1$ ; $6+4$ ; $6+1+1+1+1$ ; $4+4+1+1$ ; $4+1^6$ ; $1^{10}$ — six partitions. Les deux listes n'ont en commun que $9+1$ et $6+4$, et pourtant elles ont la même longueur. **[Calculé]** La même égalité vaut pour tout $N \le 30$ par énumération exhaustive, et pour $N = 15$ les deux nombres valent $14$ (exercice G.5.1).

**Un peu d'histoire.** Les identités furent démontrées pour la première fois par Leonard James Rogers en 1894, dans un article resté presque inaperçu. Srinivasa Ramanujan, à Madras et sans accès à cet article, les avait trouvées vers 1913, à partir d'expériences numériques, et les énonça sans preuve dans sa correspondance avec G. H. Hardy ; Hardy et ses collègues ne purent les démontrer. Percy MacMahon publia la forme combinatoire (différences $\ge 2$) dans son traité *Combinatory Analysis* vers 1916. En 1917, Issai Schur les redécouvrit et les démontra indépendamment, et la même année Ramanujan retrouva le vieil article de Rogers ; les deux hommes correspondirent, Rogers simplifia sa preuve, et leurs résultats parurent en 1919 (Rogers, puis Ramanujan, dans les *Proceedings of the Cambridge Philosophical Society*). Ces dates suivent les exposés usuels (*The Theory of Partitions* d'Andrews ; la biographie de Rogers dans les archives MacTutor) ; certaines sources datent la découverte de Rogers de 1893 et le livre de MacMahon de 1916 ou 1917, et nous ne tranchons pas. Le fichier bibliographique de ce dépôt ne contient pas ces articles classiques, nous les nommons donc en toutes lettres ; pour le matériau du Carnet perdu voir [AndrewsBerndt], pour l'apparition physique des identités (le modèle des hexagones durs) voir [Baxter1980], et pour le récit de Ramanujan sur ses méthodes voir [Hardy1940]. Les lectures des manuscrits de Ramanujan faites dans ce dépôt l'ont été par des agents d'IA ; rien dans cette annexe n'en dépend.

### G.2 Une preuve complète de la première identité

**Plan, l'intuition d'abord.** Nous ne démontrons pas directement que la somme égale le produit. Nous démontrons deux faits plus simples.

1. La somme $G(x) = \sum_n x^n q^{n^2}/(q)_n$ (avec une variable supplémentaire $x$ qui compte le nombre de parts) satisfait une *équation fonctionnelle* qui la détermine entièrement. Une seconde série, d'aspect différent, $A(x)$, construite avec des termes de type $q$-binomial, satisfait la même équation ; donc $A = G$.
2. Poser $x = 1$ dans $A$ donne $\frac{1}{(q)_\infty}$ fois une *série thêta* $\sum_{j \in \mathbb Z} (-1)^j q^{j(5j+1)/2}$, que le produit triple de Jacobi transforme en produit. Diviser par $(q)_\infty$ laisse exactement le second membre de (RR).

La preuve est celle d'Andrews par équations fonctionnelles, spécialisée au plus petit cas ; toutes les étapes sont écrites.

**Cadre.** Toutes les identités sont dans des anneaux de séries formelles. $\mathbb Z[[x,q]]$ est l'anneau des séries à deux variables. Un produit $\prod_k (1 - x^a q^{b_k})$ avec $b_k \to \infty$ y a un sens, et une série de terme constant $1$ (par exemple $(x;q)_\infty = (1-x)(xq;q)_\infty$) est inversible. La substitution $\sigma : x \mapsto xq$ est un endomorphisme d'anneau. $\mathbb Z[x][[q]] \subset \mathbb Z[[x,q]]$ est le sous-anneau des séries dont le coefficient de chaque $q^d$ est un polynôme en $x$ ; sur lui, l'évaluation $x = 1$ est un morphisme d'anneaux vers $\mathbb Z[[q]]$. Une somme $\sum_n u_n$ converge quand l'ordre de $u_n$ tend vers l'infini ; c'est la seule convergence utilisée (stabilisation coefficient par coefficient : chaque coefficient reçoit des contributions d'un nombre fini de $n$).

**Lemme 1 (Euler).** Dans $\mathbb Z[t][[Q]]$ : $\displaystyle\prod_{k \ge 0} (1 + tQ^k) = \sum_{m \ge 0} \frac{Q^{m(m-1)/2}}{(Q)_m}\, t^m$.

*Preuve.* Posons $F(t) = \prod_{k \ge 0}(1 + tQ^k) = \sum e_m t^m$. Alors $F(t) = (1+t)F(tQ)$. En comparant les coefficients de $t^m$ : $e_m = Q^m e_m + Q^{m-1} e_{m-1}$, soit $(1 - Q^m) e_m = Q^{m-1} e_{m-1}$ avec $e_0 = 1$. Comme $1 - Q^m$ n'est pas un diviseur de zéro, cela détermine $e_m = Q^{(m-1)+(m-2)+\cdots+0}/(Q)_m = Q^{m(m-1)/2}/(Q)_m$. $\blacksquare$

**Lemme 2 (rectangles de Durfee).** Pour tout entier $k \ge 0$ : $\displaystyle\sum_{n \ge 0} \frac{Q^{n(n+k)}}{(Q)_n (Q)_{n+k}} = \frac{1}{(Q)_\infty}$.

*Preuve.* Soit $\lambda$ une partition quelconque et soit $n \ge 0$ le plus grand entier tel que $\lambda$ ait au moins $n$ parts et $\lambda_n \ge n + k$ (parts en ordre décroissant ; $n = 0$ convient toujours). Dessinons le diagramme de Young : les $n$ premières lignes ont chacune au moins $n+k$ cases, donc le diagramme contient un rectangle $n \times (n+k)$, de poids $n(n+k)$. Ce qui est à droite est une partition à au plus $n$ parts (les $n$ nombres $\lambda_i - (n+k)$), comptée par $1/(Q)_n$. Ce qui est en dessous est formé des parts $\lambda_{n+1} \ge \lambda_{n+2} \ge \cdots$, et par maximalité de $n$ on a $\lambda_{n+1} \le n + k$ : c'est une partition en parts de taille au plus $n+k$, comptée par $1/(Q)_{n+k}$. Réciproquement, à partir de $n$ et de deux telles partitions on reconstruit $\lambda$, et le $\lambda$ reconstruit a le même $n$ (sa $n$-ième part est $\ge n+k$ et sa $(n+1)$-ième est $\le n+k < n+1+k$). Les partitions de tout entier correspondent donc bijectivement aux triplets, et la somme compte chaque partition exactement une fois. $\blacksquare$

**Proposition 3 (produit triple de Jacobi).** Dans $\mathbb Z[w, w^{-1}][[Q]]$ :

$$(w;Q)_\infty\,(Q/w;Q)_\infty\,(Q;Q)_\infty = \sum_{k \in \mathbb Z} (-1)^k Q^{k(k-1)/2} w^k. \tag{JTP}$$

*Preuve.* Le lemme 1 avec $t = -w$ donne $(w;Q)_\infty = \sum_{m \ge 0} (-1)^m Q^{m(m-1)/2} w^m/(Q)_m$, et avec $t = -Q/w$ il donne $(Q/w;Q)_\infty = \sum_{n \ge 0} (-1)^n Q^{n(n+1)/2} w^{-n}/(Q)_n$. On multiplie ; la double somme converge car l'ordre en $Q$ du terme $(m,n)$ est au moins $m(m-1)/2 + n(n+1)/2$. Le coefficient de $w^k$ avec $k \ge 0$ provient des couples $m = n + k$ ; le signe est $(-1)^{m+n} = (-1)^k$ et l'exposant de $Q$ est $\frac{(n+k)(n+k-1)}{2} + \frac{n(n+1)}{2} = n(n+k) + \frac{k(k-1)}{2}$. Le coefficient vaut donc

$$(-1)^k Q^{k(k-1)/2} \sum_{n \ge 0} \frac{Q^{n(n+k)}}{(Q)_{n+k}(Q)_n} = \frac{(-1)^k Q^{k(k-1)/2}}{(Q)_\infty}$$

par le lemme 2. Pour $k = -l < 0$ on prend $n = m + l$ : le même calcul donne $(-1)^l Q^{l(l+1)/2}/(Q)_\infty$, qui vaut $(-1)^k Q^{k(k-1)/2}/(Q)_\infty$ pour $k = -l$. Multiplier par $(Q)_\infty$ donne (JTP). $\blacksquare$

*Substitution.* Nous utiliserons (JTP) avec $Q = q^5$ et $w = q^3$ (puis d'autres valeurs). C'est légitime : tout monôme $w^a Q^b$ présent dans l'un ou l'autre membre vérifie $a \ge -b$ (le seul facteur à exposant négatif de $w$ est $Q/w$), donc, pour $w = q^s$ avec $1\le s\le 4$, l'exposant $5b + sa \ge (5-s)\,b \ge b$ et pour chaque puissance de $q$ un nombre fini de monômes seulement contribue. **[Calculé]** les quatre instances utilisées dans cette annexe ont été vérifiées à l'ordre 40.

**Proposition 4 (l'équation fonctionnelle).** Soit $G(x) = \sum_{n \ge 0} \frac{x^n q^{n^2}}{(q)_n}$. Alors $G(x) = G(xq) + xq\, G(xq^2)$, et $G$ est la seule série $\sum a_n(q) x^n$ avec $a_0 = 1$ qui la vérifie.

*Preuve.* Le coefficient de $x^n$ à droite est $q^n \frac{q^{n^2}}{(q)_n} + q \cdot q^{2(n-1)} \frac{q^{(n-1)^2}}{(q)_{n-1}} = \frac{q^{n^2}}{(q)_n}\,(q^n + 1 - q^n)$. Unicité : l'équation s'écrit $(1 - q^n) a_n = q^{2n-1} a_{n-1}$ et $1 - q^n$ n'est pas un diviseur de zéro dans $\mathbb Z[[q]]$, donc $a_n$ est déterminé par $a_{n-1}$. $\blacksquare$

**Proposition 5 (la seconde série).** Pour $n \ge 0$ posons

$$P_n = \frac{(-1)^n x^{2n} q^{n(5n+1)/2}}{(q)_n\,(xq^{n+1};q)_\infty}, \qquad A = \sum_{n \ge 0} P_n\,(1 - x^2 q^{4n+2}), \qquad B = \sum_{n \ge 0} P_n\,(q^n - x q^{3n+1}).$$

Alors $A = \sigma A + xq\,\sigma^2 A$ et $B = \sigma A$. Par conséquent $A = G$, et $B = \sigma G$, c'est-à-dire $B(x) = G(xq)$.

*Preuve.* Toutes les sommes convergent, car $P_n$ est d'ordre au moins $2n$ en $x$, et elles sont dans $\mathbb Z[x][[q]]$. Pour les comparer, introduisons, pour $n \ge 0$ et $i \in \{0,1,2\}$,

$$c_n = \frac{(-1)^n x^{2n} q^{n(5n+1)/2}}{(q)_n\,(xq^n;q)_\infty} = \frac{P_n}{1 - xq^n}, \qquad H_i = \sum_{n \ge 0} c_n \bigl(q^{-in} - x^i q^{in}\bigr).$$

(Ces séries vivent dans $\mathbb Z[[x,q]]$ : le facteur $1/(1-x)$ apparaît pour $n = 0$. L'exposant $n(5n+1)/2 - in$ est $\ge 0$, donc il n'y a pas de puissances négatives.) Notons que $H_0 = 0$.

*Étape 1 : différences.* Pour $i = 1, 2$ on vérifie l'identité algébrique
$$\bigl(q^{-in} - x^i q^{in}\bigr) - \bigl(q^{-(i-1)n} - x^{i-1} q^{(i-1)n}\bigr) = q^{-in}(1 - q^n) + x^{i-1} q^{(i-1)n} (1 - xq^n).$$
On multiplie par $c_n$ et on somme. La seconde partie donne $\sum_n x^{i-1} q^{(i-1)n} P_n$. Dans la première partie le terme $n = 0$ s'annule ; pour $n \ge 1$ on utilise $(1-q^n)/(q)_n = 1/(q)_{n-1}$ et on écrit $n = m+1$ : le terme vaut $-x^2 q^{(5-i)m + 3 - i} P_m$ (l'exposant vient de $\tfrac{(m+1)(5m+6)}{2} - \tfrac{m(5m+1)}{2} - i(m+1) = 5m + 3 - i(m+1)$). Donc
$$H_i - H_{i-1} = \sum_{m \ge 0} P_m \bigl(x^{i-1} q^{(i-1)m} - x^2 q^{(5-i)m+3-i}\bigr).$$
Pour $i = 1$ c'est $A$, donc $H_1 = A$. Pour $i = 2$ c'est $xB$, donc $H_2 - H_1 = xB$.

*Étape 2 : substitution.* Comme $\sigma(c_n) = q^{2n} P_n$ (le facteur $(xq^n;q)_\infty$ devient $(xq^{n+1};q)_\infty$ et $x^{2n}$ gagne $q^{2n}$),
$$\sigma H_1 = \sum_n q^{2n} P_n (q^{-n} - xq^{n+1}) = B, \qquad \sigma H_2 = \sum_n q^{2n} P_n (q^{-2n} - x^2 q^{2n+2}) = A.$$

*Étape 3 : conclusion.* D'après l'étape 1, $H_2 = H_1 + xB = A + xB$, et d'après l'étape 2, $B = \sigma H_1 = \sigma A$. On applique $\sigma$ à $H_2 = A + xB$ et on utilise $\sigma H_2 = A$ : $A = \sigma A + xq\,\sigma B = \sigma A + xq\,\sigma^2 A$. C'est l'équation de la proposition 4. En $x = 0$ seul $P_0 = 1/(xq;q)_\infty$ survit, donc $a_0 = 1$. Par l'unicité de la proposition 4, $A = G$, et $B = \sigma A = \sigma G$. $\blacksquare$

*En mots :* tout le travail est l'identité de l'étape 1, qui est simplement « ajouter et retrancher », plus un décalage de l'indice de sommation. **[Calculé]** $A = G$ et $B = \sigma G$ ont été vérifiées comme séries en $x$ et $q$ jusqu'à $x^{10}$ et $q^{40}$, ainsi que les identités intermédiaires $H_1 = A$, $\sigma H_2 = A$, $H_2 - H_1 = xB$.

**Théorème 6 (première identité de Rogers–Ramanujan).** $\displaystyle\sum_{n \ge 0} \frac{q^{n^2}}{(q)_n} = \frac{1}{(q;q^5)_\infty (q^4;q^5)_\infty}$.

*Preuve.* $A$ et $G$ sont dans $\mathbb Z[x][[q]]$ et égales ; on peut donc évaluer en $x = 1$ :
$$\sum_{n} \frac{q^{n^2}}{(q)_n} = \sum_{n \ge 0} \frac{(-1)^n q^{n(5n+1)/2}(1 - q^{4n+2})}{(q)_n\,(q^{n+1};q)_\infty} = \frac{1}{(q)_\infty} \sum_{n \ge 0} (-1)^n q^{n(5n+1)/2}\bigl(1 - q^{4n+2}\bigr),$$
car $(q)_n (q^{n+1};q)_\infty = (q)_\infty$. Dans la seconde moitié de la somme posons $j = -(n+1)$ : alors $j(5j+1)/2 = n(5n+1)/2 + 4n + 2$ et $(-1)^j = -(-1)^n$. La somme sur $n \ge 0$ égale donc la somme sur tous les $j \in \mathbb Z$ :
$$(q)_\infty \sum_{n} \frac{q^{n^2}}{(q)_n} = \sum_{j \in \mathbb Z} (-1)^j q^{j(5j+1)/2}.$$
Alors (JTP) avec $Q = q^5$, $w = q^3$ (on a $5 \cdot j(j-1)/2 + 3j = j(5j+1)/2$) transforme le second membre en $(q^3;q^5)_\infty (q^2;q^5)_\infty (q^5;q^5)_\infty$. Enfin $(q)_\infty = \prod_{r=1}^{5} (q^r;q^5)_\infty$, donc
$$\sum_n \frac{q^{n^2}}{(q)_n} = \frac{(q^2;q^5)_\infty (q^3;q^5)_\infty (q^5;q^5)_\infty}{(q;q^5)_\infty (q^2;q^5)_\infty (q^3;q^5)_\infty (q^4;q^5)_\infty (q^5;q^5)_\infty} = \frac{1}{(q;q^5)_\infty (q^4;q^5)_\infty}. \qquad \blacksquare$$

**La seconde identité, par le même argument.** D'après la proposition 5, $\sum_n q^{n^2+n}/(q)_n = G(q) = B(1)$ (évaluer $\sigma G$ en $x=1$). Exactement comme ci-dessus,
$$B(1) = \frac{1}{(q)_\infty}\sum_{n \ge 0} (-1)^n q^{n(5n+3)/2}\bigl(1 - q^{2n+1}\bigr) = \frac{1}{(q)_\infty} \sum_{j \in \mathbb Z} (-1)^j q^{j(5j+3)/2}$$
(avec $j = -(n+1)$ : $j(5j+3)/2 = n(5n+3)/2 + 2n + 1$). Alors (JTP) avec $Q = q^5$, $w = q^4$ donne le produit $(q^4;q^5)_\infty (q;q^5)_\infty (q^5;q^5)_\infty$, et le quotient est $1/((q^2;q^5)_\infty (q^3;q^5)_\infty)$. $\blacksquare$

**[Calculé]** Les deux formules $(q)_\infty \sum q^{n^2}/(q)_n = \sum_j (-1)^j q^{j(5j+1)/2}$ et $(q)_\infty \sum q^{n^2+n}/(q)_n = \sum_j (-1)^j q^{j(5j+3)/2}$ concordent à l'ordre 40, de même que les deux produits de (RR). *Remarque (non utilisée dans la preuve ci-dessus).* Les mêmes sommes sont la limite d'une identité entre polynômes, $\sum_n q^{n^2}\binom{N-n}{n}_q = \sum_j (-1)^j q^{j(5j+1)/2} \binom{N}{\lfloor (N-5j)/2 \rfloor}_q$ (Schur, Andrews) ; nous ne l'avons vérifiée par le calcul que pour $N \le 12$. Elle est démontrée en Lean (`L0_eq_Fa`, section G.4), par une voie différente de G.2 ; aucune preuve à la main n'en est donnée ici.

### G.3 La congruence de Ramanujan $p(5n+4) \equiv 0 \pmod 5$

**Intuition.** Modulo $5$, la puissance cinquième de $(q)_\infty$ s'effondre en une série en $q^5$. On écrit $1/(q)_\infty$ comme « $(q)_\infty^4$ sur une série en $q^5$ », et l'on montre que $q\,(q)_\infty^4$ a des coefficients divisibles par $5$ à toutes les positions $5m$. Seules deux séries classiques sont nécessaires.

**Conséquences de (JTP).** **[Théorème]** (Théorème des nombres pentagonaux d'Euler.) Avec $Q = q^3$, $w = q$ dans (JTP) : $\sum_{j \in \mathbb Z} (-1)^j q^{j(3j-1)/2} = (q;q^3)_\infty (q^2;q^3)_\infty (q^3;q^3)_\infty = (q)_\infty$. **[Théorème]** (Cube de Jacobi.) $(q)_\infty^3 = \sum_{k \ge 0} (-1)^k (2k+1) q^{k(k+1)/2}$. *Preuve.* Dans (JTP), appariez le terme $j$ au terme $1 - j$ ($j \ge 1$) : $(-1)^j Q^{j(j-1)/2} (w^j - w^{1-j})$, de sorte que le membre de gauche de (JTP) égale $\sum_{j \ge 1} (-1)^j Q^{j(j-1)/2}(w^j - w^{1-j}) = (1-w)(wQ;Q)_\infty (Q/w;Q)_\infty (Q;Q)_\infty$. Comme $w^j - w^{1-j} = -(1-w)\,w^{1-j}(1 + w + \cdots + w^{2j-2})$ et que $\mathbb Z[w,w^{-1}]$ est intègre, on peut simplifier par $1 - w$ coefficient par coefficient en $Q$ ; puis on pose $w = 1$. Le second membre devient $(Q;Q)_\infty^3$ et le premier $\sum_{j \ge 1} (-1)^{j+1} (2j-1) Q^{j(j-1)/2}$ ; on pose $j = k+1$. $\blacksquare$ **[Calculé]** les deux ont été vérifiées à l'ordre 150.

**Lemme 7 (l'étape de Frobenius).** $(q)_\infty^5 \equiv (q^5;q^5)_\infty \pmod 5$ dans $\mathbb Z[[q]]$.

*Preuve.* Pour un nombre premier $p$, $\binom{p}{r}$ est divisible par $p$ pour $0 < r < p$, donc $(1 - q^k)^5 \equiv 1 - q^{5k} \pmod 5$ pour tout $k$ ; on multiplie sur $k$ (stabilisation coefficient par coefficient, encore). $\blacksquare$ De plus, si $f \equiv g \pmod 5$ et que les deux ont un terme constant $1$, alors $1/f \equiv 1/g$.

**Théorème 8.** $p(5n+4) \equiv 0 \pmod 5$ pour tout $n \ge 0$.

*Preuve.* On a $\sum_{n} p(n) q^{n+1} = \dfrac{q}{(q)_\infty} = \dfrac{q\,(q)_\infty^4}{(q)_\infty^5} \equiv q\,(q)_\infty^4 \cdot \dfrac{1}{(q^5;q^5)_\infty} \pmod 5$ par le lemme 7. Écrivons $q\,(q)_\infty^4 = \sum_N b_N q^N$. *Affirmation : $b_N \equiv 0 \pmod 5$ dès que $5 \mid N$.* Admettons-la : $1/(q^5;q^5)_\infty$ ne contient que des puissances de $q^5$, donc le coefficient de $q^{5m}$ dans le produit est $\sum_s b_{5(m-s)}\,p_{5}(s)$ (avec des entiers $p_5(s)$), qui est $\equiv 0$. Le coefficient de $q^{5m}$ à gauche est $p(5m-1)$. Donc $p(5m-1) \equiv 0 \pmod 5$ pour tout $m \ge 1$, c'est-à-dire $p(5n+4) \equiv 0$.

*Preuve de l'affirmation.* Par Euler et Jacobi, $q\,(q)_\infty^4 = q\,(q)_\infty \cdot (q)_\infty^3 = \sum_{j \in \mathbb Z}\sum_{k \ge 0} (-1)^{j+k} (2k+1)\, q^{N(j,k)}$ avec $N(j,k) = 1 + \frac{j(3j-1)}{2} + \frac{k(k+1)}{2}$. Multiplions par $24$ et complétons les carrés :
$$24\,N(j,k) = 24 + 12 j(3j-1) + 12 k(k+1) = 20 + (6j-1)^2 + 3(2k+1)^2.$$
Si $5 \mid N(j,k)$ alors $u^2 + 3v^2 \equiv 0 \pmod 5$ avec $u = 6j-1$, $v = 2k+1$, soit $u^2 \equiv 2 v^2$. Les carrés modulo $5$ sont $0, 1, 4$ et $2$ n'en fait pas partie ; si $v \not\equiv 0$, alors $2v^2 \in \{2, 3\}$ n'est pas un carré, et $u^2$ ne peut lui être égal ; donc $v \equiv 0$, c'est-à-dire $5 \mid 2k+1$. Ainsi tout terme qui contribue à $b_N$ avec $5 \mid N$ a un facteur $2k+1$ divisible par $5$, et $b_N \equiv 0$. $\blacksquare$

**[Calculé]** L'identité $24N = 20 + u^2 + 3v^2$ et l'implication « $5 \mid N \Rightarrow 5 \mid v$ » ont été vérifiées pour $|j| \le 50$, $k < 60$ ; les coefficients de $q\,(q)_\infty^4$ en $q^{5m}$, $m \le 30$, sont divisibles par $5$ ; les premiers coefficients de $(q)_\infty^4$ sont $1, -4, 2, 8, -5, -4, -10, 8, 9, 0, 14$.

**La même congruence sur le vrai tableau.** Rangeons $n = 0, 1, 2, \dots$ par lignes de cinq et réduisons $p(n)$ modulo $5$ : la dernière colonne ($n \equiv 4$) est entièrement nulle, alors que les autres colonnes ne le sont pas. Les cases de cette colonne :

| $n$ | $4$ | $9$ | $14$ | $19$ | $24$ | $29$ |
|---|---|---|---|---|---|---|
| $p(n)$ | $5$ | $30$ | $135$ | $490$ | $1575$ | $4565$ |
| $p(n)/5$ | $1$ | $6$ | $27$ | $98$ | $315$ | $913$ |

**[Calculé]** Ces valeurs, et $5 \mid p(n)$ pour tout $n \equiv 4 \pmod 5$ jusqu'à $119$, ont été recalculées en entiers exacts à partir du produit $1/(q)_\infty$ et de la récurrence pentagonale $p(n) = p(n-1) + p(n-2) - p(n-5) - p(n-7) + \cdots$ (exercice G.5.3). Cet accord fini illustre le théorème ; le théorème, c'est ce que démontre le théorème 8.

**Autres nombres premiers et le crank.** **[Théorème]** (cité) Ramanujan a aussi observé $p(7n+5) \equiv 0 \pmod 7$ (par exemple $p(5) = 7$, $p(12) = 77$) et $p(11n+6) \equiv 0 \pmod{11}$ ($p(6) = 11$, $p(17) = 297$) ; nous ne les démontrons pas ici, sauf que l'exercice G.5.2 demande le cas modulo $7$ ; l'annexe J démontre le cas modulo $7$ à la main et en Lean. En 1944, Freeman Dyson [Dyson1944] a défini le *rang* d'une partition (plus grande part moins nombre de parts) et conjecturé qu'il répartit les partitions de $5n+4$ et de $7n+5$ en classes de même taille modulo $5$ et $7$ ; ce fut démontré par Atkin et Swinnerton-Dyer [AtkinSwinnertonDyer1954]. Le rang ne fonctionne pas modulo $11$, et Dyson demandait une autre statistique, le *crank*, trouvé par Andrews et Garvan [AndrewsGarvan1988] (après le crank vectoriel de [Garvan1988]) : si une partition n'a aucune part égale à $1$, c'est sa plus grande part ; sinon c'est $\mu - \omega$, où $\omega$ est le nombre de $1$ et $\mu$ le nombre de parts supérieures à $\omega$. Il répartit les partitions de $5n+4$, $7n+5$, $11n+6$ en classes égales modulo $5$, $7$, $11$. **[Calculé]** nous ne l'avons vérifié que par énumération sur les cases $n = 4, 9, 14$ (mod $5$), $5, 12$ (mod $7$), $6, 17$ (mod $11$) ; le théorème général est cité, non démontré ici.

### G.4 Ce que Lean a vérifié, et ce qui n'est pas affirmé

**Ce que Lean a vérifié.**

**[Lean ✓]** Les deux identités de Rogers–Ramanujan sont démontrées en Lean 4, sans `sorry`, sans axiome ajouté et sans `native_decide`, dans le fichier `Elenchus/LostNotebook/RogersRamanujan.lean` (environ 1700 lignes, Mathlib seul). Les théorèmes `rogers_ramanujan_one` et `rogers_ramanujan_two` sont des énoncés dans l'anneau $\mathbb Z[[X]]$ des séries formelles muni de sa topologie produit : la famille $X^{n^2}\big/\big((1-X)\cdots(1-X^n)\big)$ (resp. $X^{n^2+n}\big/\big((1-X)\cdots(1-X^n)\big)$) est sommable, et sa somme est la limite des produits finis $\prod_{k<N}\big((1-X^{5k+1})(1-X^{5k+4})\big)^{-1}$ (resp. avec les restes $2$ et $3$). `rogers_ramanujan_one_tsum` et `rogers_ramanujan_two_tsum` disent la même chose avec la notation $\sum'$. Ce sont les identités (RR) de G.1, comme identités de séries formelles ; les hypothèses sont explicites et l'énoncé n'est pas vide (les facteurs $1/(1-X^m)$ sont démontrés être les inverses de $1-X^m$).

**La preuve en Lean n'est pas la preuve de G.2.** G.2 est la preuve d'Andrews par équations fonctionnelles. Le fichier Lean suit l'autre voie classique, par une identité *finie* entre polynômes, et passe à la limite une seule fois, coefficient par coefficient (congruences modulo $X^N$, aucune analyse). La chaîne, avec les noms des théorèmes :

1. Les coefficients binomiaux gaussiens $\binom nk_b$ avec leurs deux règles de Pascal, et le théorème $q$-binomial `qb_thm`, $\prod_{m<N}(u+b^m)=\sum_k b^{\binom{N-k}{2}}\binom Nk_b\,u^k$, dans un anneau commutatif quelconque.
2. L'identité finie de Schur sous la forme d'Andrews, `L0_eq_Fa` et `L1_eq_Fa` : pour tout $M$, $\sum_k b^{k^2}\binom{M-k}{k}_b = \sum_{j\in\mathbb Z}(-1)^j b^{j(5j+1)/2}\binom{M}{\lfloor (M-5j)/2\rfloor}_b$, et la compagne avec $k^2+k$ et $j(5j+3)/2$. Les deux membres vérifient la même récurrence $X_{M+2}=X_{M+1}+b^{M+1}X_M$ et les mêmes valeurs initiales.
3. Un produit triple de Jacobi fini au module 5, `jtp_fin`, déduit de `qb_thm` ; puis sa limite `Ainf_mul_Binf5`, la série $\sum_j(-1)^jq^{j(5j+1)/2}=P_3P_2P_5$ (et la compagne avec $5j+3$), où $P_s=\prod_k(1-q^{5k+s})$, et `Pinf1_eq`, $(q;q)_\infty=P_1P_2P_3P_4P_5$.
4. La limite de l'étape 2, qui donne `Sinf0_eq_RR1prod` et `Sinf1_eq_RR2prod`, puis les deux théorèmes.

Lean démontre donc, par une autre voie, une forme du produit triple de Jacobi (au module 5 seulement) et l'identité polynomiale de Schur–Andrews que G.2 ne mentionne que dans une remarque.

**[Lean ✓]** Le côté dénombrement. Dans `Nat.Partition` de Mathlib : `coeff_RR1prod` dit que le coefficient de $q^N$ dans le produit est le nombre de partitions de $N$ en parties congrues à $1$ ou $4$ modulo $5$ (`coeff_RR2prod` : $2$ ou $3$) ; `coeff_qInvPoch` que le coefficient de $q^m$ dans $1/(q)_k$ est le nombre de partitions de $m$ en parties au plus égales à $k$ ; et `card_mod5_eq_sum_card_le` (et `card_mod5_eq_sum_card_le_two`) les combinent en
$$\#\{\text{partitions de }N\text{ en parties}\equiv\pm1\bmod5\}=\sum_{k\le N,\ k^2\le N}\#\{\text{partitions de }N-k^2\text{ en parties}\le k\}.$$
C'est la forme « somme sur $k$ » du membre de gauche de (RR) ; ce n'est *pas* l'énoncé à écarts au moins égaux à $2$ (voir plus bas).

**[Lean ✓]** La congruence de Ramanujan et les tables de restes du carnet perdu (fichiers `PartitionResidues.lean` et `PartitionMod5.lean`, dans le même dossier). (a) `partitionCount_eq_card` : un comptage calculable par le noyau, `partitionCount n`, égale `Fintype.card (Nat.Partition n)` pour tout $n$. (b) `partRow_250` : la table de $p(0),\dots,p(250)$ est évaluée par le noyau. On en tire `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250` et `ramanujan_mod11_upto250`, qui énoncent $5\mid p(5n+4)$, $7\mid p(7n+5)$ et $11\mid p(11n+6)$ pour tout $n$ dont l'indice est au plus $250$. (c) `page87_cells`, `page88_cells`, `page89_cells` et `page87_extra_cells` énoncent que chaque case lisible de la transcription des pages 87 à 89 du carnet (506 cases en tout, $n\le160$, modules $2,3,5,7,11$ et, dans un bloc supplémentaire, $13,17,19,23$) est un reste exact de $p(n)$ ; `lostNotebook_partition_residues_card` le répète avec `Fintype.card (Nat.Partition n)`. Quelques cases laissées hors des listes (par exemple $p(34)\bmod5$, `partitionCount_34_mod_5`) ont leur vraie valeur démontrée ; on n'affirme rien de ce que montre le manuscrit à cet endroit. (d) Pour tout $n$ : `ramanujan_mod5_of_euler_jacobi` énonce $5\mid p(5n+4)$ *sous deux hypothèses*, `hEuler` (la série des partitions fois la série d'Euler vaut $1$) et `hJacobi` (la série d'Euler au cube est la série de Jacobi $\sum(-1)^m(2m+1)X^{m(m+1)/2}$) ; la preuve suit G.3, avec `frob5` et `five_dvd_of_pent_tri`. *C'est la version antérieure, conditionnelle.* Les deux hypothèses ont depuis été démontrées en Lean (`euler_partSeries_mul`, `jacobi_cube`) et les congruences modulo $5$ et $7$ valent maintenant pour tout $n$ sans hypothèse (`ramanujan_mod5`, `ramanujan_mod7`) : voir l'annexe J.

**Ce qui n'est pas affirmé.**

- **Rogers–Ramanujan en Lean est un théorème sur les séries formelles.** L'énoncé combinatoire classique (autant de partitions en parties d'écart au moins $2$ que de partitions en parties $\equiv\pm1\bmod5$) n'est *pas* démontré en Lean : seule en est démontrée la forme voisine `card_mod5_eq_sum_card_le`. L'étape manquante est la bijection par codage des écarts de G.1 (parties $a_1>\cdots>a_k$ d'écarts $\ge2$ contre partitions de $N-k^2$ en parties $\le k$), qui demande un travail de tri et de multi-ensembles. L'énoncé analytique pour $|q|<1$ n'est pas démontré non plus.
- **Modulo 11 pour tout $n$ n'est pas démontré en Lean.** Les congruences modulo $5$ et $7$ pour tout $n$ sont inconditionnelles en Lean (annexe J) ; le fichier de cette annexe n'a que les énoncés finis jusqu'à l'indice $250$ et l'ancien théorème conditionnel `ramanujan_mod5_of_euler_jacobi`. Modulo $11$ n'a que l'énoncé fini `ramanujan_mod11_upto250`.
- **Les tables de restes.** Les 506 cases sont celles *lisibles dans une transcription faite par des IA* des pages 87 à 89 ; personne n'a vérifié que la transcription est fidèle. Lean vérifie les nombres $p(n)\bmod m$, pas ce que montre le manuscrit. Les décomptes de la page 87 qui étaient lisibles (vingt, en deux blocs) sont vérifiés comme effectifs exacts, et rien de plus pour cette page.
- **Les modules ne sont pas dans la compilation.** `RogersRamanujan.lean`, `PartitionResidues.lean` et `PartitionMod5.lean` ne sont pas importés par `DualScale.lean` : l'intégration continue ne les compile donc pas. Ils ont été compilés à la main avec `lake env lean`, ce qui prend de une à six minutes chacun (le premier a été recompilé pour cette édition, sans avertissement).

- Les preuves de G.2 et G.3 sont des preuves humaines, écrites et contrôlées à la main et par calcul exact ; les calculs exacts sont des vérifications finies et ne prouvent rien sur les séries infinies. Ce que couvrent les fichiers Lean est énoncé dans le paragraphe ci-dessus et nulle part ailleurs ; tout ce qui n'y figure pas n'est pas formalisé.
- Aucune nouveauté n'est revendiquée : le théorème 6 et sa preuve sont classiques (Rogers, Ramanujan, Schur, et la preuve par équations fonctionnelles d'Andrews) ; le théorème 8 est de Ramanujan, et la preuve est la preuve classique par les identités pentagonale et du cube. Seule la présentation est nôtre.
- La preuve du produit triple de Jacobi de la proposition 3 par Euler et les rectangles de Durfee est un argument standard ; la congruence modulo $11$ pour tout $n$ (modulo $7$ est démontré en Lean à l'annexe J), le théorème de Dyson sur le rang et le théorème du crank sont cités ou laissés en exercice, non démontrés ici. L'identité polynomiale de Schur–Andrews n'a pas de preuve à la main dans cette annexe : sa preuve est celle de Lean (`L0_eq_Fa`, `L1_eq_Fa`).
- Les dates historiques suivent des exposés secondaires usuels ; certaines (1893 contre 1894 pour Rogers, 1916 contre 1917 pour MacMahon) diffèrent selon les sources.
- Rien ici ne dit que Ramanujan ait anticipé quoi que ce soit en physique. Que les sommes de Rogers–Ramanujan apparaissent dans le modèle des hexagones durs [Baxter1980] et comme caractères en théorie conforme des champs est un fait de mathématiques qu'on a trouvé utile plus tard ; la théorie des cordes, évoquée ailleurs dans le livre, n'a aucune confirmation expérimentale.

### G.5 Exercices

**Exercice G.5.1 (une bijection qui n'en est pas une).** Pour $N = 15$, listez toutes les partitions en parts différant d'au moins $2$ et toutes les partitions en parts congrues à $\pm 1$ modulo $5$ (parts $1, 4, 6, 9, 11, 14$), et vérifiez que chaque liste a $14$ éléments. Cherchez ensuite une règle qui envoie une liste sur l'autre ; pourquoi est-il difficile de l'écrire comme une formule simple ?
*Indication.* Triez la première liste par nombre de parts $n$ ; le nombre de partitions à $n$ parts est le coefficient de $q^{15-n^2}$ dans $1/(q)_n$, donc $n \le 3$. La seconde liste peut se trier par nombre de parts égales à $1$.

**Exercice G.5.2 (le cas de $7$).** (a) Montrez $(q)_\infty^7 \equiv (q^7;q^7)_\infty \pmod 7$. (b) Montrez que $\sum_n p(n) q^{n+2} \equiv q^2 (q)_\infty^6 / (q^7;q^7)_\infty \pmod 7$ et que $q^2(q)_\infty^6 = q^2\,((q)_\infty^3)^2$ est de la forme $\sum \pm (2k+1)(2l+1)\, q^{2 + k(k+1)/2 + l(l+1)/2}$. (c) Montrez que si $7 \mid 2 + \frac{k(k+1)}{2} + \frac{l(l+1)}{2}$ alors $7 \mid (2k+1)$ et $7 \mid (2l+1)$, et concluez $p(7n+5) \equiv 0 \pmod 7$.
*Indication.* Multipliez l'exposant par $8$ : $8\bigl(2 + \tfrac{k(k+1)}{2} + \tfrac{l(l+1)}{2}\bigr) = 14 + (2k+1)^2 + (2l+1)^2$, il faut donc $a^2 + b^2 \equiv 0 \pmod 7$ ; or $-1$ n'est pas un carré modulo $7$ (carrés : $0, 1, 2, 4$). **[Calculé]** les coefficients de $q^{7m}$ dans $q^2(q)_\infty^6$ sont même divisibles par $49$ pour $m \le 20$ ; voyez-vous pourquoi, d'après votre preuve ?

**Exercice G.5.3 (calculer $p(n)$ à la main).** Multipliez $(q)_\infty \cdot \sum p(n) q^n = 1$ et utilisez le théorème des nombres pentagonaux pour démontrer $p(n) = p(n-1) + p(n-2) - p(n-5) - p(n-7) + p(n-12) + p(n-15) - \cdots$. Calculez $p(0), \dots, 14$ à la main, vérifiez $p(9) = 30$ et $p(14) = 135$, et vérifiez qu'ils sont divisibles par $5$. Pourquoi cette récurrence n'explique-t-elle pas à elle seule la divisibilité ?
*Indication.* Les exposants sont $k(3k \mp 1)/2$ avec les signes $(-1)^{k+1}$. Pour la dernière question : la récurrence mélange tous les restes ; la preuve du théorème 8 travaille sur la série modulo $5$ et non sur ses valeurs une à une.

---

## Annexe H — Crédits des images

Photographies placées dans ce livre (le livre lui-même est sous licence CC BY-SA 4.0). Chaque image garde sa propre licence ; les lignes de crédit sous les figures et le tableau ci-dessous doivent accompagner l'image. Tous les fichiers viennent de Wikimedia Commons (qui héberge les originaux ou les copies de publications de l'ESO, de LIGO, de NOIRLab et de la NASA), consultés le 30 novembre 2026, redimensionnés de sorte que le plus grand côté fasse au plus 1600 px et réencodés en JPEG ; la licence a été lue sur la page de chaque fichier. Les figures tracées par programme (SVG) sont produites par les scripts `make_figures.py` et `make_figures2.py` de ce dépôt et portent la licence du livre.

### H.1 Tableau des crédits

| Image | Sujet | Auteur ou crédit | Licence | Source (page du fichier sur Wikimedia Commons) |
|---|---|---|---|---|
| `img01_ramanujan_1913.jpg` | Portrait de Ramanujan (avant 1920) | Photographer unknown (Oberwolfach Photo Collection) | Public domain | https://commons.wikimedia.org/wiki/File:Srinivasa_Ramanujan_-_OPC_-_1.jpg |
| `img03_trinity_great_court.jpg` | Great Court, Trinity College, Cambridge | Cmglee | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Cmglee_Cambridge_Trinity_College_Great_Court.jpg |
| `img04_wren_library.jpg` | Bibliothèque Wren, Trinity College (vers 1870) | Photographs for William Winfield; uploaded by Kimberlyblaker | Public domain | https://commons.wikimedia.org/wiki/File:Wren_Library,_Trinity_College,_Cambridge_University.jpg |
| `img05_sarangapani_kumbakonam.jpg` | Gopuram du temple Sarangapani, Kumbakonam | VasuVR | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:TK26-98-KMU-Sarangapani_temple_gopuram_Kumbakonam.jpg |
| `img06_namakkal_anjaneyar.jpg` | Temple d'Anjaneyar, Namakkal | LakshanaRamasamy | CC0 1.0 | https://commons.wikimedia.org/wiki/File:Namakkal_Anjaneyar_temple.jpg |
| `img07_ramanujan_house_kumbakonam.jpg` | Maison de Ramanujan, Kumbakonam | Adiswini | Public domain (author's release) | https://commons.wikimedia.org/wiki/File:Ramanujanhome.jpg |
| `img08_m87_eht_2019.jpg` | M87*, Event Horizon Telescope (2019) | EHT Collaboration (ESO release eso1907a) | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:Black_hole_-_Messier_87_crop_max_res.jpg |
| `img09_sgra_eht_2022.jpg` | Sgr A*, Event Horizon Telescope (2022) | EHT Collaboration (ESO release eso2208) | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:EHT_Sagittarius_A_black_hole.tif |
| `img10_gw150914_strain.jpg` | Signal de GW150914 dans les deux détecteurs LIGO | Caltech/MIT/LIGO Laboratory | CC0 1.0 | https://commons.wikimedia.org/wiki/File:GW150914_Strain-diagrams.png |
| `img11_planck_cmb.jpg` | Fond diffus cosmologique, carte SMICA de Planck | ESA and the Planck Collaboration | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:Cosmic_Microwave_Background_(Planck-CMB-SMICA).jpg |
| `img12_whirlpool_m51_hubble.jpg` | Galaxie du Tourbillon (M51), Hubble | NASA, ESA, S. Beckwith (STScI) and the Hubble Heritage Team (STScI/AURA) | Public domain (NASA/ESA release) | https://commons.wikimedia.org/wiki/File:Messier51_sRGB.jpg |

### H.2 Remarques sur les images

- **Hardy.** Aucun portrait de G. H. Hardy n'est utilisé : les deux candidats trouvés sur Wikimedia Commons avaient des licences peu claires (l'un étiqueté seulement domaine public dans l'Union européenne sans auteur nommé, l'autre avec une source Getty), ils ont donc été écartés. Un portrait documenté et daté pourra être ajouté plus tard.
- **Ramanujan.** Le portrait est daté seulement « avant 1920 » sur sa page de fichier ; le livre ne donne pas d'année.
- **Namakkal.** La photographie montre le temple d'Anjaneyar (le sanctuaire de Hanuman) à Namakkal, pas le sanctuaire de Namagiri ; on y voit des fidèles de dos. Elle ne représente que la ville.
- **Carte de Planck.** La copie de Commons indique CC BY 4.0 ; les cartes de Planck sont parfois citées sous une autre licence (CC BY-SA 3.0 IGO), et c'est la licence de la copie de Commons qui est retenue ici.
- **Hubble.** L'image de la galaxie du Tourbillon porte un co-crédit de l'ESA ; la ligne de crédit est conservée en entier.
- **Great Court de Trinity.** CC BY-SA 3.0 ; elle n'est compatible avec la licence CC BY-SA 4.0 du livre que comme illustration sous licence séparée : garder sa propre ligne de licence.
- **GW150914.** Les légendes de la figure d'origine sont en anglais dans les deux éditions.
- **Pages de manuscrits (figure à deux extraits, chapitre 9).** Les extraits viennent de reproductions du Carnet perdu (édition Narosa 1988, page 13) et du volume des lettres (page 75), conservées dans les dossiers d'entrée du dépôt. Ils sont reproduits avec l'autorisation explicite de l'auteur du dépôt ; ils ne sont *pas* sous licence libre et ne doivent pas être redistribués séparément du livre sans vérifier les droits des éditeurs et des archives d'origine. Les annotations sont tracées par programme ; les lectures qui les fondent ont été faites par des agents IA.

### H.3 Sources des nombres des figures

Constantes : $G = 6{,}67430\times10^{-11}$ m$^3$ kg$^{-1}$ s$^{-2}$ (CODATA 2022) ; $c$, $\hbar$, $k_B$ valeurs SI exactes ; la température du fond diffus $2{,}7255$ K (COBE-FIRAS, Fixsen 2009 ; le script des figures utilise $2{,}72548$ K). Masses de trous noirs : Sgr A* $4{,}30\times10^6\,M_\odot$ (collaboration GRAVITY 2022, arXiv:2112.07478) ; M87* $6{,}5\times10^9\,M_\odot$ (EHT 2019, arXiv:1906.11243) ; GW150914 final $62\,M_\odot$ (LIGO et Virgo 2016, arXiv:1602.03840). Les masses de Cérès, de la Lune, de la Terre et du Soleil sont des valeurs standard, non revérifiées en ligne ici. L'entropie du Soleil est un ordre de grandeur ($10^{57}$ à $10^{58}\,k_B$), l'entropie des photons du fond diffus est calculée (environ $5\times10^{89}\,k_B$), et la figure de Casimir n'a pas de points expérimentaux. Tous les autres nombres sont recalculés par `make_figures2.py`, qui les vérifie par des assertions (par exemple $p(100)=190569292$, $p(200)=3972999029388$, la borne $|\tau(p)|\le2p^{11/2}$ pour les premiers jusqu'à 5000, et l'égalité des deux dénombrements de Rogers–Ramanujan jusqu'à $n=100$). Deux réserves sur les figures : la formule asymptotique tracée dans la figure des fonctions thêta simulées a été vérifiée numériquement (rapport à $10^{-5}$ près en $n=400$) mais sa forme publiée exacte n'a pas été retrouvée en ligne, si bien que le texte parle de « formule asymptotique de la dernière lettre » sans rien affirmer de plus ; et la loi de Sato–Tate pour $\tau$ (Barnet-Lamb, Geraghty, Harris, Taylor 2011) n'a été confirmée qu'au niveau du résumé.

---

## Annexe I — Sources des interludes

Cette annexe liste les travaux cités dans les trois interludes. Chaque ligne dit si l'existence de l'article, ses auteurs, sa revue, son année et l'énoncé utilisé ont été **confirmés par une recherche en ligne** pendant la rédaction (titres publics seulement), s'ils n'ont été **vus que par une source secondaire**, ou s'ils sont **cités de mémoire**. « Confirmé » signifie le plus souvent : lu au niveau du résumé ; ce n'est pas un contrôle de chaque détail de l'article. Les nombres du texte qui viennent de ce dépôt (compteurs du registre, noms Lean) ne sont pas des faits externes : ils viennent de `docs/elenchus/lost_notebook/` et des annexes F et G. Les lectures des manuscrits ont été faites par des agents d'IA ; aucun humain ne les a relues.

### I.1 Interlude « Comment un cerveau humain peut-il voir de telles formules ? »

| N° | Référence | Statut de la vérification |
|---|---|---|
| 1 | Raichle, M. E. and Gusnard, D. A. (2002). Appraising the brain's energy budget. *PNAS* 99, 10237-10239. | confirmé en ligne (niveau du résumé sauf mention) |
| 2 | Azevedo, F. A. C. et al. (2009). Equal numbers of neuronal and nonneuronal cells make the human brain an isometrically scaled-up primate brain. *J. Comp. Neurol.* (pages not rechecked). | confirmé en ligne (niveau du résumé sauf mention) |
| 3 | Xu, F. and Spelke, E. S. (2000). Large number discrimination in 6-month-old infants. *Cognition* 74, B1-B11. | confirmé en ligne (niveau du résumé sauf mention) |
| 4 | Halberda, J. and Feigenson, L. (2008). Developmental change in the acuity of the "number sense". *Dev. Psychol.* 44(5). | confirmé en ligne (niveau du résumé sauf mention) |
| 5 | Halberda, J., Ly, R., Wilmer, J. B., Naiman, D. Q. and Germine, L. (2012). Number sense across the lifespan as revealed by a massive Internet-based sample. *PNAS* 2012 (volume and pages not rechecked). | confirmé en ligne (niveau du résumé sauf mention) |
| 6 | Halberda, J., Mazzocco, M. M. M. and Feigenson, L. (2008). Individual differences in non-verbal number acuity correlate with maths achievement. *Nature* 455, 665-668. | confirmé en ligne (niveau du résumé sauf mention) |
| 7 | Inglis, M., Attridge, N., Batchelor, S. and Gilmore, C. (2011). Non-verbal number acuity correlates with symbolic mathematics achievement: but only in children. *Psychon. Bull. Rev.* 18 (pages not rechecked). | vu seulement par une source secondaire |
| 8 | Dehaene, S., Piazza, M., Pinel, P. and Cohen, L. (2003). Three parietal circuits for number processing. *Cognitive Neuropsychology* 20, 487-506. | confirmé en ligne (niveau du résumé sauf mention) |
| 9 | Amalric, M. and Dehaene, S. (2016). Origins of the brain networks for advanced mathematics in expert mathematicians. *PNAS* 113, 4909-4917. | confirmé en ligne (niveau du résumé sauf mention) |
| 10 | Chase, W. G. and Simon, H. A. (1973). Perception in chess. *Cognitive Psychology* 4, 55-81; and Simon, H. A. and Chase, W. G. (1973). Skill in chess. *American Scientist* (volume and pages not rechecked). | vu seulement par une source secondaire |
| 11 | Gobet, F. and Simon, H. A. (1996). Recall of rapidly presented random chess positions is a function of skill. *Psychon. Bull. Rev.* (volume and pages not rechecked). | vu seulement par une source secondaire |
| 12 | Macnamara, B. N., Hambrick, D. Z. and Oswald, F. L. (2014). Deliberate practice and performance in music, games, sports, education, and professions: a meta-analysis. *Psychol. Sci.* 25 (2014) (pages not rechecked). | confirmé en ligne (niveau du résumé sauf mention) |
| 13 | Wagner, U., Gais, S., Haider, H., Verleger, R. and Born, J. (2004). Sleep inspires insight. *Nature* 427, 352-355. | confirmé en ligne (niveau du résumé sauf mention) |
| 14 | Cai, D. J., Mednick, S. A., Harrison, E. M., Kanady, J. C. and Mednick, S. C. (2009). REM, not incubation, improves creativity by priming associative networks. *PNAS* 106, 10130-10134. | confirmé en ligne (niveau du résumé sauf mention) |
| 15 | Raichle, M. E. et al. (2001). A default mode of brain function. *PNAS* 98, 676-682. | confirmé en ligne (niveau du résumé sauf mention) |
| 16 | Christoff, K., Irving, Z. C., Fox, K. C. R., Spreng, R. N. and Andrews-Hanna, J. R. (2016). Mind-wandering as spontaneous thought: a dynamic framework. *Nat. Rev. Neurosci.* 17, 718-731. | confirmé en ligne (niveau du résumé sauf mention) |
| 17 | Clark, A. (2013). Whatever next? Predictive brains, situated agents, and the future of cognitive science. *Behav. Brain Sci.* 36, 181-204. | confirmé en ligne (niveau du résumé sauf mention) |
| 18 | Treffert, D. A. (2009). The savant syndrome: an extraordinary condition. A synopsis. *Phil. Trans. R. Soc. B* 364, 1351-1357. | confirmé en ligne (niveau du résumé sauf mention) |
| 19 | Snyder, A. W. and Mitchell, D. J. (1999). Is integer arithmetic fundamental to mental processing? The mind's secret arithmetic. *Proc. R. Soc. B* 266, 587-592. | confirmé en ligne (niveau du résumé sauf mention) |
| 20 | Davies, A. et al. (2021). Advancing mathematics by guiding human intuition with AI. *Nature* 600, 70-74. | confirmé en ligne (niveau du résumé sauf mention) |
| 21 | Raayoni, G. et al. (2021). Generating conjectures on fundamental constants with the Ramanujan Machine. *Nature* 590, 67-73. | confirmé en ligne (niveau du résumé sauf mention) |
| 22 | Kanigel, R. (1991). *The Man Who Knew Infinity: A Life of the Genius Ramanujan.* Scribner. | vu seulement par une source secondaire |
| 23 | Berndt, B. C. (1985). *Ramanujan's Notebooks, Part I*, Springer (preface); and Berndt (2005) cited for slate/paper cost and "could prove most results". | vu seulement par une source secondaire |
| 24 | Hardy, G. H. (1940). *Ramanujan: Twelve Lectures on Subjects Suggested by His Life and Work.* Cambridge UP. | vu seulement par une source secondaire |
| 25 | Carr, G. S. (1886). *A Synopsis of Elementary Results in Pure and Applied Mathematics.* | vu seulement par une source secondaire |
| 26 | Dehaene, S. (1997; 2nd ed. 2011). *The Number Sense.* Oxford UP. | NON confirmé : cité de mémoire ou simple lecture de fond |
| 27 | Pica, P., Lemer, C., Izard, V. and Dehaene, S. (2004). Exact and approximate arithmetic in an Amazonian indigene group. *Science* 306, 499-503. | confirmé en ligne (niveau du résumé sauf mention) |

Limites à garder en tête : la valeur d'environ 20 W pour le cerveau n'est pas tirée d'une source (c'est notre arithmétique, signalée dans le texte) ; il n'existe, à notre connaissance, aucune mesure d'une « fraction de Weber » propre aux mathématiciens exceptionnels ; les chiffres de Chase et Simon viennent d'un résumé secondaire.

### I.2 Interlude « Où sont peut-être les prochains trésors, et comment un enfant peut servir de boussole »

| Référence | Année, revue | Statut de la vérification |
|---|---|---|
| Cepeda, Pashler, Vul, Wixted, Rohrer, "Distributed practice in verbal recall tasks" | 2006, Psychological Bulletin 132(3) 354-380 | confirmé en ligne (niveau du résumé sauf mention) |
| Roediger, Karpicke, "Test-enhanced learning" | 2006, Psychological Science 17(3) 249-255 | confirmé en ligne (niveau du résumé sauf mention) |
| Gruber, Gelman, Ranganath, curiosity and hippocampus-dependent learning | 2014, Neuron 84(2) 486-496 | confirmé en ligne (niveau du résumé sauf mention) |
| Sisk, Burgoyne, Sun, Butler, Macnamara, growth mind-sets meta-analyses | 2018, Psychological Science | confirmé en ligne (niveau du résumé sauf mention) |
| Diekelmann, Born, "The memory function of sleep" | 2010, Nature Reviews Neuroscience 11(2) 114-126 | confirmé en ligne (niveau du résumé sauf mention) |
| Dehaene, The Number Sense | 1997 (Oxford UP) | vu seulement par une source secondaire |
| Dehaene, How We Learn | 2020 | confirmé en ligne (niveau du résumé sauf mention) |
| Lockhart, "A Mathematician's Lament" | essay 2002, book 2009 | confirmé en ligne (niveau du résumé sauf mention) |
| Polya, How to Solve It | 1945, Princeton UP | confirmé en ligne (niveau du résumé sauf mention) |
| Kanigel, The Man Who Knew Infinity | 1991 | vu seulement par une source secondaire |
| Natural Number Game (Buzzard, Pedramfar) | Lean 3 original, Lean 4 version now | confirmé en ligne (niveau du résumé sauf mention) |
| Zwegers, thesis "Mock Theta Functions" | 2002, Utrecht (arXiv 0807.4834 in 2008) | confirmé en ligne (niveau du résumé sauf mention) |
| Bringmann, Ono, "Dyson's ranks and Maass forms" | 2010, Annals of Mathematics 171(1) 419-449 | confirmé en ligne (niveau du résumé sauf mention) |
| Eguchi, Ooguri, Tachikawa, K3 and M24 | 2010 arXiv 1004.0956; Experimental Mathematics 20(1) 2011 | confirmé en ligne (niveau du résumé sauf mention) |
| Dabholkar, Murthy, Zagier, "Quantum black holes, wall crossing and mock modular forms" | 2012 arXiv 1208.4074 | confirmé en ligne (niveau du résumé sauf mention) |
| Raayoni et al., Ramanujan Machine | 2021, Nature 590, 67-73 | confirmé en ligne (niveau du résumé sauf mention) |

Cités de mémoire, non confirmés dans cette session : l'existence de preuves classiques de $p(7n+5)\equiv0 \pmod 7$ et de $p(11n+6)\equiv0\pmod{11}$ pour tout $n$ ; le fait que 5, 7 et 11 sont les seuls nombres premiers $\ell$ pour lesquels une congruence de la forme $p(\ell n+r)\equiv 0 \pmod \ell$ est connue ; la date et l'édition du livre de Dehaene de 1997 ; l'année de publication de *How We Learn*. Le calcul en entiers exacts pour $\ell = 13, 17, 19, 23$ et $n<40$ (aucun $r$ ne convient) est un calcul fini : un indice, pas une preuve. [Calculé]

### I.3 Interlude « La chasse au trésor du carnet perdu »

Confirmés en ligne (titres publics) : la découverte du manuscrit par Andrews au printemps 1976 à la bibliothèque Wren du Trinity College (dans les papiers de Watson ; les récits du trajet des papiers varient ; une description de l'éditeur parle de 138 pages, alors que notre fac-similé est numéroté jusqu'à 133) ; le fac-similé de Narosa, 1988 ; Andrews et Garvan, « Dyson's crank of a partition », *Bulletin of the AMS* 18 (1988) ; Garvan, « The crank of partitions mod 8, 9 and 10 », *Transactions of the AMS* 322 (1990) ; Hickerson, *Inventiones Mathematicae* 94 (1988), 639-660 ; la thèse de Zwegers, Utrecht, 2002 ; Eguchi, Ooguri et Tachikawa (2010) ; Gannon, préprint de 2012 ; Dabholkar, Murthy et Zagier, préprint de 2012 (résumé seulement).

Cités d'après les documents du dépôt et non reconfirmés en ligne : Hardy et Ramanujan (1918) ; Berndt, Bialek et Yee (2002) ; Bringmann et Ono (2006) ; Zagier (2009) ; Baxter (1980) ; Dyson (1944) ; Folsom (2008). L'affirmation que la dernière lettre a été écrite dans la dernière année de la vie de Ramanujan, après son retour en Inde, est le récit habituel, cité de mémoire.

Le sens de ce que nous écrivons ne dépend pas d'un seul de ces points. Aucune affirmation de nouveauté n'est faite ; aucune affirmation que Ramanujan ait anticipé la physique ; la théorie des cordes reste non confirmée ; et les neurosciences n'expliquent pas Ramanujan.

## Annexe J — Des preuves Lean aux corollaires : ce que l'on peut maintenant énoncer pour tout $n$

L'annexe G a démontré à la main la congruence de Ramanujan $p(5n+4)\equiv 0 \pmod 5$, et un fichier Lean antérieur l'avait démontrée *sous conditions* : il supposait deux identités classiques. Ces deux hypothèses ont maintenant été supprimées. Cette annexe énonce exactement ce que la machine a vérifié, esquisse la preuve humaine de chaque morceau, et dit sans détour ce que la machine **n'a pas** vérifié. Rien ici n'est une mathématique nouvelle : chaque énoncé est classique (Euler, Jacobi, Ramanujan 1919, Kiming–Olsson 1992). La nouveauté est que, dans ce projet, ce sont des théorèmes de Lean 4 avec Mathlib, valables pour tout $n$ et pas seulement pour les valeurs calculées. Niveau : deuxième ou troisième année d'université.

Étiquettes : **[Lean]** (compilé, vérifié par le noyau), **[Main]** (esquisse de preuve humaine), **[Calculé]** (vérification finie en entiers exacts, un indice seulement).

### J.1 Ce que la machine a vérifié

Notations. $E(q)=\prod_{m\ge1}(1-q^m)=\sum_{k\in\mathbb Z}(-1)^k q^{k(3k-1)/2}$ (théorème des nombres pentagonaux d'Euler), $P(q)=\sum p(n)q^n$, et $J(q)=\sum_{m\ge0}(-1)^m(2m+1)q^{m(m+1)/2}$. En Lean, $p(n)$ est `Fintype.card (Nat.Partition n)`, $E$ est la série `PowerSeries.pentagonalSeries ℤ` de Mathlib, et toutes les identités vivent dans l'anneau des séries formelles $\mathbb Z[[q]]$.

| Nom Lean | En mots |
|---|---|
| `jacobi_cube` | $E^3 = J$ dans $\mathbb Z[[q]]$. Aucune hypothèse. |
| `jacobi_cube_tprod` | la même chose avec $E$ écrit comme produit infini $\prod_{n}(1-q^{n+1})$ |
| `coeff_jacobi_cube` | le coefficient de $q^N$ dans $E^3$ vaut $\sum (-1)^m(2m+1)$ sur les $m$ tels que $m(m+1)/2=N$ |
| `euler_partSeries_mul` | $P\cdot E = 1$ dans $\mathbb Z[[q]]$ (produit d'Euler des partitions) |
| `ramanujan_mod5` | pour tout $n$, $5 \mid p(5n+4)$ |
| `ramanujan_mod7` | pour tout $n$, $7 \mid p(7n+5)$ |
| `jacobi_cube_zmod` | l'identité de Jacobi sur $\mathbb Z/\ell$, pour tout $\ell$ |
| `H06_euler_unconditional` | pour $\ell$ premier, $j$ avec $j\ell\ge3$, et $b$ avec $8b+1\equiv0 \pmod\ell$ : le coefficient de $q^{\ell n+b}$ dans $E^{-(j\ell-3)}$, calculé dans $\mathbb Z/\ell$, est $0$, pour tout $n$ |

**Les hypothèses.** Aucun de ces théorèmes n'a d'hypothèse autre que ses variables explicites ($n$, $\ell$, $j$, $b$ et la primalité de $\ell$). Le compilateur indique que chacun ne dépend que des trois axiomes logiques standard de Lean (`propext`, `Classical.choice`, `Quot.sound`) : pas d'axiome supplémentaire, pas de `sorry`, pas de `native_decide`.

Le dernier théorème est la famille « $\eta^{-k}$ avec $k\equiv-3 \pmod\ell$ » de Kiming et Olsson (1992) pour $j=1$. Pour $\ell=5$, $j=1$ il dit : le nombre de bipartitions de $5n+3$ est divisible par $5$ (exercice 3).

### J.2 L'identité du cube de Jacobi

**[Théorème]** (Jacobi). $\displaystyle\prod_{m\ge1}(1-q^m)^3=\sum_{m\ge0}(-1)^m(2m+1)\,q^{m(m+1)/2}.$

*Esquisse de la preuve humaine (celle que suit le fichier Lean).* On part d'une version finie du produit triple de Jacobi : pour $N\ge1$ et une indéterminée $z$, l'identité polynomiale
$$\prod_{i=0}^{2N-1}\bigl(q^i-z\bigr)\;\;\text{est une somme signée de termes}\;\;z^k\,q^{\,\cdot}\,\binom{2N}{k}_q$$
(l'identité finie du $q$-binôme / produit triple déjà présente dans nos fichiers Rogers–Ramanujan, appliquée avec $b=q$, $z=1+y$, $u=-zq^N$ dans un anneau de polynômes sur $\mathbb Z[[q]]$ ; on donne sa forme, pas son écriture exacte). Le facteur $i=0$ est $1-z$, donc en posant $z=1+y$ tout le membre de gauche est divisible par $y$. En comparant les coefficients de $y^0$ et de $y^1$ on obtient deux relations. La seconde est, après changement d'indice $j=k-N$,
$$\sum_{j=-N}^{N}(-1)^j\,j\,q^{j(j+1)/2}\binom{2N}{N+j}_q=(q)_N\,(q)_{N-1}.$$
C'est une identité finie, une égalité exacte de polynômes, sans analyse. Faisons ensuite tendre $N\to\infty$ au sens $q$-adique : $\binom{2N}{N+j}_q\to 1/(q)_\infty$ coefficient par coefficient ; après appariement de $j$ avec $-1-j$, le membre de gauche devient $\frac{1}{(q)_\infty}\sum_m(-1)^m(2m+1)q^{m(m+1)/2}$, tandis que le membre de droite tend vers $(q)_\infty^2$. En multipliant par $(q)_\infty$ on obtient $E^3=J$. La version Lean fait le passage à la limite par les congruences « égal modulo $q^{M}$ pour tout $M$ » déjà construites pour la preuve de Rogers–Ramanujan (annexe G) ; l'identité finie a d'abord été vérifiée pour $N=1,\dots,5$ en calcul formel, puis démontrée pour tout $N$.

**[Calculé]** $E^3=1-3q+5q^3-7q^6+9q^{10}-\cdots$ (exercice 1).

### J.3 $p(5n+4)\equiv0 \pmod 5$

**[Théorème]** (Ramanujan, 1919). $5\mid p(5n+4)$ pour tout $n\ge0$.

*Esquisse de preuve.* On travaille dans $\mathbb F_5[[q]]$.
1. *Frobenius.* En caractéristique $5$, $(a+b)^5=a^5+b^5$, donc $f(q)^5=f(q^5)$ pour toute série $f$ à coefficients dans $\mathbb F_5$. En Lean : `frob5`, démontré en tronquant $f$ et avec `ZMod.expand_card` de Mathlib.
2. *Réduction.* Comme $P\,E=1$, on a $P\,E(q^5)=P\,E^5=E^4$ dans $\mathbb F_5[[q]]$.
3. *Cœur arithmétique.* $E^4=E\cdot E^3=E\cdot J$. Un terme de $E\cdot J$ à l'exposant $5n+4$ associe un nombre pentagonal $a=k(3k-1)/2$ et un nombre triangulaire $b=m(m+1)/2$, avec $a+b=5n+4$. Alors $(6k-1)^2+3(2m+1)^2=24(a+b)+4\equiv 24\cdot4+4=100\equiv0 \pmod 5$. Comme $2$ n'est pas un carré modulo $5$ (les seuls carrés sont $0,1,4$), cela force $5\mid 2m+1$, donc $5$ divise le coefficient $(-1)^m(2m+1)$. Le coefficient de $q^{5n+4}$ dans $E^4$ est donc nul dans $\mathbb F_5$.
4. *Récurrence.* Écrivons $E(q^5)=\sum e_tq^{5t}$. Le coefficient de $q^{5n+4}$ dans $P\,E(q^5)=E^4$ donne $p(5n+4)+\sum_{t\ge1}e_t\,p(5(n-t)+4)\equiv0$. Une récurrence forte sur $n$ conclut.

En Lean, les étapes 3 et 4 étaient déjà démontrées ; il manquait $P\,E=1$ (`euler_partSeries_mul`, obtenu à partir de la formule produit de Mathlib pour les partitions restreintes et de son théorème pentagonal) et $E^3=J$ (`jacobi_cube`).

### J.4 $p(7n+5)\equiv0 \pmod 7$

**[Théorème]** (Ramanujan, 1919). $7\mid p(7n+5)$ pour tout $n\ge0$.

*Esquisse de preuve.* Même cadre avec $\ell=7$ : dans $\mathbb F_7[[q]]$, $P\,E(q^7)=P\,E^7=E^6$, et par Jacobi $E^6=J\cdot J$. Un coefficient de $q^{7n+5}$ dans $J^2$ est une somme de produits $c_a c_b$ avec $a+b=7n+5$, $a=m(m+1)/2$, $b=m'(m'+1)/2$, où $c_a=(-1)^m(2m+1)$. Le calcul clé :
$$(2m+1)^2+(2m'+1)^2=4m(m+1)+4m'(m'+1)+2=8(a+b)+2=8(7n+5)+2=7(8n+6).$$
Donc $x^2+y^2\equiv0 \pmod 7$ avec $x=2m+1$, $y=2m'+1$. Comme $-1$ n'est pas un carré modulo $7$ (les carrés sont $0,1,2,4$, et $-1\equiv6$), on a $x\equiv y\equiv0 \pmod 7$. Ainsi $7\mid c_ac_b$, chaque coefficient de $J^2$ en $7n+5$ est $\equiv 0$, et la récurrence forte de J.3 conclut. En Lean, le fait « non-résidu » est `∀ x y : ZMod 7, x^2 + y^2 = 0 → x = 0`, démontré par `decide` (49 cas).

La même méthode ne s'étend pas à $11$ : $E^{10}$ n'est pas un produit de deux cubes de Jacobi, donc l'argument des deux nombres triangulaires n'a pas d'analogue. Nous n'avons pas cherché s'il existe un argument élémentaire voisin.

### J.5 Pourquoi l'énoncé pour tout $n$, et ce qu'il apporte

Le fichier Lean conditionnel démontrait : « si $PE=1$ et $E^3=J$, alors $5\mid p(5n+4)$ ». Maintenant les deux hypothèses sont des théorèmes, et la conclusion tient seule. Pour $\ell=7$ et la famille générale en $\ell$, il n'existait aucun énoncé Lean auparavant. L'énoncé vaut pour **tout** $n$ ; une table calculée ne peut dire que « pour $n<10^6$ ».

**Pourquoi une preuve pour tout $n$ est d'une autre nature.** Une table de $p(n)$ jusqu'à $n=10^6$ peut être prolongée, mais ne couvre jamais $n=10^6+1$. La preuve Lean travaille dans l'anneau des séries formelles, où une identité comme $E^3=J$ signifie l'égalité de *tous* les coefficients à la fois, et où la congruence est déduite par une récurrence que le noyau vérifie ligne par ligne. Le prix à payer est qu'il faut un énoncé précis : chaque définition (ce qu'est « une partition », ce qu'est la série $E$) doit être celle que l'on veut. C'est pourquoi le tableau de J.6 sépare « le théorème est vrai » de « le théorème dit ce que nous voulons ». La seconde partie est une tâche de lecture humaine, qui n'a pas encore été faite indépendamment.

### J.6 Ce que Lean vérifie, et ce qu'il ne vérifie pas

| Question | Réponse |
|---|---|
| Chaque théorème ci-dessus est-il vrai pour tout $n$, si le noyau de Lean et Mathlib sont corrects ? | Oui, vérifié par le noyau, trois axiomes standard seulement |
| Les énoncés disent-ils ce que dit le livre ? | En partie une affaire humaine : les définitions de `partSeries`, `eulerSeries`, `jacobiCube` et les exposants n'ont été relues que par les auteurs des fichiers ; pas encore de relecture indépendante. Une définition mal tapée donnerait un théorème vrai mais hors sujet |
| $p(n)$ en Lean est-il le nombre usuel de partitions ? | C'est `Fintype.card (Nat.Partition n)` (définition de Mathlib) ; le lien avec $P$ est le théorème `euler_partSeries_mul`, démontré |
| Lean démontre-t-il que $p(5n+4)\equiv0$ est le *seul* motif de ce type ? | Non. Les résultats de type Ahlgren–Boylan (classification des congruences) ne sont pas formalisés |
| Y a-t-il quelque chose de nouveau ? | Non. Tout est classique. La boucle qui a produit ces résultats n'a trouvé aucune mathématique nouvelle (voir `DISCOVERIES.md`) |
| Les fichiers Lean démontrent-ils le cas $\ell=11$ ? | Non |
| Un démonstrateur IA (JEPA-LeanLM, DeepSeek-Prover) a-t-il aidé ? | Non : le nouveau test a renvoyé des lemmes sans rapport ; chaque preuve a été écrite à la main et jugée par le noyau |
| Le code est-il dans la compilation principale ? | Ces fichiers ne sont pas importés par le `DualScale.lean` de niveau supérieur ; chacun a été compilé seul |
| Les expériences « $p(5n+4)$ divisible par 5 pour $n<10^4$ » comptent-elles comme preuves ? | Non : un accord fini est un indice, pas une preuve. Elles sont cohérentes avec les théorèmes, mais logiquement indépendantes d'eux |

**Autres fichiers Lean de la même boucle.** La même recherche a aussi produit `H27.lean` (pour tout $d$ divisible par $5$ et tout $k$, le polynôme cyclotomique $\Phi_d$ divise les polynômes de Rogers–Ramanujan finis $L_0(kd+d-1)$ et $L_1(kd)$ : démontré ; la réciproque et les autres classes de $M$ ne le sont pas, et un spécialiste peut juger cette divisibilité folklorique), `H45.lean` (un ordre $a_0\le a_1\le a_2$ pour trois quantités thêta mock d'ordre 7 : démontré pour tout $n$, mais le fichier lui-même le qualifie de corollaire en trois lignes des définitions, donc mathématiquement trivial), et `H26.lean`/`H42.lean` (un squelette et quelques lemmes ; l'inégalité rang–crank de H42 n'est vérifiée que numériquement, avec 0 violation sur 362 442 cas, et n'est pas démontrée). Aucun n'est présenté comme mathématique nouvelle ; le statut est celui de `DISCOVERIES.md`.

### J.7 Exercices

**Exercice 1 (facile).** Développez $\prod(1-q^m)^3$ à l'ordre $q^{10}$ à la main (ou avec un logiciel de calcul formel) et comparez avec $1-3q+5q^3-7q^6+9q^{10}$. Expliquez pourquoi les exposants $0,1,3,6,10$ sont des nombres triangulaires et pourquoi eux seuls apparaissent.

**Exercice 2.** Vérifiez avec le tableau des partitions que $p(4)=5$, $p(9)=30$, $p(14)=135$ sont divisibles par $5$ et que $p(5)=7$, $p(12)=77$, $p(19)=490$ sont divisibles par $7$. Expliquez ensuite pourquoi la preuve modulo 5 utilise la somme $(6k-1)^2+3(2m+1)^2$ (un nombre pentagonal contre un nombre triangulaire) alors que la preuve modulo 7 utilise $x^2+y^2$ (deux nombres triangulaires). Dites, en une phrase chacune, quelle propriété du modulo chaque preuve emploie ($2$ est un non-résidu modulo $5$ ; $-1$ est un non-résidu modulo $7$).

**Exercice 3.** Spécialisez `H06_euler_unconditional` à $\ell=5$, $j=1$. Montrez qu'elle dit : si $1/E^2=\sum p_2(n)q^n$ compte les couples de partitions, alors $5\mid p_2(5n+3)$ (ici $8b+1=25$ donne $b=3$). Vérifiez avec $p_2(3)=10$, $p_2(8)=185$, $p_2(13)=1770$. Expliquez ensuite pourquoi le cas $\ell=3$, $j=1$ a $j\ell-3=0$ et donne un énoncé d'apparence vide mais néanmoins vrai.
