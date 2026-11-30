<!--
Explications pour la nouvelle édition (français). 16 sections, dans l'ordre du livre. Chacune est un
fragment à insérer À LA FIN de la section indiquée dans explainers_plan.md (avant le titre suivant).
Les numéros de figures 10 à 28 suivent l'ordre d'apparition dans le livre (voir le plan).
Sources des constantes, en mots : G = 6,67430e-11 m^3 kg^-1 s^-2 (CODATA 2022, NIST) ; c, hbar, k_B
sont des valeurs SI exactes ; masse solaire 1,989e30 kg, obtenue en divisant le GM_soleil nominal de
l'UAI 2015 (1,3271244e20 m^3/s^2) par G ; Terre 5,972e24 kg et Lune 7,342e22 kg (fiches NASA) ;
température du fond diffus 2,7255 K (Fixsen et Mather 2002, COBE-FIRAS).
Chaque nombre dérivé a été recalculé pour ce livre avec mpmath ou en entiers exacts.
-->

### Pour comprendre — Le vide peut-il pousser deux plaques l'une contre l'autre ?

**La question.** S'il n'y a rien entre deux plaques de métal, pourquoi s'attirent-elles ?

La théorie quantique donne à chaque mode du champ électromagnétique une énergie de point zéro $\hbar\omega/2$, même dans le noir et le froid. Entre deux plaques conductrices parallèles distantes de $d$ (notée $a$ à la section 3.1), seuls certains modes « tiennent » ; à l'extérieur, tous tiennent. L'énergie des modes qui tiennent diffère de celle des modes qui ne tiennent pas, et cette *différence* dépend de $d$. Après régularisation, elle vaut par unité de surface $E/A = -\pi^2\hbar c/(720\,d^3)$, d'où une pression attractive

$$P(d) = \frac{\pi^2 \hbar c}{240\, d^4}.$$

Voici les nombres, calculés avec les valeurs SI exactes de $\hbar$ et $c$ :

| distance $d$ | pression |
|---|---|
| 1 µm | 0,0013 Pa |
| 100 nm | 13 Pa |
| 10 nm | $1{,}3\times10^{5}$ Pa, soit environ 1,3 atmosphère |

Divisez la distance par deux : la pression est multipliée par 16. C'est pourquoi l'effet est invisible à l'échelle de la main et décisif à celle des pièces d'une nanomachine.

Les mesures sont réelles. En 1997, Lamoreaux a utilisé un pendule de torsion pour des distances de 0,6 à 6 µm et trouvé un accord avec la prédiction d'environ 5 %. En 1998, Mohideen et Roy ont utilisé un microscope à force atomique entre une sphère métallisée et une plaque, de 0,1 à 0,9 µm, avec une précision statistique d'environ 1 % à la plus petite distance [Physique]. Il faut se méfier du mot « accord » : les plaques réelles ne sont pas des conducteurs parfaits, elles sont rugueuses et pas à température nulle, et la théorie à laquelle on compare inclut ces corrections. La géométrie sphère-plan n'est pas non plus celle de deux plans parallèles.

![La pression de Casimir entre deux plaques idéales](figures/f16_casimir_force.svg)

*Figure 10 — Pression de Casimir de deux plaques parallèles idéales en fonction de la distance, en axes logarithmiques : une droite de pente $-4$. Les plages de distance des deux expériences citées dans le texte sont indiquées. Aucun point mesuré n'est tracé : la courbe est la formule.*

Le lien avec Ramanujan est le nombre $\zeta(-3) = 1/120$ de la lettre de 1913, qui transforme $-\pi^2\hbar c/(6d^3)\,\zeta(-3)$ en $-\pi^2\hbar c/(720\,d^3)$.

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** le nombre : $-(\pi^2/6)\zeta(-3) = -\pi^2/720$ (`casimir_coefficient`), et $\zeta(-3)=1/120$ (`ramanujan67_zeta_cube_sum_proof`). **[Physique]** la force existe et a été mesurée, avec les corrections ci-dessus. Non établi : que cela prouve que l'énergie de point zéro du vide « est réelle » au sens d'une énergie qui pèse. La même force se déduit de charges fluctuantes dans les plaques (théorie de Lifshitz), sans aucune somme infinie, et les physiciens ne tirent pas tous la même conclusion sur le vide. La phrase « le 1/120 de la lettre est dans un résultat expérimental » est donc une façon de parler : le nombre est dans la formule idéale, pas dans une grandeur mesurée.

---

### Pour comprendre — Pourquoi 26 et 10, et que prouve-t-on ?

**La question.** Pourquoi la théorie des cordes demande-t-elle 26 dimensions, ou 10, et le calcul du chapitre 3 montre-t-il que l'espace en a autant ?

L'argument a trois temps. D'abord, une corde bosonique fermée dans $D$ dimensions a, dans la jauge usuelle, $D-2$ directions de vibration indépendantes. Ensuite, l'énergie de point zéro de ces $D-2$ directions vaut $(D-2)\cdot\tfrac12\zeta(-1) = -(D-2)/24$, et la constante $a$ qui entre dans la formule de masse est son opposée, $a=(D-2)/24$. Vient enfin l'exigence physique. Le premier niveau excité contient des vibrations à $D-2$ polarisations possibles. Une particule d'une théorie invariante de Lorentz qui a $D-2$ polarisations doit être de masse nulle, comme le photon ; la formule de masse ne l'annule que si $a = 1$. Si $a \neq 1$, la théorie ne respecte pas la symétrie de Lorentz, c'est-à-dire qu'elle ne décrit pas un espace-temps. D'où $(D-2)/24 = 1$ et $D = 26$. Avec des fermions en plus (la supercorde), la constante devient $(D-2)/16$ et l'exigence est $1/2$, d'où $D = 10$.

Ce qui est net, c'est l'arithmétique, deux lignes, que Lean vérifie. Ce qui porte la physique, c'est le choix de l'équation $a = 1$ et le sens donné à $\zeta(-1)$.

