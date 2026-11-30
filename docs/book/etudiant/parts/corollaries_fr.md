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

### J.7 Exercices

**Exercice 1 (facile).** Développez $\prod(1-q^m)^3$ à l'ordre $q^{10}$ à la main (ou avec un logiciel de calcul formel) et comparez avec $1-3q+5q^3-7q^6+9q^{10}$. Expliquez pourquoi les exposants $0,1,3,6,10$ sont des nombres triangulaires et pourquoi eux seuls apparaissent.

**Exercice 2.** Vérifiez avec le tableau des partitions que $p(4)=5$, $p(9)=30$, $p(14)=135$ sont divisibles par $5$ et que $p(5)=7$, $p(12)=77$, $p(19)=490$ sont divisibles par $7$. Expliquez ensuite pourquoi la preuve modulo 5 utilise la somme $(6k-1)^2+3(2m+1)^2$ (un nombre pentagonal contre un nombre triangulaire) alors que la preuve modulo 7 utilise $x^2+y^2$ (deux nombres triangulaires). Dites, en une phrase chacune, quelle propriété du modulo chaque preuve emploie ($2$ est un non-résidu modulo $5$ ; $-1$ est un non-résidu modulo $7$).

**Exercice 3.** Spécialisez `H06_euler_unconditional` à $\ell=5$, $j=1$. Montrez qu'elle dit : si $1/E^2=\sum p_2(n)q^n$ compte les couples de partitions, alors $5\mid p_2(5n+3)$ (ici $8b+1=25$ donne $b=3$). Vérifiez avec $p_2(3)=10$, $p_2(8)=185$, $p_2(13)=1770$. Expliquez ensuite pourquoi le cas $\ell=3$, $j=1$ a $j\ell-3=0$ et donne un énoncé d'apparence vide mais néanmoins vrai.
