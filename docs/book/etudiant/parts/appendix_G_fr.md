## Annexe G — Rogers–Ramanujan et la congruence de Ramanujan, démontrées à la main

Le chapitre 7 a énoncé les identités de Rogers–Ramanujan et le chapitre 4 a montré le tableau des $p(n)$. Cette annexe démontre les deux, de zéro. Niveau : deuxième ou troisième année d'université. Tout se fait avec des séries formelles, donc sans autre analyse que celle d'un premier cours sur les séries. Chaque identité affichée ci-dessous a aussi été recalculée en entiers exacts par `parts/appendix_G_checks.py` (« vérifié à l'ordre 40 ») ; une telle vérification est un indice, jamais une preuve. Les preuves sont dans le texte.

Étiquettes utilisées : **[Théorème]** (démontré ici), **[Littérature]** (énoncé, démontré ailleurs), **[Calculé]** (vérification finie en entiers exacts).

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

*Substitution.* Nous utiliserons (JTP) avec $Q = q^5$ et $w = q^3$ (puis d'autres valeurs). C'est légitime : tout monôme $w^a Q^b$ présent dans l'un ou l'autre membre vérifie $5b + 3a \ge b$, donc pour chaque puissance de $q$ un nombre fini de monômes seulement contribue. **[Calculé]** les quatre instances utilisées dans cette annexe ont été vérifiées à l'ordre 40.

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

**[Calculé]** Les deux formules $(q)_\infty \sum q^{n^2}/(q)_n = \sum_j (-1)^j q^{j(5j+1)/2}$ et $(q)_\infty \sum q^{n^2+n}/(q)_n = \sum_j (-1)^j q^{j(5j+3)/2}$ concordent à l'ordre 40, de même que les deux produits de (RR). *Remarque (non utilisée, non démontrée ici).* Les mêmes sommes sont la limite d'une identité entre polynômes, $\sum_n q^{n^2}\binom{N-n}{n}_q = \sum_j (-1)^j q^{j(5j+1)/2} \binom{N}{\lfloor (N-5j)/2 \rfloor}_q$ (Schur, Andrews) ; nous ne l'avons vérifiée que pour $N \le 12$.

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

**Autres nombres premiers et le crank.** **[Littérature]** Ramanujan a aussi observé $p(7n+5) \equiv 0 \pmod 7$ (par exemple $p(5) = 7$, $p(12) = 77$) et $p(11n+6) \equiv 0 \pmod{11}$ ($p(6) = 11$, $p(17) = 297$) ; nous ne les démontrons pas ici, sauf que l'exercice G.5.2 demande le cas modulo $7$. En 1944, Freeman Dyson [Dyson1944] a défini le *rang* d'une partition (plus grande part moins nombre de parts) et conjecturé qu'il répartit les partitions de $5n+4$ et de $7n+5$ en classes de même taille modulo $5$ et $7$ ; ce fut démontré par Atkin et Swinnerton-Dyer [AtkinSwinnertonDyer1954]. Le rang ne fonctionne pas modulo $11$, et Dyson demandait une autre statistique, le *crank*, trouvé par Andrews et Garvan [AndrewsGarvan1988] (après le crank vectoriel de [Garvan1988]) : si une partition n'a aucune part égale à $1$, c'est sa plus grande part ; sinon c'est $\mu - \omega$, où $\omega$ est le nombre de $1$ et $\mu$ le nombre de parts supérieures à $\omega$. Il répartit les partitions de $5n+4$, $7n+5$, $11n+6$ en classes égales modulo $5$, $7$, $11$. **[Calculé]** nous ne l'avons vérifié que par énumération sur les cases $n = 4, 9, 14$ (mod $5$), $5, 12$ (mod $7$), $6, 17$ (mod $11$) ; le théorème général est cité, non démontré ici.

### G.4 Ce que Lean a vérifié, et ce qui n'est pas affirmé

**Ce que Lean a vérifié.**

<!-- LEAN-RR -->

**Ce qui n'est pas affirmé.**

- Les preuves de G.2 et G.3 sont des preuves humaines, écrites et contrôlées à la main et par calcul exact ; les calculs exacts sont des vérifications finies et ne prouvent rien sur les séries infinies. Ce que couvrent les fichiers Lean est énoncé dans le paragraphe ci-dessus et nulle part ailleurs ; tout ce qui n'y figure pas n'est pas formalisé.
- Aucune nouveauté n'est revendiquée : le théorème 6 et sa preuve sont classiques (Rogers, Ramanujan, Schur, et la preuve par équations fonctionnelles d'Andrews) ; le théorème 8 est de Ramanujan, et la preuve est la preuve classique par les identités pentagonale et du cube. Seule la présentation est nôtre.
- La preuve du produit triple de Jacobi de la proposition 3 par Euler et les rectangles de Durfee est un argument standard ; l'identité polynomiale de Schur–Andrews, les congruences modulo $7$ et $11$, le théorème de Dyson sur le rang et le théorème du crank sont cités ou laissés en exercice, non démontrés ici.
- Les dates historiques suivent des exposés secondaires usuels ; certaines (1893 contre 1894 pour Rogers, 1916 contre 1917 pour MacMahon) diffèrent selon les sources.
- Rien ici ne dit que Ramanujan ait anticipé quoi que ce soit en physique. Que les sommes de Rogers–Ramanujan apparaissent dans le modèle des hexagones durs [Baxter1980] et comme caractères en théorie conforme des champs est un fait de mathématiques qu'on a trouvé utile plus tard ; la théorie des cordes, évoquée ailleurs dans le livre, n'a aucune confirmation expérimentale.

### G.5 Exercices

**Exercice G.5.1 (une bijection qui n'en est pas une).** Pour $N = 15$, listez toutes les partitions en parts différant d'au moins $2$ et toutes les partitions en parts congrues à $\pm 1$ modulo $5$ (parts $1, 4, 6, 9, 11, 14$), et vérifiez que chaque liste a $14$ éléments. Cherchez ensuite une règle qui envoie une liste sur l'autre ; pourquoi est-il difficile de l'écrire comme une formule simple ?
*Indication.* Triez la première liste par nombre de parts $n$ ; le nombre de partitions à $n$ parts est le coefficient de $q^{15-n^2}$ dans $1/(q)_n$, donc $n \le 3$. La seconde liste peut se trier par nombre de parts égales à $1$.

**Exercice G.5.2 (le cas de $7$).** (a) Montrez $(q)_\infty^7 \equiv (q^7;q^7)_\infty \pmod 7$. (b) Montrez que $\sum_n p(n) q^{n+2} \equiv q^2 (q)_\infty^6 / (q^7;q^7)_\infty \pmod 7$ et que $q^2(q)_\infty^6 = q^2\,((q)_\infty^3)^2$ est de la forme $\sum \pm (2k+1)(2l+1)\, q^{2 + k(k+1)/2 + l(l+1)/2}$. (c) Montrez que si $7 \mid 2 + \frac{k(k+1)}{2} + \frac{l(l+1)}{2}$ alors $7 \mid (2k+1)$ et $7 \mid (2l+1)$, et concluez $p(7n+5) \equiv 0 \pmod 7$.
*Indication.* Multipliez l'exposant par $8$ : $8\bigl(2 + \tfrac{k(k+1)}{2} + \tfrac{l(l+1)}{2}\bigr) = 14 + (2k+1)^2 + (2l+1)^2$, il faut donc $a^2 + b^2 \equiv 0 \pmod 7$ ; or $-1$ n'est pas un carré modulo $7$ (carrés : $0, 1, 2, 4$). **[Calculé]** les coefficients de $q^{7m}$ dans $q^2(q)_\infty^6$ sont même divisibles par $49$ pour $m \le 20$ ; voyez-vous pourquoi, d'après votre preuve ?

**Exercice G.5.3 (calculer $p(n)$ à la main).** Multipliez $(q)_\infty \cdot \sum p(n) q^n = 1$ et utilisez le théorème des nombres pentagonaux pour démontrer $p(n) = p(n-1) + p(n-2) - p(n-5) - p(n-7) + p(n-12) + p(n-15) - \cdots$. Calculez $p(0), \dots, 14$ à la main, vérifiez $p(9) = 30$ et $p(14) = 135$, et vérifiez qu'ils sont divisibles par $5$. Pourquoi cette récurrence n'explique-t-elle pas à elle seule la divisibilité ?
*Indication.* Les exposants sont $k(3k \mp 1)/2$ avec les signes $(-1)^{k+1}$. Pour la dernière question : la récurrence mélange tous les restes ; la preuve du théorème 8 travaille sur la série modulo $5$ et non sur ses valeurs une à une.