Ce que le résultat ne dit pas est tout aussi instructif. Dans l'approche de Polyakov, on peut formuler des cordes en moins de 26 dimensions en ajoutant un champ supplémentaire (le champ de Liouville), qui compense la « charge centrale » manquante. Le nombre 26 est donc la dimension de la formulation cohérente la plus simple, pas une observable. Quant au 10 de la supercorde, les six dimensions en trop sont censées être enroulées si petit qu'on ne les voit pas ; aucune expérience ne les a détectées. Et aucune expérience n'a confirmé la théorie des cordes : la formule de $D$ est un théorème d'un cadre, pas une mesure de l'univers **[Conjecture]** comme description de la nature.

En une phrase : la compensation qui fixe $D$ est la même somme $1+2+3+\cdots$ que dans la première lettre, interprétée par $\zeta(-1) = -1/12$. C'est pourquoi cette explication est placée à côté de la lettre de Ramanujan, et pourquoi ce n'est pas un argument pour dire que Ramanujan connaissait la théorie des cordes.

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** $\tfrac12\zeta(-1) = -\tfrac1{24}$ (`zero_point_boson`) ; $\zeta(-1,\tfrac12)=\tfrac1{24}$ (`hurwitz_half_neg_one`) ; $a = 1 \iff D = 26$ (`bosonic_critical_dimension`) ; $a=\tfrac12 \iff D=10$ (`superstring_critical_dimension`). **[Physique]** les conditions de cohérence [Lovelace1971 ; Polchinski1998], non formalisées. **[Conjecture]** que la nature soit décrite par une théorie des cordes. Rien ici ne montre que l'espace-temps ait 10 ou 26 dimensions.

---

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

![p(n) à grande échelle et précision des formules](figures/f10_partitions_scale.svg)

*Figure 11 — À gauche, $p(n)$ pour $n \le 1000$ en axe logarithmique, avec la formule de 1918 ; $p(300)$ est repéré. À droite, l'erreur de la série de Rademacher selon le nombre de termes conservés, pour $n = 100, 200, 300$.*

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** la formule asymptotique [HardyRamanujan1918] et la série exacte [Rademacher1937]. Tous les nombres des tableaux ont été calculés pour ce livre, en entiers exacts pour $p(n)$ et en arithmétique à 40 chiffres pour la série ; un tableau est un indice, pas une preuve. En Lean, seul l'exposant est relié aux partitions (`cardy_c1_eq_hardy_ramanujan`, une identité algébrique) ; aucune loi asymptotique de $p(n)$ n'y est démontrée. La borne élémentaire $\ln p(n)\le\pi\sqrt{2n/3}$ est démontrée sur papier à l'annexe E.4.

---

### Pour comprendre — Des congruences que l'on voit, et le crank

**La question.** Pourquoi $p(5n+4)$ est-il toujours un multiple de 5, et quelle structure cachée l'explique ?

Les premières valeurs sont $p(4)=5$, $p(9)=30$, $p(14)=135$, $p(19)=490$, $p(24)=1575$, $p(29)=4565$. Par calcul exact, pour tous les $n\le 999$ tels que $n \equiv 4 \pmod 5$ (200 valeurs), $p(n)$ est divisible par 5. Il en va de même pour $p(7n+5)$ modulo 7 (143 valeurs) et $p(11n+6)$ modulo 11 (91 valeurs). En dehors de ces classes, la proportion de multiples est de 17,7 %, 14,1 % et 11,8 % respectivement : le hasard ordinaire. La figure 12 montre la première sous forme d'un tableau de restes, par lignes de cinq : une colonne est entièrement nulle.

![p(n) modulo 5 : une colonne est nulle](figures/f20_congruences_mod5.svg)

*Figure 12 — Les restes de $p(n)$ modulo 5 pour $0 \le n \le 99$, par lignes de cinq. Dans la colonne $n \equiv 4 \pmod 5$, toutes les cases valent 0.*

Une congruence appelle une explication de la forme « les $p(5n+4)$ partitions se répartissent en cinq groupes égaux ». En 1944, Dyson a proposé une statistique, le *rang* (plus grande part moins nombre de parts), qui le fait modulo 5 et 7 mais échoue modulo 11. Il a conjecturé qu'une seconde statistique devait exister. Andrews et Garvan l'ont trouvée en 1988 : le *crank*. Pour une partition de plus grande part $\ell$, ayant $\omega$ parts égales à 1 et $\mu$ parts supérieures à $\omega$, le crank vaut $\ell$ si $\omega = 0$, et $\mu - \omega$ sinon. Pour les 30 partitions de 9, il prend des valeurs de $-9$ à $9$, et les restes modulo 5 se répartissent en $6,6,6,6,6$. Nous avons vérifié la même répartition égale pour $n = 4, 9, 14, 19$ (effectifs $1, 6, 27, 98$ par classe).

![Le crank des 30 partitions de 9](figures/f17_crank_mod5.svg)

*Figure 13 — Répartition du crank des partitions de 9 (à gauche) et de ses restes modulo 5 (à droite) : cinq classes de 6.*

Dans le carnet perdu, les pages 58 et 59 écrivent des coefficients de la série génératrice du crank ; Lean a vérifié un nombre fini de ces coefficients (`crank_at_one` : en $x = 1$, ce sont les $p(n)$). Nous ne prétendons pas que Ramanujan connaissait la définition combinatoire.

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** les trois congruences (Ramanujan) et la répartition par le crank (Andrews et Garvan, 1988). **[Lean ✓]** seulement des énoncés finis sur les coefficients du crank (`crank_at_one`, `crank_logDeriv`). La congruence pour tout $n$ n'est pas couverte par les énoncés Lean ci-dessus. Calculer 1000 valeurs ne prouve rien pour $n = 1001$. <!-- LEAN-NEW -->

---

### Pour comprendre — Un trou noir en chiffres : 3 km, 9 mm

**La question.** Quelle taille faudrait-il donner au Soleil, ou à la Terre, pour en faire un trou noir ?

Pour une masse $M$, le rayon de Schwarzschild est $r_s = 2GM/c^2$, proportionnel à $M$ : environ 2,95 km par masse solaire. Avec le CODATA 2022 pour $G$ :

| objet | masse | $r_s$ | densité moyenne dans $r_s$ |
|---|---|---|---|
| Lune | $7{,}34\times10^{22}$ kg | 0,109 mm | |
| Terre | $5{,}97\times10^{24}$ kg | 8,87 mm | |
| Soleil | $1{,}989\times10^{30}$ kg | 2,95 km | $1{,}8\times10^{19}$ kg/m$^3$ |
| Sgr A* | $4{,}0\times10^{6}\,M_\odot$ | $1{,}18\times10^{10}$ m, 17 rayons solaires | |
| M87* | $6{,}5\times10^{9}\,M_\odot$ | $1{,}92\times10^{13}$ m, 128 UA | 0,44 kg/m$^3$ |

Pour les supermassifs, les masses sont celles des articles de l'Event Horizon Telescope (M87* : 6,5 milliards ; Sgr A* : 4,0 millions de masses solaires). La ligne des densités est la leçon. Comprimer le Soleil dans 3 km exige $1{,}8\times10^{19}$ kg/m$^3$, environ quatre-vingts fois la densité nucléaire. La masse de M87*, répartie dans son propre horizon, a une densité inférieure à celle de l'air (0,44 kg/m$^3$ contre 1,2). Un trou noir n'est pas de la « matière très dense » ; c'est une région où la vitesse de libération atteint $c$, et sa taille croît avec sa masse. L'horizon de M87* vaut quatre fois le rayon de l'orbite de Neptune.

Deux contresens à éviter. Le Soleil, la Terre et la Lune ne sont pas des trous noirs : ces rayons disent ce qu'ils *seraient* si toute leur masse y était contenue. Et une compression quelconque ne suffit pas : une étoile qui s'effondre ne devient un trou noir qu'au-delà de quelques masses solaires ; les objets plus légers s'arrêtent à l'état de naine blanche ou d'étoile à neutrons.

Notons aussi ce dont la formule n'a pas besoin : rien de quantique. $r_s$ est le résultat de relativité générale de 1916, bien avant qu'on rêve d'entropie.

**Ce qui est établi / ce qui ne l'est pas.** **[Physique]** la formule du rayon et les masses (orbites d'étoiles pour Sgr A*, dynamique du gaz et imagerie pour M87*, avec des incertitudes d'environ dix pour cent). Lean ne contient aucun énoncé sur $r_s$. Le tableau est calculé pour ce livre. Pour la formation des trous noirs à partir d'étoiles, seul l'ordre de grandeur « quelques masses solaires » est donné ici, sans preuve.

---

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
| Sgr A* ($4{,}0\times10^6\,M_\odot$) | $1{,}7\times10^{90}$ |
| M87* ($6{,}5\times10^9\,M_\odot$) | $4{,}4\times10^{96}$ |

Pour le Soleil, $\Omega = e^{1{,}05\times10^{77}}$ : écrit en décimal, ce nombre a environ $4{,}6\times10^{76}$ chiffres, ce qui représente $1{,}5\times10^{77}$ bits. À titre de comparaison, le Soleil ordinaire a une entropie de l'ordre de $10^{57}$ à $10^{58}\,k_B$ : environ un à dix $k_B$ par nucléon, pour $1{,}2\times10^{57}$ nucléons (un ordre de grandeur, pas une valeur précise). Le trou noir de même masse en aurait de $10^{19}$ à $10^{20}$ fois plus.

![Entropie de trous noirs de masses réelles](figures/f14_entropy_real.svg)

*Figure 14 — $S/k_B$ de trous noirs de Schwarzschild en fonction de la masse (axes logarithmiques : une droite de pente 2), avec la Lune, la Terre, le Soleil, Sgr A* et M87* repérés.*

Deux choses sont étranges. L'entropie croît avec la *surface*, non avec le volume, ce qu'on attendrait de la matière ordinaire. Et la question « quels sont ces $\Omega$ états ? » n'a de réponse que dans des cas particuliers : Strominger et Vafa ont compté les états de certains trous noirs extrémaux de la théorie des cordes et retrouvé la loi de l'aire (section 5.3). Pour les trous noirs du ciel, personne ne sait compter.

**Ce qui est établi / ce qui ne l'est pas.** **[Physique]** la loi de l'aire [Bekenstein1973 ; Hawking1975], comme résultat semi-classique. **[Lean ✓]** $S = 4\pi GM^2$ *en supposant* la loi de l'aire, et $dS/dM = 8\pi GM$ (`schwarzschild_entropy`, `schwarzschild_first_law`). Le tableau est calculé pour ce livre. Non établi : un comptage microscopique pour les trous noirs astrophysiques ; les trous noirs de Kerr ont une formule d'aire différente de celle utilisée ici.

---

### Pour comprendre — Pourquoi la même formule compte les partitions et les états des trous noirs

**La question.** Pourquoi la fonction qui compte les partitions apparaît-elle dans l'entropie des cordes et des trous noirs ?

Prenons un boson libre en deux dimensions. Ses états au niveau $n$ sont en bijection avec les partitions de $n$ : une partition dit combien de quanta de chaque énergie. Donc $p(n)$ compte des états, et la charge centrale vaut $c = 1$. La formule de Cardy dit que, pour *toute* théorie conforme de charge centrale $c$, $\ln\Omega(n)\sim 2\pi\sqrt{cn/6}$. Pour $c=1$ : $2\pi\sqrt{n/6}=\pi\sqrt{2n/3}$, l'exposant de Hardy et Ramanujan.

D'où cela vient-il ? La fonction génératrice $\sum\Omega(n)\,e^{-nt}$ est un objet modulaire : son comportement quand $t\to0$ (haute température) se déduit de son comportement à l'autre bout, où seul le vide compte, et elle croît comme $e^{\pi^2c/(6t)}$. Heuristiquement, un terme est plus petit que la somme : $\Omega(n)\,e^{-nt}\lesssim e^{\pi^2c/(6t)}$, donc $\ln\Omega(n)\le nt+\pi^2c/(6t)$ ; le meilleur $t$ est $\pi\sqrt{c/(6n)}$ et donne $2\pi\sqrt{cn/6}$. C'est exactement la démonstration de l'annexe E.4 avec $c=1$ : cette preuve est la formule de Cardy en miniature. Seul l'exposant est prédit : pour $n=100$, il vaut $25{,}65$, alors que $\ln p(100) = 19{,}07$. La différence est le préfacteur, $\ln(4\cdot100\sqrt3)=6{,}54$, que la formule néglige (voir la figure 11).

La même recette donne d'autres comptages : $c=24$ donne $4\pi\sqrt n$ (les états de 24 bosons transverses, le facteur $1/\eta^{24}$ du chapitre 6) ; $c_{\text{eff}} = 2/5$ donne $2\pi\sqrt{n/15}$ (le modèle de Lee–Yang du chapitre 7). Un trou noir entre en jeu quand ses micro-états sont décrits par une telle théorie, ce que la théorie des cordes propose pour certains trous noirs extrémaux chargés.

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** l'algèbre : `cardy_c1_eq_hardy_ramanujan`, `cardy_c24`, `cardy_lee_yang`, `cardy_strominger_vafa`. **[Théorème]** la formule de Cardy pour les théories unitaires à vide unique [Cardy1986], à $c$ fixé et $n$ grand. Non établi : que les états d'un trou noir astrophysique forment une telle théorie. Dans ce dépôt, la formule de Cardy est une définition (section 5.5), et rien ici n'est un théorème micro-macro. <!-- LEAN-NEW -->

---

### Pour comprendre — Le ciel à 2,7 K et le nombre $\zeta(4)$

**La question.** Qu'est-ce que le fond diffus cosmologique, et d'où vient $\pi^4/15$ ?

L'univers est rempli d'un rayonnement qui est presque exactement celui d'un corps noir à la température $T = 2{,}7255$ K (COBE-FIRAS, Fixsen et Mather, 2002). La mesure de 1996 de son spectre s'écarte d'une courbe de Planck parfaite de moins de 50 parties par million du maximum de brillance (en moyenne quadratique) [Physique]. Par unité de fréquence, le spectre culmine vers 160 GHz (vers 1,06 mm si on le trace par unité de longueur d'onde).

D'où vient le $\zeta(4)$ ? La loi de Planck donne à chaque mode une énergie $x/(e^x-1)$ (en unités de $k_BT$), avec $x = h\nu/k_BT$, et le nombre de modes croît comme $x^2$. L'énergie totale est proportionnelle à $\int_0^\infty x^3/(e^x-1)\,dx$. On développe $1/(e^x-1)=\sum_{n\ge1}e^{-nx}$ et on intègre terme à terme : $\int x^3e^{-nx}dx = 6/n^4$. L'intégrale vaut donc $6\,\zeta(4) = 6\cdot\pi^4/90=\pi^4/15$. On en tire la constante de Stefan–Boltzmann $\sigma = 2\pi^5k_B^4/(15h^3c^2) = 5{,}6704\times10^{-8}$ W m$^{-2}$ K$^{-4}$, et la densité d'énergie $aT^4 = 4{,}17\times10^{-14}$ J/m$^3$ (0,26 eV par cm$^3$). Une intégrale voisine, avec $\zeta(3)$, compte les photons : 411 par cm$^3$.

![Le spectre de Planck à 2,7255 K](figures/f15_cmb_planck.svg)

*Figure 15 — Spectre de Planck à 2,7255 K : brillance en fonction de la fréquence, maximum à 160 GHz ; l'aire sous la courbe est $\propto\zeta(4)$. La courbe est la formule ; le spectre réel s'en distingue à peine à cette échelle.*

![Le fond diffus cosmologique vu par le satellite Planck](images/cmb.jpg)

*Figure 16 — Le ciel en micro-ondes, carte du satellite Planck (crédit indiqué dans les métadonnées du fichier) : les couleurs figurent des écarts de température d'environ un cent-millième autour de 2,7255 K. Ce sont ces minuscules irrégularités qui comptent pour la cosmologie ; la valeur moyenne, elle, compte ici.*

C'est la même fonction $\zeta$ que pour le vide ($\zeta(-3)$) et le point zéro des cordes ($\zeta(-1)$). C'est aussi le rayonnement avec lequel un trou noir doit rivaliser (explication suivante).

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** le nombre $\Gamma(4)\zeta(4)=\pi^4/15$ (`stefan_boltzmann_constant`). **[Théorème]** l'égalité avec l'intégrale et l'intégration terme à terme ci-dessus, non formalisées. **[Physique]** la température et le spectre, mesurés. Lean ne sait rien de la valeur 2,7255 K, et la cosmologie qui entoure le fond diffus n'est pas traitée ici.

---

### Pour comprendre — Les trous noirs réels sont-ils plus chauds ou plus froids que le ciel ?

**La question.** Un trou noir du ciel s'évapore-t-il aujourd'hui ?

La température de Hawking est $T_H = \hbar c^3/(8\pi G M k_B)$. Calculée pour des masses réelles :

| trou noir | $T_H$ | plus froid que 2,7255 K ? | temps d'évaporation (isolé) |
|---|---|---|---|
| masse de la Lune | 1,67 K | oui | $1{,}0\times10^{45}$ ans |
| masse de la Terre | 0,0205 K | oui | $5{,}7\times10^{50}$ ans |
| 1 masse solaire | $6{,}2\times10^{-8}$ K | oui | $2{,}1\times10^{67}$ ans |
| reste de GW150914 (62 $M_\odot$) | $1{,}0\times10^{-9}$ K | oui | $5\times10^{72}$ ans |
| Sgr A* | $1{,}5\times10^{-14}$ K | oui | $1{,}3\times10^{87}$ ans |
| M87* | $9{,}5\times10^{-18}$ K | oui | $6\times10^{96}$ ans |

Tous sont plus froids que le ciel : seul un trou noir plus léger que $4{,}5\times10^{22}$ kg (61 % de la masse de la Lune) est plus chaud que 2,7255 K. L'univers a 13,8 milliards d'années, soit environ $1{,}4\times10^{10}$ ans : c'est négligeable à ces échelles.

Une comparaison de puissances est plus parlante. Un trou noir d'une masse solaire rayonne $9{,}0\times10^{-29}$ W par rayonnement de Hawking. Le ciel, à 2,7255 K, apporte $\sigma T^4 = 3{,}1\times10^{-6}$ W/m$^2$, et l'horizon (aire $1{,}1\times10^{8}$ m$^2$) absorbe au moins 340 W. L'absorption l'emporte sur l'émission d'un facteur d'environ $4\times10^{30}$. Sa masse *augmente* donc, très lentement. Il ne commencera à perdre de la masse que lorsque le ciel sera refroidi à sa propre température, 62 nanokelvins, soit un facteur $4{,}4\times10^{7}$ de moins qu'aujourd'hui, si l'expansion se poursuit.

![Température de Hawking de trous noirs réels](figures/f13_hawking_real.svg)

*Figure 17 — $T_H$ en fonction de la masse, en axes logarithmiques, avec la Lune, la Terre, le Soleil, le reste de GW150914, Sgr A* et M87* repérés, et la droite horizontale du fond diffus à 2,7255 K. Tout ce qui est à droite du point où la droite coupe la courbe est plus froid que le ciel.*

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** $dS/dM = 8\pi GM$, donc $T_H = 1/(8\pi GM)$ en unités naturelles (`schwarzschild_first_law`, à partir de la loi de l'aire prise comme hypothèse). **[Physique]** le calcul de Hawking [Hawking1975] : semi-classique, pas une observation. Le rayonnement de Hawking d'un trou noir astrophysique n'a jamais été observé, et sa température est très inférieure à tout ce qu'on pourrait mesurer. Le tableau est calculé pour ce livre ; les temps d'évaporation supposent un trou noir isolé dans un univers vide et froid.

---

### Pour comprendre — Ce que montrent les télescopes et les détecteurs

**La question.** Que nous disent les images de M87* et de Sgr A* et le signal GW150914 sur les trous noirs, et que ne disent-ils pas ?

**Les images.** L'Event Horizon Telescope relie des antennes radio réparties sur la Terre en un seul instrument ; sa résolution est de l'ordre de 20 microsecondes d'arc. L'image de M87* (observations de 2017, publiée le 10 avril 2019) montre un anneau lumineux de diamètre $42\pm3$ µas ; celle de Sgr A* (publiée le 12 mai 2022), un anneau de diamètre $51{,}8\pm2{,}3$ µas. Prédiction pour un trou noir sans rotation : l'« ombre » sombre a un diamètre $2\sqrt{27}\,GM/c^2 \approx 5{,}2\,r_s$. Avec $6{,}5\times10^9\,M_\odot$ à 16,8 mégaparsecs, on calcule 40 µas ; avec $4{,}0\times10^6\,M_\odot$ à environ 8 kiloparsecs, environ 50 µas. L'accord est de l'ordre de dix pour cent.

![M87*, Event Horizon Telescope](images/m87.jpg)

*Figure 18 — M87* (EHT Collaboration ; crédit dans les métadonnées du fichier). Les fausses couleurs codent la brillance.*

![Sgr A*, Event Horizon Telescope](images/sgra.jpg)

*Figure 19 — Sgr A* (EHT Collaboration ; crédit dans les métadonnées du fichier).*

Ce sont des *reconstructions* à partir de données éparses, pas des photographies. Elles ne montrent pas l'horizon lui-même, ne testent pas le rayonnement de Hawking, et ne disent rien de l'entropie ni des micro-états.

**Les ondes.** Le 14 septembre 2015, les deux détecteurs LIGO ont enregistré GW150914 : deux trous noirs d'environ 36 et 29 masses solaires ont fusionné en un seul d'environ 62 masses solaires, de spin environ 0,67, en rayonnant environ 3 masses solaires d'énergie (Abbott et al., 2016 ; 410 Mpc). Le théorème de l'aire de Hawking dit que l'aire totale des horizons ne peut pas diminuer dans les processus classiques. Avec les valeurs centrales et en négligeant les spins initiaux, l'aire, exprimée en entropie $S/k_B$, passe de $2{,}2\times10^{80}$ à $3{,}5\times10^{80}$ : un facteur d'environ 1,57. Isi et ses collaborateurs (2021) ont estimé l'aire avant la fusion à partir de la spirale et après la fusion à partir de la phase d'amortissement (*ringdown*), et trouvé que les données sont en accord avec le théorème à environ 95 % de crédibilité, soit à peu près deux écarts-types, pour cet événement unique.

![GW150914](images/gw150914.jpg)

*Figure 20 — Le signal GW150914 dans les deux détecteurs (collaborations LIGO et Virgo ; crédit dans les métadonnées du fichier).*

**Ce qui est établi / ce qui ne l'est pas.** **[Physique]** la détection, les masses et les tailles d'anneau, avec leurs incertitudes. Un test statistique du théorème de l'aire à environ 2σ sur un seul événement est un indice, pas une preuve ; c'est un test d'un théorème *classique*. Rien ici ne sonde les états quantiques d'un trou noir. Nos aires sont une illustration calculée à partir des valeurs centrales.

---

### Pour comprendre — $\tau(p)$ reste-t-il dans la borne de Deligne ?

**La question.** Ramanujan a conjecturé $|\tau(p)|\le 2p^{11/2}$ en 1916 ; Deligne l'a démontré en 1974. Quelle marge y a-t-il ?

Développons $\Delta = q\prod(1-q^n)^{24}$ : $\tau(1..6)=1,-24,252,-1472,4830,-6048$, et l'on a bien $\tau(6) = \tau(2)\tau(3)$. Nous avons calculé exactement $\tau(n)$ jusqu'à $n=3000$ (entiers de 19 chiffres au plus) et, pour les 430 nombres premiers $p\le3000$, le rapport $|\tau(p)|/(2p^{11/2})$.

Résultat : tous les rapports sont inférieurs à 1. Le plus grand est 0,959, pour $p = 103$. La moyenne des carrés des rapports est 0,238, proche de $1/4$. C'est ce que prédit la loi de Sato–Tate : en écrivant le rapport $\cos\theta$, l'angle $\theta$ se répartit avec une densité proportionnelle à $\sin^2\theta$, et la moyenne de $\cos^2\theta$ pour cette loi est $1/4$. Cette loi est un théorème pour des formes comme $\Delta$ (Barnet-Lamb, Geraghty, Harris et Taylor, 2011).

![La fonction tau de Ramanujan et la borne de Deligne](figures/f11_tau_deligne.svg)

*Figure 21 — Le rapport $\tau(p)/(2p^{11/2})$ pour les 430 nombres premiers jusqu'à 3000. La borne $\pm1$ est le théorème de Deligne ; les points remplissent la bande sans la franchir.*

Une autre relation relie $\tau$ aux nombres de Bernoulli. Ramanujan a trouvé $\tau(n)\equiv\sigma_{11}(n)\pmod{691}$, où $\sigma_{11}(n)=\sum_{d\mid n}d^{11}$. Nous l'avons vérifiée pour $n<300$. La raison est que 691 est le numérateur de $B_{12}=-691/2730$ : les chapitres 2 et 6 se rejoignent ici.

Enfin, un lien avec la physique : $1/\Delta$ compte les états de la corde bosonique (chapitre 6), donc la croissance des coefficients de $1/\Delta$ est la formule de Cardy avec $c=24$.

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** la multiplicativité (Mordell, 1917), la borne de Deligne [Deligne1974], la congruence modulo 691 et la loi de Sato–Tate. **[Lean ✓]** seulement le poids de $\Delta$, calculé à partir de ses exposants (`ramanujan_delta_weight`) ; rien de ce qui précède n'est démontré en Lean. L'échantillon de 430 nombres premiers est un indice, pas une preuve. On ignore aussi si $\tau(n)\neq0$ pour tout $n$ (question de Lehmer).

---

### Pour comprendre — Pourquoi la série de Ramanujan pour $\pi$ est si rapide

**La question.** Combien de chiffres de $\pi$ chaque terme d'une série donne-t-il ?

Comparons. La série de Leibniz $\pi = 4(1 - 1/3 + 1/5 - \cdots)$ est, après 1000 termes, fausse de $10^{-3}$ : trois chiffres pour mille termes. La série de Ramanujan (1914),

$$\frac1\pi=\frac{2\sqrt2}{9801}\sum_{k\ge0}\frac{(4k)!\,(1103+26390k)}{(k!)^4\,396^{4k}},$$

donne, avec 1, 2, 3, 4 termes, des erreurs de $7{,}6\times10^{-8}$, $6{,}4\times10^{-16}$, $5{,}7\times10^{-24}$, $5{,}2\times10^{-32}$ : huit chiffres par terme.

D'où vient ce 8 ? Le nombre $396^4 = 24\,591\,257\,856$ est presque exactement $e^{\pi\sqrt{58}} = 24\,591\,257\,752$, et le facteur $(4k)!/(k!)^4$ croît comme $256^k$ : $\log_{10}(396^4/256)=7{,}98$. La série de 1988 des frères Chudnovsky donne $\log_{10}(640320^3/1728)=14{,}18$ chiffres par terme, avec une quasi-coïncidence analogue ($e^{\pi\sqrt{163}}=262\,537\,412\,640\,768\,743{,}99\ldots$ contre $640320^3+744$). Un seul terme donne 14 chiffres (erreur $5{,}9\times10^{-14}$). Ces séries viennent d'équations modulaires : ce sont donc $\eta$ et les formes modulaires du chapitre 6 qui les rendent rapides. En pratique, pour obtenir mille chiffres il faut environ 125 termes de la série de Ramanujan, environ 71 de celle de Chudnovsky, et environ $10^{1000}$ de celle de Leibniz, nombre qu'aucun ordinateur n'atteindra jamais.

![Chiffres de π selon le nombre de termes](figures/f12_pi_series_speed.svg)

*Figure 22 — Nombre de chiffres exacts de $\pi$ en fonction du nombre de termes : Leibniz (pente presque nulle), Ramanujan (8 chiffres par terme), Chudnovsky (14,2 chiffres par terme).*

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** la série est exacte (démontrée par les frères Borwein en 1987), et des séries de type Chudnovsky servent aux calculs record de décimales de $\pi$. Lean ne vérifie rien de cela ; le tableau d'erreurs est un calcul en arithmétique à 50 chiffres, qui est un indice pour les valeurs listées, pas une preuve pour tout $k$. Cette explication ne prétend pas que Ramanujan savait pourquoi : il a donné 17 séries sans démonstration.

---

### Pour comprendre — Rogers–Ramanujan en chiffres, et le gaz d'hexagones durs

**La question.** Deux expressions très différentes sont égales : que dit cela, et quel rapport avec un gaz de particules ?

La première identité se lit comme un énoncé sur les partitions. À gauche, les partitions en parts qui diffèrent d'au moins 2 ; à droite, les partitions en parts $\equiv\pm1\pmod 5$. Pour $n=4$ : $\{4,\ 3+1\}$ d'un côté, $\{4,\ 1+1+1+1\}$ de l'autre, deux de chaque côté. Nous avons calculé exactement les deux dénombrements : ils coïncident pour tout $n\le100$ (pour $n=100$, les deux valent 74 040). Numériquement, pour $q=0{,}5$, la somme $\sum q^{n^2}/(q;q)_n$ et le produit $\prod(1-q^{5n+1})^{-1}(1-q^{5n+4})^{-1}$ valent tous deux 2,172668750849663656, à 20 chiffres ; pour $q=0{,}9$, tous deux valent 437,6694353760989.

![Rogers–Ramanujan : somme et produit](figures/f19_rogers_ramanujan.svg)

*Figure 23 — À gauche : les fonctions de dénombrement des deux familles de partitions, qui coïncident pour $n\le100$. À droite : les sommes partielles de la série face au produit infini pour $q=0{,}5$.*

Passons à la physique. Un *gaz d'hexagones durs* place des particules sur les sites d'un réseau triangulaire de sorte que deux particules ne soient jamais voisines. En 1980, Baxter a résolu ce modèle exactement, au sens du physicien ; les fonctions de Rogers–Ramanujan apparaissent dans la solution, et la valeur critique de l'activité (le réglage du nombre de particules) est $z_c=(11+5\sqrt5)/2=11{,}0902\ldots=\left(\tfrac{1+\sqrt5}{2}\right)^5$, la puissance cinquième du nombre d'or, égalité que nous avons vérifiée à 50 chiffres. Les nombres $z_c$ et $-1/z_c$ sont les racines de $z^2-11z-1=0$. Le point critique appartient à la classe d'universalité du modèle de Potts à trois états, de charge centrale $4/5$ [Physique] ; les sommes de Rogers–Ramanujan sont les caractères d'un autre modèle minimal, celui de Lee–Yang, de charge effective $2/5$, qui décrit la singularité à activité négative.

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** les identités de Rogers–Ramanujan (Rogers 1894, Ramanujan, Schur 1917). **[Lean ✓]** $\mathrm{Cardy}(c=2/5)=2\pi\sqrt{n/15}$ (`cardy_lee_yang`), pure algèbre. <!-- LEAN-NEW --> **[Physique]** la solution de Baxter, exacte au sens du physicien, non formalisée. L'accord jusqu'à $n=100$ et pour deux valeurs de $q$ est un indice ; ce n'est pas l'identité. Nous ne prétendons pas que le modèle des hexagones durs décrive une expérience particulière.

---

### Pour comprendre — À quelle vitesse croissent les coefficients d'une fonction thêta simulée ?

**La question.** La fonction $f(q)$ de Ramanujan a des coefficients de signes alternés : jusqu'à quelle taille montent-ils ?

$$f(q)=\sum_{n\ge0}\frac{q^{n^2}}{(1+q)^2\cdots(1+q^n)^2}=1+q-2q^2+3q^3-3q^4+3q^5-5q^6+7q^7-6q^8+6q^9-10q^{10}+12q^{11}-\cdots$$

Calculés exactement : le coefficient de $q^{50}$ est $-614$, celui de $q^{100}$ est $-18\,520$, celui de $q^{199}$ est $2\,548\,877$ ; le signe est $(-1)^{n-1}$. Comparons à la formule asymptotique de Dragonette et Andrews,

$$(-1)^{n-1}\,\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}} :$$

le rapport de la valeur exacte à la formule est 0,9993 pour $n=100$ et 1,00016 pour $n=199$.

L'exposant $\pi\sqrt{n/6}$ est la *moitié* de l'exposant $\pi\sqrt{2n/3}=2\pi\sqrt{n/6}$ des partitions, donc $|a(n)|$ se comporte à peu près comme $\sqrt{p(n)}$ : $p(100)\approx1{,}9\times10^{8}$ et $\sqrt{p(100)}\approx1{,}4\times10^{4}$, contre $|a(100)|=1{,}85\times10^{4}$.

![Croissance des coefficients de f(q)](figures/f18_mock_theta_growth.svg)

*Figure 24 — Valeur absolue des coefficients de $f(q)$ (axe logarithmique, signe indiqué par la couleur), avec la formule asymptotique, et en comparaison $\sqrt{p(n)}$.*

*Simulée* (« mock ») veut dire ceci. Une forme modulaire se transforme exactement sous les symétries du demi-plan de Poincaré. $f(q)$ le fait presque, près des racines de l'unité, mais pas exactement. En 2002, Zwegers a montré qu'en lui ajoutant une correction construite sur une intégrale (l'« ombre »), on la rend modulaire. En théorie des cordes, Dabholkar, Murthy et Zagier ont montré en 2012 que les dégénérescences de certains trous noirs en quatre dimensions, de supersymétrie $N=4$, sont des coefficients de formes modulaires simulées. C'est un résultat *à l'intérieur* de la théorie des cordes, qui n'a pas de confirmation expérimentale.

**Ce qui est établi / ce qui ne l'est pas.** **[Théorème]** l'asymptotique (Dragonette, Andrews), la théorie de Zwegers [Zwegers2002] et [BringmannOno2006], et [DMZ2012]. **[Lean ✓]** seulement des tables finies de coefficients, par exemple les relations d'ordre cinq de la page 19 jusqu'à 60 termes (`p019_05_mod_q60`), ni une identité ni l'asymptotique. Le rapport numérique est un indice, pas une preuve. Rien ici ne suggère que Ramanujan ait anticipé les trous noirs.

---

### Pour comprendre — Comment lire une page du carnet perdu, et le registre

**La question.** Que disent exactement les tableaux du livre et les théorèmes Lean au sujet d'une page que Ramanujan a écrite en 1919-1920 ?

Le carnet perdu a été retrouvé en 1976 par George Andrews, parmi des papiers de la bibliothèque du Trinity College, à Cambridge. Le fac-similé de Narosa compte 133 pages, utilisées ici.

![La bibliothèque du Trinity College, Cambridge](images/trinity.jpg)

*Figure 25 — Trinity College, Cambridge (crédit dans les métadonnées du fichier), où les feuilles ont été retrouvées en 1976.*

Voici la chaîne, montrée sur une page à la figure 26. (1) La photographie est lue par deux lecteurs IA indépendants, qui transcrivent chaque énoncé. (2) Chaque énoncé devient une entrée du *registre*, avec un identifiant comme `p049-05`. (3) S'il s'agit d'une identité de séries formelles, on développe les deux côtés en arithmétique rationnelle exacte et l'on compare les 60 premiers coefficients. (4) Pour certains, Lean énonce et démontre le fait fini.

![Une page annotée, de la photographie à Lean](figures/f23_notebook_page.svg)

*Figure 26 — Une page annotée : la photographie, la transcription, l'identifiant du registre, le test à 60 termes et le théorème Lean correspondant lorsqu'il existe.*

Le registre contient 1514 entrées : 812 vérifiées, 35 désaccords (26 jugés être des lapsus de la page, 9 lectures laissées ouvertes) et 667 énoncés qui ne sont pas des identités de séries (tables, asymptotiques, prose).

![Le registre en chiffres](figures/f22_ledger_summary.svg)

*Figure 27 — Les 1514 entrées du registre selon leur verdict.*

« Concorde à 60 termes » signifie exactement : deux séries ont les mêmes 60 premiers coefficients. Cela appuie une lecture ; cela ne prouve rien. Exemples de ce que consigne le registre : à la page 49, deux cases, $u_{98}$ et $v_{94}$, diffèrent des valeurs calculées ; à la page 58, la ligne de $n=21$ telle qu'encrée est fausse (`crank_21_inked_false`).

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** des faits finis seulement, entre autres `crank_at_one`, `rrU_table`, `e6InvCoeff_twelve`. <!-- LEAN-NEW --> Les lectures ont été faites par des agents IA et aucun humain n'a relu ces transcriptions. Trois niveaux doivent rester séparés : lecture, vérité, preuve. Nous ne revendiquons aucune nouveauté : nous ne savons pas si les lapsus que nous signalons ont déjà été notés, ce qui veut seulement dire que nous n'avons pas pu lire les volumes de référence.

---

### Pour comprendre — Un fil à travers tout le livre

**La question.** Y a-t-il ici une histoire, ou onze ? Il y en a une, et elle tient sur une carte.

![La carte des concepts du livre](figures/f21_concept_map.svg)

*Figure 28 — Le fil : compter avec une variable $q$ mène aux partitions et à $\eta$ ; $\eta$ mène aux formes modulaires et au nombre 24 ; les nombres de Bernoulli donnent $\zeta$ aux entiers négatifs (énergie du vide, point zéro des cordes) ; l'invariance modulaire donne la formule de Cardy et le comptage d'états. Les flèches pleines sont des énoncés du livre portant une étiquette ; les flèches en tirets sont des interprétations.*

Lisez la carte de gauche à droite. Compter des objets avec une variable $q$ donne les nombres de partitions (chapitre 4) et, par inversion, la fonction $\eta$ (chapitre 6). Le même $\eta$ porte le nombre 24 et l'exposant $1/24$, qui est la valeur de point zéro $\tfrac12\zeta(-1)$ du chapitre 3, où les nombres de Bernoulli du chapitre 2 donnent les valeurs de $\zeta$. L'invariance modulaire de $\eta$ produit ensuite la croissance du nombre d'états, la formule de Cardy (chapitre 5), et avec elle l'exposant de Hardy–Ramanujan. Les sommes de Rogers–Ramanujan (chapitre 7) et les fonctions thêta simulées (chapitre 8) sont deux autres familles de séries en $q$ qui rencontrent la même physique. Le chapitre 9 est le banc d'essai de toute la chaîne.

**Où apparaît chaque objet.**

| Objet | Chapitres | Théorèmes Lean qui existent | Sens physique |
|---|---|---|---|
| $\eta$ | 3.2, 5, 6, 8 | `ramanujan_delta_weight`, `ramanujan_delta_cEff`, `partition_cEff` (arithmétique sur les exposants, pas la modularité) | $1/\eta$ : états d'un boson ; $1/\eta^{24}$ : la corde bosonique ; $q^{1/24}$ : énergie de point zéro |
| $\theta$ | 9, E.8, ann. F | `ono75_item7_nearest_integer_literal_false` (coefficients de $1/\theta$) ; aucun théorème sur la modularité de $\theta$ | $\sum q^{n^2}$ est la trace du noyau de la chaleur sur un cercle |
| partitions | 4, 5.2, 7, E.4, ann. F | `cardy_c1_eq_hardy_ramanujan`, `crank_at_one`, `rrU_table` | états d'un boson au niveau $n$ ; entropie |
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
| $a$ | distance entre plaques (3.1) ; constante d'ordre normal (3.3) ; $a_k=x^k+x^{-k}$ (F.3) ; $a^3+b^3$ (1, E.1) ; paramètre de Hurwitz | la distance entre plaques est $d$ ; $a$ est la constante d'ordre normal |
| $\tau$ | variable modulaire complexe (chap. 6) ; fonction $\tau(n)$ de Ramanujan | $\tau$ sans argument est la variable ; $\tau(n)$ est la fonction |

**Ce qui est établi / ce qui ne l'est pas.** **[Lean ✓]** les théorèmes nommés dans le premier tableau existent et se compilent dans les modules cités au chapitre 10 ; ils sont finis ou algébriques. La carte est une *organisation* du livre, pas un théorème : les flèches en tirets sont des interprétations. Rien n'y suggère que Ramanujan ait voulu ou prévu les lectures physiques.
